import React from "react";
import {AbsoluteFill,Composition,registerRoot} from "remotion";
import {linearTiming,TransitionSeries} from "@remotion/transitions";
import {glTransition} from "@gl-transitions/remotion";
const S=({c,t}:{c:string;t:string})=><AbsoluteFill style={{background:c,alignItems:"center",justifyContent:"center",fontSize:120,color:"#fff",fontFamily:"sans-serif"}}>{t}</AbsoluteFill>;
const V=()=><TransitionSeries>
<TransitionSeries.Sequence durationInFrames={30}><S c="#c2603a" t="CENA A"/></TransitionSeries.Sequence>
<TransitionSeries.Transition presentation={glTransition({name:"CrossWarp"})} timing={linearTiming({durationInFrames:15})}/>
<TransitionSeries.Sequence durationInFrames={45}><S c="#22577a" t="CENA B"/></TransitionSeries.Sequence>
<TransitionSeries.Transition presentation={glTransition({name:"CrossZoom"})} timing={linearTiming({durationInFrames:15})}/>
<TransitionSeries.Sequence durationInFrames={30}><S c="#3a7d44" t="CENA C"/></TransitionSeries.Sequence>
</TransitionSeries>;
registerRoot(()=><Composition id="V" component={V} width={540} height={960} fps={30} durationInFrames={75}/>);
