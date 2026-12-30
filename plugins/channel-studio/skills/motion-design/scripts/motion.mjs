export function progress(t,start,duration) {
  if (![t,start,duration].every(Number.isFinite) || duration <= 0) throw RangeError('interval')
  const x = Math.max(0,Math.min(1,(t-start)/duration))
  return x*x*(3-2*x)
}
export function reveal(path,t,start,draw,fill) {
  const n = path.getTotalLength()
  path.setAttribute('stroke-dasharray', String(n))
  path.setAttribute('stroke-dashoffset', String(n*(1-progress(t,start,draw))))
  path.setAttribute('fill-opacity', String(progress(t,start+draw,fill)))
}
export function morph(a,b,t,start,duration) {
  const u=progress(t,start,duration)
  if (!a.length || a.length!==b.length) throw RangeError('vertices')
  return a.map((v,i)=>{
    if (v.length!==2 || b[i].length!==2 || ![...v,...b[i]].every(Number.isFinite)) throw RangeError('xy')
    return v.map((x,j)=>x+(b[i][j]-x)*u)
  })
}

// Desenho simultâneo (stagger=0) ou em cascata, com preenchimento após o traço.
export function revealGroup(paths,t,{start=0,draw=1,fill=0.5,stagger=0}={}) {
  if (!Number.isFinite(stagger) || stagger<0) throw RangeError('stagger')
  paths.forEach((path,i)=>reveal(path,t,start+i*stagger,draw,fill))
}

// A profundidade controla a influência da câmera; 1 = plano principal.
export function cameraPoint(point,camera,depth=1) {
  if (![point.x,point.y,camera.x,camera.y,camera.zoom,depth].every(Number.isFinite)||camera.zoom<=0||depth<0) throw RangeError('camera')
  const zoom=1+(camera.zoom-1)*depth
  return {x:(point.x-camera.x*depth)*zoom,y:(point.y-camera.y*depth)*zoom}
}

// Projeção q = C + zoom*(U-F); inverte para uma câmera cujo assunto U
// permanece na posição q mesmo que o zoom mude. Unidade: a do plano.
export function cameraForAnchor(anchor, screen, center, zoom) {
  if (![anchor.x,anchor.y,screen.x,screen.y,center.x,center.y,zoom].every(Number.isFinite) || zoom<=0) throw RangeError('camera')
  return { x:anchor.x-(screen.x-center.x)/zoom, y:anchor.y-(screen.y-center.y)/zoom, zoom }
}

// Curva analítica dividida na projeção. Distâncias assinadas e durações
// diferentes são possíveis, mas a razão d/duração deve casar no corte.
export function carriedCurve(t,{seam,travelOut,travelIn,durationOut,durationIn,order=3}) {
  if (![t,seam,travelOut,travelIn,durationOut,durationIn,order].every(Number.isFinite) || durationOut<=0 || durationIn<=0 || order<=1) throw RangeError('seam')
  if (t===seam) return 0
  if (t<seam) {
    const u=Math.max(0,Math.min(1,(t-(seam-durationOut))/durationOut))
    return travelOut*(u**order-1)
  }
  const u=Math.max(0,Math.min(1,(t-seam)/durationIn))
  return travelIn*(1-(1-u)**order)
}

// Verificador de telemetria (não classifica estética sozinho).
// Instantes ordenados e posição de tela; escala aparente em log para Z.
export function seamVelocity(before,at,after) {
  const frames=[before,at,after]
  if (!frames.every(f=>f && [f.t,f.x,f.y,f.scale].every(Number.isFinite) && f.scale>0) || !(before.t<at.t && at.t<after.t)) throw RangeError('samples')
  const v=(a,b)=>({x:(b.x-a.x)/(b.t-a.t), y:(b.y-a.y)/(b.t-a.t), z:(Math.log(b.scale)-Math.log(a.scale))/(b.t-a.t)})
  return {exit:v(before,at),enter:v(at,after)}
}
