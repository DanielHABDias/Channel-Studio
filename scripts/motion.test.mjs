import assert from 'node:assert/strict'
import {morph,reveal} from '../plugins/channel-studio/skills/motion-design/scripts/motion.mjs'
import {stage,bindSeek} from '../plugins/channel-studio/skills/animacao-3d/scripts/retro.mjs'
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
