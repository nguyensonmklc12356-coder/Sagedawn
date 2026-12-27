import { useCallback, useEffect, useRef, useState } from "react";

interface UseSoundAudioOptions {
  audioEnabled: boolean;
  onMicUnavailable: () => void;
  onMicConnected: () => void;
}

/**
 * Manages Web Audio API synthesis (tuning fork) and live microphone stream/analyser lifecycle
 * with Phase 4B unmount/sequence race guards and full AudioNode disconnection & cleanup.
 */
export function useSoundAudio({ audioEnabled, onMicUnavailable, onMicConnected }: UseSoundAudioOptions) {
  const [usingMic, setUsingMic] = useState(false);

  const isMountedRef = useRef(true);
  const micRequestSeqRef = useRef(0);
  const audioCtxRef = useRef<AudioContext | null>(null);
  const micStreamRef = useRef<MediaStream | null>(null);
  const micSourceRef = useRef<MediaStreamAudioSourceNode | null>(null);
  const micAnalyserRef = useRef<AnalyserNode | null>(null);
  const micDataRef = useRef<Float32Array<ArrayBuffer> | null>(null);

  const stopLiveMicrophone = useCallback(() => {
    micRequestSeqRef.current += 1;
    if (micSourceRef.current) {
      try {
        micSourceRef.current.disconnect();
      } catch {
        // ignore disconnect error
      }
      micSourceRef.current = null;
    }
    if (micAnalyserRef.current) {
      try {
        micAnalyserRef.current.disconnect();
      } catch {
        // ignore disconnect error
      }
      micAnalyserRef.current = null;
    }
    if (micStreamRef.current) {
      micStreamRef.current.getTracks().forEach((t) => t.stop());
      micStreamRef.current = null;
    }
    micDataRef.current = null;
    if (isMountedRef.current) {
      setUsingMic(false);
    }
  }, []);

  useEffect(() => {
    isMountedRef.current = true;
    return () => {
      isMountedRef.current = false;
      stopLiveMicrophone();
      if (audioCtxRef.current && audioCtxRef.current.state !== "closed") {
        audioCtxRef.current.close().catch(() => {});
      }
      audioCtxRef.current = null;
    };
  }, [stopLiveMicrophone]);

  const playTuningForkSound = useCallback(
    (freqHz: number) => {
      if (!audioEnabled || usingMic) return;
      try {
        const AudioCtx =
          window.AudioContext || (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
        if (!AudioCtx) return;
        if (!audioCtxRef.current || audioCtxRef.current.state === "closed") {
          audioCtxRef.current = new AudioCtx();
        }
        const ctx = audioCtxRef.current;
        if (ctx.state === "suspended") ctx.resume().catch(() => {});

        const now = ctx.currentTime;
        const osc = ctx.createOscillator();
        const overtone = ctx.createOscillator();
        const gainNode = ctx.createGain();
        const overtoneGain = ctx.createGain();

        osc.type = "sine";
        osc.frequency.setValueAtTime(freqHz, now);

        overtone.type = "sine";
        overtone.frequency.setValueAtTime(freqHz * 6.27, now);

        gainNode.gain.setValueAtTime(0.001, now);
        gainNode.gain.exponentialRampToValueAtTime(0.24, now + 0.02);
        gainNode.gain.exponentialRampToValueAtTime(0.0008, now + 2.3);

        overtoneGain.gain.setValueAtTime(0.04, now);
        overtoneGain.gain.exponentialRampToValueAtTime(0.0001, now + 0.16);

        osc.connect(gainNode);
        overtone.connect(overtoneGain);
        overtoneGain.connect(gainNode);
        gainNode.connect(ctx.destination);

        osc.onended = () => {
          try {
            osc.disconnect();
            gainNode.disconnect();
          } catch {
            // ignore disconnect error
          }
        };
        overtone.onended = () => {
          try {
            overtone.disconnect();
            overtoneGain.disconnect();
          } catch {
            // ignore disconnect error
          }
        };

        osc.start(now);
        overtone.start(now);
        osc.stop(now + 2.35);
        overtone.stop(now + 0.18);
      } catch {
        // Ignore browser autoplay block
      }
    },
    [audioEnabled, usingMic]
  );

  const startLiveMicrophone = useCallback(async () => {
    stopLiveMicrophone();
    const reqSeq = ++micRequestSeqRef.current;
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      if (!isMountedRef.current || reqSeq !== micRequestSeqRef.current) {
        stream.getTracks().forEach((t) => t.stop());
        return;
      }
      micStreamRef.current = stream;
      const AudioCtx =
        window.AudioContext || (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
      if (!audioCtxRef.current || audioCtxRef.current.state === "closed") {
        audioCtxRef.current = new AudioCtx();
      }
      if (audioCtxRef.current.state === "suspended") {
        audioCtxRef.current.resume().catch(() => {});
      }
      const source = audioCtxRef.current.createMediaStreamSource(stream);
      const analyser = audioCtxRef.current.createAnalyser();
      analyser.fftSize = 2048;
      micSourceRef.current = source;
      micAnalyserRef.current = analyser;
      micDataRef.current = new Float32Array(new ArrayBuffer(analyser.fftSize * 4));
      source.connect(analyser);
      setUsingMic(true);
      onMicConnected();
    } catch {
      if (!isMountedRef.current || reqSeq !== micRequestSeqRef.current) return;
      stopLiveMicrophone();
      onMicUnavailable();
    }
  }, [onMicConnected, onMicUnavailable, stopLiveMicrophone]);

  return {
    usingMic,
    micAnalyserRef,
    micDataRef,
    stopLiveMicrophone,
    playTuningForkSound,
    startLiveMicrophone,
  };
}
