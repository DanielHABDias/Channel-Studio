import assert from 'node:assert/strict'
import {solveTwoBone,mixPose,contactAt} from '../plugins/channel-studio/skills/animacao-roblox/scripts/rig.mjs'
const distance=(a,b)=>Math.hypot(...a.map((x,i)=>x-b[i]))
const plant=[0,0,0], intervals=[{start:0,end:1,point:plant},{start:1.4,end:2,point:[.7,0,0]}]
const near=(a,b)=>assert.ok(Math.abs(a-b)<1e-7)
for(const t of [.9,.1,.9,0,.4]){
  const hip=[t*.6,1.4,0], target=contactAt(t,intervals), pole=[0,.5,1]
  const pose=solveTwoBone(hip,target,1,1,pole)
  assert.equal(pose.reached,true)
  near(distance(hip,pose.knee),1); near(distance(pose.knee,pose.ankle),1)
  near(distance(pose.ankle,plant),0)
}
assert.equal(contactAt(1.2,intervals),null)
assert.deepEqual(contactAt(1.4,intervals),[.7,0,0])
assert.throws(()=>contactAt(0,[{start:0,end:2,point:plant},{start:1,end:2,point:plant}]))
const invalid=solveTwoBone([0,3,0],plant,1,1,[0,0,1])
assert.equal(invalid.reached,false);near(distance(invalid.ankle,[0,1,0]),0)
const a={hips:[0,0,0],expression:'neutral',held:false},b={hips:[0,1,2],expression:'surprised',held:true}
assert.deepEqual(mixPose(a,b,.5),{hips:[0,.5,1],expression:'surprised',held:true})
assert.deepEqual(mixPose(a,b,.1),{hips:[0,.1,.2],expression:'neutral',held:false})
assert.deepEqual(mixPose(a,b,0),a);assert.deepEqual(mixPose(a,b,1),b)
assert.throws(()=>mixPose({x:0},{x:1,y:2},0))
