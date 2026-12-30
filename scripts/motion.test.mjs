import assert from 'node:assert/strict'
import {morph,reveal} from '../plugins/channel-studio/skills/motion-design/scripts/motion.mjs'
import {stage,bindSeek} from '../plugins/channel-studio/skills/retro-ps2/scripts/retro.mjs'
const path={getTotalLength:()=>80,setAttribute(k,v){this[k]=v}}
for (const [t,offset,opacity] of [[2,0,1],[0,80,0],[1,0,0],[0.5,40,0]]) {
  reveal(path,t,0,1,1)
  assert.equal(+path['stroke-dashoffset'],offset)
  assert.equal(+path['fill-opacity'],opacity)
}
assert.deepEqual(morph([[1,2]],[[3,4]],0.5,0,1),[[2,3]])
assert.throws(()=>morph([],[],1,0,1))
const frames=[]
let current
const render=stage({width:640,height:360,renderer:{setPixelRatio(){},setSize(w,h){assert.deepEqual([w,h],[320,180])},render(){frames.push(current)}},pose:t=>{current=t*t}})
const target=new EventTarget()
const off=bindSeek(target,render)
for (const time of [2,1,2]) target.dispatchEvent(Object.assign(new Event('hf-seek'),{detail:{time}}))
off()
target.dispatchEvent(new Event('hf-seek'))
assert.deepEqual(frames,[4,1,4])

const {revealGroup,cameraPoint}=await import('../plugins/channel-studio/skills/motion-design/scripts/motion.mjs')
const makePath=()=>({getTotalLength:()=>80,setAttribute(k,v){this[k]=v}})
const group=[makePath(),makePath()]
revealGroup(group,0.5,{draw:1,fill:1})
assert.equal(group[0]['stroke-dashoffset'],group[1]['stroke-dashoffset'])
revealGroup(group,0.5,{draw:1,fill:1,stagger:0.5})
assert.equal(+group[1]['stroke-dashoffset'],80)
revealGroup(group,2.5,{draw:1,fill:1,stagger:0.5})
assert.equal(+group[1]['fill-opacity'],1)
revealGroup(group,0.5,{draw:1,fill:1,stagger:0.5})
assert.equal(+group[1]['fill-opacity'],0)
assert.deepEqual(cameraPoint({x:10,y:8},{x:2,y:1,zoom:2},0),{x:10,y:8})
assert.deepEqual(cameraPoint({x:10,y:8},{x:2,y:1,zoom:2},1),{x:16,y:14})

const {cameraForAnchor,carriedCurve,seamVelocity}=await import('../plugins/channel-studio/skills/motion-design/scripts/motion.mjs')
const anchor={x:25,y:8}, q={x:100,y:60}, c={x:90,y:45}
for(const z of [1,4,0.5,2]) {
  const cam=cameraForAnchor(anchor,q,c,z)
  const projected=cameraPoint(anchor,cam)
  assert.ok(Math.abs(projected.x+c.x-q.x)<1e-9)
  assert.ok(Math.abs(projected.y+c.y-q.y)<1e-9)
}
assert.throws(()=>cameraForAnchor(anchor,q,c,0))
const opt={seam:1,travelOut:60,travelIn:120,durationOut:0.2,durationIn:0.4,order:3}
assert.ok(Math.abs(carriedCurve(.8,opt)+60)<1e-9)
assert.equal(carriedCurve(1,opt),0)
assert.ok(Math.abs(carriedCurve(1.4,opt)-120)<1e-9)
const h=1e-5
const samples=[1-h,1,1+h].map(t=>({t,x:carriedCurve(t,opt),y:0,scale:Math.exp(carriedCurve(t,opt)/100)}))
const measured=seamVelocity(...samples)
assert.ok(Math.abs(measured.exit.x-measured.enter.x)<.2)
assert.ok(measured.exit.z>0 && measured.enter.z>0)
const reverse=seamVelocity({t:.9,x:0,y:0,scale:1},{t:1,x:0,y:0,scale:.8},{t:1.1,x:0,y:0,scale:1})
assert.ok(reverse.exit.z<0 && reverse.enter.z>0)
assert.throws(()=>seamVelocity(samples[1],samples[0],samples[2]))
assert.throws(()=>carriedCurve(1,{...opt, durationIn:0}))
