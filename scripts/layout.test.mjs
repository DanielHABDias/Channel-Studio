import assert from 'node:assert/strict'
import {layout} from '../plugins/channel-studio/skills/edicao-av/scripts/layout.mjs'
for (const [w,h] of [[1920,1080],[1280,720],[3840,2160],[1080,1920],[720,1280],[2160,3840]]) {
  for (const caption of [0,0.12]) {
    const {safe,visual,text,captions,vertical}=layout(w,h,{left:.04,right:.14,top:.07,bottom:.18,caption})
    assert.equal(vertical,h>w)
    assert.equal(Boolean(captions),Boolean(caption))
    assert.ok(safe.x>=w*.04 && safe.y>=h*.07 && safe.x+safe.width<=w*.86 && safe.y+safe.height<=h*.82)
    for (const box of [visual,text,captions].filter(Boolean)) {
      assert.ok(box.width>0 && box.height>0 && box.x>=safe.x && box.y>=safe.y)
      assert.ok(box.x+box.width<=safe.x+safe.width && box.y+box.height<=safe.y+safe.height)
    }
    assert.ok(vertical?visual.y+visual.height<text.y:visual.x+visual.width<text.x)
    if(captions) assert.ok(Math.max(visual.y+visual.height,text.y+text.height)<captions.y)
  }
}
assert.throws(()=>layout(1080,1920,{left:.6,right:.6}))
assert.throws(()=>layout(0,1080))
assert.throws(()=>layout(1920,1080,{caption:.8,bottom:.3}))
