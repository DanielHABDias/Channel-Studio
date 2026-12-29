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
