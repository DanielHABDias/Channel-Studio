// Nox face control system, UV decal, 2048 x 1024. Original artwork.
export const W=2048,H=1024;
const base={eyeWidth:1,eyeOpen:1,eyeTilt:.07,eyeY:0,eyeSpacing:1,irisSize:.69,pupilSize:.47,gazeX:0,gazeY:0,browLift:0,browTilt:.10,browCurve:.16,browAsym:0,mouthWidth:.66,mouthOpen:.0,mouthSmile:.44,mouthAsym:0,mouthRound:0,mouthY:0,teeth:0,tongue:0,closedCurve:.7,tears:0,blush:0};
export const PRESETS={
 neutral:{},
 feliz:{eyeOpen:.87,browLift:12,browCurve:.28,mouthWidth:1.07,mouthOpen:.48,mouthSmile:.78,teeth:1,tongue:.35},
 rindo:{eyeOpen:0,browLift:14,browCurve:.32,mouthWidth:1.22,mouthOpen:.86,mouthSmile:1,teeth:1,tongue:1,closedCurve:.9},
 triste:{eyeOpen:.73,eyeTilt:-.20,browLift:7,browTilt:-.36,browCurve:.22,mouthWidth:.78,mouthOpen:.03,mouthSmile:-.65,gazeY:7},
 choro:{eyeOpen:.72,eyeTilt:-.18,browLift:18,browTilt:-.43,browCurve:.36,mouthWidth:.82,mouthOpen:.68,mouthSmile:-.62,mouthRound:.42,tongue:.65,tears:1},
 raiva:{eyeOpen:.53,eyeTilt:.39,browLift:-8,browTilt:.42,browCurve:.04,mouthWidth:.91,mouthOpen:.46,mouthSmile:-.40,mouthRound:.15,teeth:1,irisSize:.64,pupilSize:.48},
 surpresa:{eyeWidth:1.06,eyeOpen:1.18,eyeTilt:0,browLift:27,browTilt:0,browCurve:.4,mouthWidth:.53,mouthOpen:.72,mouthSmile:0,mouthRound:.92,mouthY:18,irisSize:.60,pupilSize:.42},
 susto:{eyeWidth:1.12,eyeOpen:1.27,eyeTilt:-.03,browLift:34,browTilt:-.11,browCurve:.48,mouthWidth:.66,mouthOpen:1.02,mouthSmile:-.10,mouthRound:.94,mouthY:21,irisSize:.45,pupilSize:.34,tongue:.65},
 medo:{eyeWidth:1.03,eyeOpen:1.12,eyeTilt:-.16,browLift:27,browTilt:-.35,browCurve:.42,mouthWidth:.94,mouthOpen:.45,mouthSmile:-.75,mouthRound:.18,teeth:1,irisSize:.52,pupilSize:.36,gazeX:8},
 terror:{eyeWidth:1.15,eyeOpen:1.30,eyeTilt:-.10,browLift:32,browTilt:-.28,browCurve:.52,mouthWidth:.90,mouthOpen:1.28,mouthSmile:-.40,mouthRound:1,mouthY:25,teeth:.6,tongue:1,irisSize:.38,pupilSize:.30},
 nojo:{eyeOpen:.49,eyeTilt:.13,browLift:-1,browTilt:.10,browAsym:18,browCurve:.06,mouthWidth:.77,mouthOpen:.26,mouthSmile:-.75,mouthAsym:29,teeth:.8,gazeX:15},
 confuso:{eyeOpen:.82,eyeTilt:.04,browLift:8,browAsym:31,browTilt:-.08,browCurve:.30,mouthWidth:.52,mouthOpen:.20,mouthSmile:-.25,mouthAsym:23,mouthRound:.18,gazeX:17,gazeY:-6},
 determinado:{eyeOpen:.64,eyeTilt:.24,browLift:-3,browTilt:.27,browCurve:.08,mouthWidth:.68,mouthOpen:.02,mouthSmile:.29,mouthAsym:8,irisSize:.66,pupilSize:.54},
 piscando:{eyeOpen:1,eyeOpenRight:0,browLift:10,browCurve:.25,mouthWidth:.9,mouthOpen:.28,mouthSmile:.8,teeth:1,closedCurve:.9},
 olhos_fechados:{eyeOpen:0,browLift:0,browCurve:.12,mouthWidth:.34,mouthOpen:.22,mouthSmile:0,closedCurve:-.25},
 cansado:{eyeOpen:.35,eyeTilt:-.05,browLift:-11,browTilt:-.09,browCurve:.14,mouthWidth:.65,mouthOpen:.04,mouthSmile:-.18,gazeY:8}
};
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v));
export function faceParams(preset='neutral',overrides={}) {
  if(!Object.hasOwn(PRESETS,preset)) throw new Error('unknown preset '+preset);
  const p={...base,...PRESETS[preset],...overrides};
  // preserve numeric controls for deterministic interpolation and independent eye overrides
  for (const [k,v] of Object.entries(p)) if(!Number.isFinite(v)) throw new TypeError(k);
  return p;
}
export function interpolateFace(a,b,t) {
  t=clamp(t,0,1);const out={};const val=(o,k)=>o[k]??((k==='eyeOpenLeft'||k==='eyeOpenRight')?o.eyeOpen:base[k]);for(const k of new Set([...Object.keys(a),...Object.keys(b)]))out[k]=(val(a,k)??val(b,k))*(1-t)+(val(b,k)??val(a,k))*t;return out;
}
const line='#211a20',skin='#e5ba96',white='#fffaf2';
const path=(d,fill='none',stroke='none',sw=0)=>'<path d="'+d+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+sw+'" stroke-linecap="round" stroke-linejoin="round"/>';
const ellipse=(cx,cy,rx,ry,fill,stroke='none',sw=0)=>'<ellipse cx="'+cx+'" cy="'+cy+'" rx="'+rx+'" ry="'+ry+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+sw+'"/>';
export function renderFaceSVG(presetOrParams='neutral',overrides={}) {
  const p=typeof presetOrParams==='string'?faceParams(presetOrParams,overrides):{...base,...presetOrParams,...overrides};
  const fx=[];const defs=[];const cx=W/2;
  const es=164*clamp(p.eyeSpacing,.8,1.2);
  for(let i=0;i<2;i++){
    const flip=i===0?1:-1,ex=cx+(i===0?-es:es),ey=475+clamp(p.eyeY,-30,30);
    const ew=112*clamp(p.eyeWidth,.65,1.3),op=clamp(i===0?(p.eyeOpenLeft??p.eyeOpen):(p.eyeOpenRight??p.eyeOpen),0,1.4),eh=142*op;
    const tilt=clamp(p.eyeTilt,-.4,.48)*75;
    const x=v=>ex+flip*v*ew,y=v=>ey+v;
    const eye='M '+x(-1)+' '+y(-tilt)+' C '+x(-1.03)+' '+y(-eh*.69-tilt)+' '+x(-.53)+' '+y(-eh)+' '+x(0)+' '+y(-eh*.98)+' C '+x(.57)+' '+y(-eh*.93)+' '+x(1.03)+' '+y(-eh*.58+tilt)+' '+x(1)+' '+y(tilt)+' C '+x(.92)+' '+y(eh*.69+tilt)+' '+x(.50)+' '+y(eh)+' '+x(0)+' '+y(eh)+' C '+x(-.54)+' '+y(eh)+' '+x(-.96)+' '+y(eh*.62-tilt)+' '+x(-1)+' '+y(-tilt)+' Z';
    if(op>.075){
      fx.push(path(eye,white,line,14));
      defs.push('<clipPath id="eye'+i+'">'+path(eye)+'</clipPath>');
      const ix=ex+clamp(p.gazeX,-35,35),iy=ey+clamp(p.gazeY,-35,35);
      const irx=ew*clamp(p.irisSize,.23,.88),iry=irx*1.33;
      const pr=clamp(p.pupilSize,.18,.77);
      fx.push('<g clip-path="url(#eye'+i+')">'+
       ellipse(ix,iy,irx,iry,'#2f2520')+
       ellipse(ix,iy,irx-7,iry-7,'url(#iris)')+
       ellipse(ix,iy,irx*pr,iry*pr,'#100f13')+
       ellipse(ix-irx*.35,iy-iry*.43,Math.max(5,irx*.17),Math.max(5,iry*.14),'#fffef8')+
       ellipse(ix+irx*.40,iy+iry*.37,Math.max(4,irx*.07),Math.max(4,iry*.07),'#fffef8')+'</g>');
      // re-stroke boundary over clipped iris to avoid seams
      fx.push(path(eye,'none',line,14));
    }else{
      const c=clamp(p.closedCurve,-1,1)*66;
      fx.push(path('M '+x(-.92)+' '+y(10)+' Q '+x(0)+' '+y(-c)+' '+x(.92)+' '+y(10),'none',line,19));
    }
    const bY=306-clamp(p.browLift,-22,42)+(i===0?-1:1)*clamp(p.browAsym,-33,33)*.5;
    const bt=clamp(p.browTilt,-.5,.5)*94,bc=clamp(p.browCurve,0,.65)*45;
    const brow='M '+x(-.93)+' '+(bY-bt)+' Q '+x(-.05)+' '+(bY-bc)+' '+x(.92)+' '+(bY+bt);
    fx.push(path(brow,'none',line,20));
    if(p.tears>.1){
      const tx=ex+(i===0?-20:20),b=ey+eh+11;
      fx.push(path('M '+tx+' '+b+' C '+(tx-10)+' '+(b+34)+' '+(tx+8)+' '+(b+61)+' '+(tx-4)+' '+(b+90)+' Q '+(tx-25)+' '+(b+78)+' '+(tx-18)+' '+(b+60)+' Z','#77cdea','#419bc4',5));
      fx.push(path('M '+(tx-3)+' '+(b+20)+' Q '+(tx-9)+' '+(b+43)+' '+(tx-5)+' '+(b+62),'none','#e6fbff',6));
    }
  }
  const mw=112*clamp(p.mouthWidth,.23,1.5),mo=clamp(p.mouthOpen,0,1.4),s=clamp(p.mouthSmile,-1,1),as=clamp(p.mouthAsym,-40,40),my=670+clamp(p.mouthY,-30,50);
  const yL=my-32*s-as*.5,yR=my-32*s+as*.5;
  if(mo<.09){
    fx.push(path('M '+(cx-mw)+' '+yL+' Q '+cx+' '+(my+31*s)+' '+(cx+mw)+' '+yR,'none',line,15));
  }else{
    const mh=104*mo;
    const top=my-mh*.60,bot=my+mh*.92;
    const round=clamp(p.mouthRound,0,1);const mouth=round>.5?('M '+cx+' '+(my-mh*.72)+' C '+(cx+mw*.73)+' '+(my-mh*.73)+' '+(cx+mw)+' '+(my-mh*.18)+' '+(cx+mw)+' '+my+' C '+(cx+mw)+' '+(my+mh*.74)+' '+(cx+mw*.60)+' '+(my+mh*.95)+' '+cx+' '+(my+mh*.96)+' C '+(cx-mw*.61)+' '+(my+mh*.95)+' '+(cx-mw)+' '+(my+mh*.71)+' '+(cx-mw)+' '+my+' C '+(cx-mw)+' '+(my-mh*.19)+' '+(cx-mw*.73)+' '+(my-mh*.73)+' '+cx+' '+(my-mh*.72)+' Z'):'M '+(cx-mw)+' '+(yL-8)+' Q '+cx+' '+(top-16*s)+' '+(cx+mw)+' '+(yR-8)+' C '+(cx+mw*.83)+' '+(bot*.99)+' '+(cx+mw*.35)+' '+(bot+20*s)+' '+cx+' '+bot+' C '+(cx-mw*.35)+' '+(bot+20*s)+' '+(cx-mw*.83)+' '+(bot*.99)+' '+(cx-mw)+' '+(yL-8)+' Z';
    defs.push('<clipPath id="mouth">'+path(mouth)+'</clipPath>');
    fx.push(path(mouth,'#20151c',line,14));
    if(p.teeth>.1){
      const d=round>.5?('M '+(cx-mw*.83)+' '+(my-mh*.70)+' Q '+cx+' '+(my-mh*.82)+' '+(cx+mw*.83)+' '+(my-mh*.70)+' L '+(cx+mw*.69)+' '+(my-mh*.32)+' Q '+cx+' '+(my-mh*.16)+' '+(cx-mw*.69)+' '+(my-mh*.32)+' Z'):'M '+(cx-mw*.86)+' '+(yL-15)+' Q '+cx+' '+(top-14)+' '+(cx+mw*.86)+' '+(yR-15)+' L '+(cx+mw*.67)+' '+(my-4+17*mo)+' Q '+cx+' '+(my+16+18*mo)+' '+(cx-mw*.67)+' '+(my-4+17*mo)+' Z';
      fx.push('<g clip-path="url(#mouth)">'+path(d,white,'none')+'</g>');
    }
    if(p.tongue>.1)fx.push('<g clip-path="url(#mouth)">'+ellipse(cx,my+mh*.69,mw*.50,mh*.38,'#bc525c')+'</g>');
    fx.push(path(mouth,'none',line,14));
  }
  const grad='<radialGradient id="iris" cx="45%" cy="42%" r="65%"><stop offset="0%" stop-color="#ffdf3a"/><stop offset="65%" stop-color="#f4bf18"/><stop offset="100%" stop-color="#9d6511"/></radialGradient>';
  return '<svg xmlns="http://www.w3.org/2000/svg" width="'+W+'" height="'+H+'" viewBox="0 0 '+W+' '+H+'"><defs>'+grad+defs.join('')+'</defs><rect width="'+W+'" height="'+H+'" fill="'+skin+'"/>'+fx.join('')+'</svg>';
}

