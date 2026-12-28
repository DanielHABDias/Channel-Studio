import test from 'node:test';
import assert from 'node:assert/strict';
import { celFrame, holdFrame, celAt } from '../plugins/channel-studio/skills/animacao-anime/scripts/exposure.mjs';

test('exposition stays deterministic across render order and frame rates', () => {
  const keys = [{from: 0, asset:'idle.png'}, {from: 2, asset:'anticipation.png'}, {from: 5, asset:'impact.png'}];
  assert.deepEqual([5,0,4,1,2,5].map(f => celAt(f,24,keys)), ['impact.png','idle.png','anticipation.png','idle.png','anticipation.png','impact.png']);
  assert.deepEqual([0,1,2,3,4,5].map(f => holdFrame(f,24,2)), [0,0,2,2,4,4]);
  assert.equal(holdFrame(4,24,3),3);
  assert.equal(celFrame(30,30),24);
  assert.equal(celAt(6,30,keys),'anticipation.png');
  assert.equal(celAt(7,30,keys),'impact.png');
  assert.throws(() => celAt(1,24,[{from:1,asset:'x'}]),RangeError);
  assert.throws(() => holdFrame(1,0),RangeError);
});
