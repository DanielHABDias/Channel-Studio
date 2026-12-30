// Independent numeric helpers for original block-character rigs (no renderer dependency).
const v3 = (v) => Array.isArray(v) && v.length === 3 && v.every(Number.isFinite)
const dot = (a,b) => a.reduce((s,x,i) => s+x*b[i],0)
const plus = (a,b) => a.map((x,i)=>x+b[i])
const minus = (a,b) => a.map((x,i)=>x-b[i])
const scale = (a,k) => a.map(x=>x*k)
const mag = a => Math.hypot(...a)
const unit = a => scale(a,1/mag(a))
const clamp = (x,min,max) => Math.max(min,Math.min(max,x))

// Bend plane directed by pole point, all positions in the same coordinate space.
export function solveTwoBone(hip,target,upper,lower,pole) {
  if (![hip,target,pole].every(v3) || !Number.isFinite(upper) || !Number.isFinite(lower) ||
      upper<=0 || lower<=0) throw new TypeError('finite vectors and positive lengths required')
  const delta=minus(target,hip), actual=mag(delta)
  if (actual<1e-9) throw new RangeError('undefined limb direction')
  const d=clamp(actual,Math.abs(upper-lower)+1e-10,upper+lower)
  const axis=unit(delta), pv=minus(pole,hip), tangent=minus(pv,scale(axis,dot(pv,axis)))
  if (mag(tangent)<1e-9) throw new RangeError('pole must define bend plane')
  const along=(upper*upper-lower*lower+d*d)/(2*d)
  const bend=Math.sqrt(Math.max(0,upper*upper-along*along))
  return {knee:plus(hip,plus(scale(axis,along),scale(unit(tangent),bend))),
    ankle:plus(hip,scale(axis,d)),reached:Math.abs(d-actual)<1e-8}
}

// Same-shape numbers/arrays in a pose; discrete states switch when directed.
export function mixPose(a,b,k,discreteAt=.5) {
  if(!Number.isFinite(k)||!Number.isFinite(discreteAt)||discreteAt<0||discreteAt>1)throw new TypeError('invalid blend')
  k=clamp(k,0,1)
  const f=(x,y)=>{
    if(typeof x==='number'&&typeof y==='number'&&Number.isFinite(x)&&Number.isFinite(y))return x+(y-x)*k
    if(Array.isArray(x)&&Array.isArray(y)&&x.length===y.length)return x.map((v,i)=>f(v,y[i]))
    if(typeof x==='string'&&typeof y==='string'||typeof x==='boolean'&&typeof y==='boolean')return k<discreteAt?x:y
    throw new TypeError('poses must have matching finite fields')
  }
  if(!a||!b||Array.isArray(a)||Array.isArray(b)||Object.keys(a).length!==Object.keys(b).length||
    Object.keys(a).some(key=>!Object.hasOwn(b,key)))throw new TypeError('poses must have same keys')
  return Object.fromEntries(Object.keys(a).map(key=>[key,f(a[key],b[key])]))
}

export function contactAt(t,intervals) {
  if(!Number.isFinite(t)||!Array.isArray(intervals))throw new TypeError('invalid timeline')
  let end=-Infinity, chosen=null
  for(const c of intervals){
    if(!c||!Number.isFinite(c.start)||!Number.isFinite(c.end)||c.end<=c.start||c.start<end||!v3(c.point))throw new TypeError('invalid or overlapping contact interval')
    if(t>=c.start&&t<c.end)chosen=[...c.point]
    end=c.end
  }
  return chosen
}
