import { BookMarked, Check, Clock3, Pencil, Star } from "lucide-react";

export function DeskArt({kind}: {kind:"exam"|"library"|"community"}) {
  return <svg className="desk-art" viewBox="0 0 330 180" aria-hidden="true" stroke="#192856" strokeWidth="3" strokeLinejoin="round" strokeLinecap="round">
    <ellipse cx="168" cy="161" rx="127" ry="7" fill="#1a356d" stroke="none" opacity=".1"/>
    {kind === "exam" ? <>
      <g transform="rotate(-9 160 92)">
        <rect x="109" y="20" width="112" height="142" rx="10" fill="#688fff"/>
        <rect x="119" y="30" width="92" height="122" rx="4" fill="#fff"/>
        <rect x="143" y="15" width="44" height="22" rx="6" fill="#ffbd3c"/>
        {[52,83,114].map(y=><g key={y}><rect x="130" y={y} width="16" height="16" rx="4" fill="#baf1df"/>
          <Check x="130" y={y-5} size={21} strokeWidth={3.8} color="#177868"/>
          <path d={"M157 "+(y+4)+"h40m-40 9h25"} stroke="#7184cb"/></g>)}
      </g>
      <circle cx="88" cy="119" r="45" fill="#ffbd3c"/><circle cx="88" cy="119" r="36" fill="white"/>
      <Clock3 x="52" y="83" size={72} color="#192856" strokeWidth={1.2}/>
      <g transform="translate(231 42) rotate(23)"><rect width="19" height="94" rx="3" fill="#ffbe31"/>
        <path d="M0 94h19l-9 22Z" fill="#ffdfaa"/><path d="M0 20h19M0 12h19"/></g>
    </> : kind==="library" ? <>
      {["#8a80ee","#ffba34","#51cbb4"].map((color,i)=><g key={color} transform={"translate("+(79+i%2*19)+" "+(126-i*36)+")"}>
        <rect width="140" height="35" rx="12" fill={color}/><path d="M140 7H21q-12 10 0 20h119Z" fill="#fff"/>
        <path d="M33 16h90" stroke="#c9d0ea"/>
      </g>)}
      <BookMarked x="124" y="5" size={63} strokeWidth={1.3} color="#17244d" fill="#ffda71"/>
      <path d="M164 68h29v50l-15-12-14 12Z" fill="#ff806f"/>
      <Pencil x="220" y="56" size={74} color="#17244d" fill="#ffbe35" strokeWidth={1.1}/>
    </> : <>
      <path d="M77 65H252V157H77Z" fill="#fff9e3"/><path d="M95 91h61v45H95zM182 90h49v67h-49z" fill="#8eddeb"/>
      <path d="M112 101l-9 10m24-10-22 23" stroke="white" strokeWidth="5"/>
      {[0,1,2,3,4].map(i=><path key={i} d={"M"+(82+i*33)+" 22h33l"+(i*4-6)+" 40q-18.5 28-37 0Z"} fill={i%2?"#fff":"#ff9878"}/>)}
      <BookMarked x="186" y="105" size={38} strokeWidth={1.6} color="#182449" fill="#ffd75c"/>
      <path d="M61 158h206"/>
    </>}
    <Star x="52" y="28" size={27} fill="#ffca40" color="#1b294e"/><Star x="267" y="99" size={20} fill="#ffca40" color="#1b294e"/>
    <path d="m273 31 9-12m-3 22 17-6M42 82l-11-4" stroke="#5060cf" strokeWidth="5"/>
  </svg>;
}
