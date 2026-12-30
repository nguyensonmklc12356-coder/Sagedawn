// Shared ink, flat colours and grid for the small experiment covers.
const blue = "#5a8aff", yellow = "#ffbf38", white = "#fff", teal = "#3ecbb3", red = "#ff8277";
const drawings: Record<string, React.ReactNode> = {
  osc_pendulum: <>
    <path d="M70 114Q120 143 170 114M120 19v112M120 19l-48 93" strokeDasharray="4 6" opacity=".5"/>
    <path d="M120 22l49 89" strokeWidth="4"/>
    <rect x="76" y="14" width="88" height="10" rx="4" fill={blue}/>
    <circle cx="169" cy="111" r="18" fill={yellow}/><circle cx="164" cy="105" r="5" stroke="none" fill={white}/>
    <circle cx="120" cy="24" r="6" fill={white}/>
  </>,
  osc_spring_h: <>
    <path d="M42 47v62h170M42 86h16l6-18 12 34 12-34 12 34 12-34 12 34 10-16h18" strokeWidth="3.6"/>
    <rect x="151" y="62" width="47" height="45" rx="8" fill={yellow}/>
    <path d="M161 74h21" stroke={white} strokeWidth="5"/>
    <path d="M152 42h45l-7-7m7 7-7 7" stroke={blue} strokeWidth="4"/>
  </>,
  wave_lab: <>
    {[86,154].map(x => <g key={x}>{[55,39,23].map(r => <ellipse key={r} cx={x} cy="83" rx={r} ry={r*.66} stroke={x===86?"#3771dc":"#168b93"} />)}
      <path d={"M"+x+" 34v42"}/><circle cx={x} cy="81" r="7" fill={yellow}/></g>)}
  </>,
  wave_young_lab: <>
    <rect x="19" y="65" width="41" height="21" rx="5" fill={blue}/>
    <path d="M60 75 99 58 199 102M60 75l39 18 100-45M99 58l100-10M99 93l100 9" stroke="#fa7362"/>
    <path d="M102 31v19m0 16v20m0 15v18M201 25v101" strokeWidth="7"/>
    {[35,48,62,75,88,102,115].map(y=><path key={y} d={"M202 "+y+"h8"} stroke={yellow} strokeWidth="5"/>)}
  </>,
  em_wave_lab: <>
    <path d="M25 76h191l-9-8m9 8-9 8"/>
    <path d="M30 76q22-78 44 0t44 0 44 0 44 0" stroke="#3664e9" strokeWidth="4"/>
    <path d="M30 76q47 45 44 0t44 0 44 0 44 0" stroke="#ee6854" strokeWidth="4"/>
    <path d="M52 76V37m44 39v39m44-39V37m44 39v39" stroke={blue} strokeDasharray="3 5"/>
  </>,
  sound_freq_lab: <>
    <rect x="44" y="28" width="152" height="94" rx="13" fill={blue}/>
    <rect x="54" y="39" width="102" height="70" rx="7" fill="#24325a"/>
    <path d="M61 74q11-44 22 0t22 0 22 0 22 0" stroke="#79f4cd" strokeWidth="3.5"/>
    {[52,80,102].map(y=><circle key={y} cx="175" cy={y} r="7" fill={y===52?yellow:white}/>)}
  </>,
  sound_speed_lab: <>
    <path d="M100 46h98v61h-98" fill={white}/><path d="M104 75q22-42 44 0t44 0" stroke={blue} strokeWidth="4"/>
    <path d="M65 35v34q0 27 20 10 4-4 4-10V35M77 84v33" strokeWidth="8"/>
    <path d="M49 44q-12 12 0 24m-11-32q-18 20 0 40" stroke="#c58a13"/>
    <path d="M127 47v8m18-8v8m18-8v8m18-8v8"/>
  </>,
  electric_lab: <>
    {[0,30,60,-30,-60].map(h=><path key={h} d={"M64 75c0 "+h*1.08+" 112 "+h*1.08+" 112 0"} stroke="#577bd6"/>)}
    <circle cx="64" cy="75" r="19" fill={red}/><circle cx="176" cy="75" r="19" fill={blue}/>
    <path d="M55 75h18m-9-9v18m103-9h18" stroke="white" strokeWidth="4"/>
  </>,
  circuit_lab: <>
    <path d="M100 40H54v68h132V40h-68M101 20v40M116 30v20" strokeWidth="4"/>
    <circle cx="122" cy="108" r="20" fill={yellow}/><path d="m109 95 26 26m0-26-26 26"/>
    <path d="M81 23h10m-5-5v10m45 0h10"/>
  </>,
  projectile_lab: <>
    <path d="M25 117h192M44 116Q118-52 196 116" strokeDasharray="4 6"/>
    <path d="M44 116Q118-52 196 116" pathLength="100" strokeDasharray="54 100" stroke={blue} strokeWidth="4"/>
    <circle cx="129" cy="34" r="13" fill={yellow}/><circle cx="44" cy="115" r="6" fill={blue}/>
    <path d="m128 56 0 32-6-6m6 6 6-6" stroke={red} strokeWidth="4"/>
  </>,
  geo_3d: <>
    <path d="M120 16 45 105l95 24Z" fill="#b2a4ff"/><path d="M120 16 199 94l-59 35Z" fill="#8975ed"/>
    <path d="m45 105 56-29 98 18M101 76l19-60" strokeDasharray="4 6"/>
    <path d="m82 61 48 12 30-18-38-6Z" fill={yellow}/>
  </>,
  cubic_func: <>
    <path d="M32 76h178m-90-55v109" opacity=".55"/>
    <path d="M53 125C104-98 133 244 188 23" stroke="#6b54de" strokeWidth="4"/>
    <path d="m67 21 110 114" stroke="#d98900" strokeWidth="3"/>
    <circle cx="120" cy="76" r="6" fill={yellow}/>
  </>,
  titration: <>
    <path d="M113 12h14v35h-14z" fill={blue}/><path d="M120 47v9m-13-9h26"/>
    <path d="M105 79v10l-21 34q-4 7 4 7h64q8 0 4-7l-21-34V79Z" fill={white}/>
    <path d="M101 101q12-7 38 0l14 25H87Z" fill={teal} stroke="none"/>
    <path d="M120 62q-11 13 0 13t0-13Z" fill={blue}/>
    <path d="M70 20v108m-15 0h28M70 35h43" strokeWidth="5"/>
  </>
};
export function LabDrawing({ id }: { id: string }) {
  return <svg viewBox="0 0 240 150" aria-hidden="true" fill="none" stroke="#1a2c54" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round">
    <path d="m36 22 2 7 7 2-7 2-2 7-2-7-7-2 7-2zm163 87 2 6 6 2-6 2-2 6-2-6-6-2 6-2z" stroke="none" fill={yellow}/>
    {drawings[id]}
  </svg>;
}
