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
