import fs from 'node:fs';import assert from 'node:assert/strict';
const THREE=await import('three');
const {GLTFLoader}=await import('three/addons/loaders/GLTFLoader.js');
import {createNoxController,EXPRESSIONS,JOINTS,ANCHORS,faceParams,interpolateFace,renderFaceSVG} from './nox-rig.mjs';
globalThis.self=globalThis;globalThis.createImageBitmap=async blob=>({width:1,height:1,close(){}});
const raw=fs.readFileSync(new URL('./Nox-DiazAnimation.glb',import.meta.url));const data=raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength);
const gltf=await new Promise((ok,no)=>new GLTFLoader().parse(data,'',ok,no));
const controller=createNoxController(THREE,gltf.scene,{textureFactory:async svg=>{assert(svg.includes('<svg'));const t=new THREE.DataTexture(new Uint8Array([255,255,255,255]),1,1);t.needsUpdate=true;return t}});
assert.equal(EXPRESSIONS.length,16);assert.equal(new Set(EXPRESSIONS.map(e=>renderFaceSVG(e))).size,16);
for(const e of EXPRESSIONS){await controller.applyFace(e);assert.equal(controller.faceSVG,renderFaceSVG(e))}
const mix=interpolateFace(faceParams('neutral'),faceParams('terror'),.5);assert(mix.eyeOpen>1&&mix.eyeOpen<1.3);assert.notEqual(renderFaceSVG(mix),renderFaceSVG('neutral'));
const winkMix=interpolateFace(faceParams('neutral'),faceParams('piscando'),.5);assert.equal(winkMix.eyeOpenRight,.5);
const p=faceParams('neutral',{gazeX:13,mouthOpen:.8,browAsym:17,eyeOpenRight:.2});assert.notEqual(renderFaceSVG(p),renderFaceSVG('neutral'));
const tr=()=>JSON.stringify(JOINTS.map(n=>[n,...controller.nodes[n].position.toArray(),...controller.nodes[n].quaternion.toArray()]));
const hair=()=>JSON.stringify(controller.hairs.map(o=>o.morphTargetInfluences));
controller.reset();const rest=tr(),hairRest=hair();controller.pose('wave',.9,.3);assert.notEqual(tr(),rest);controller.reset();assert.equal(tr(),rest);
const hand0=controller.worldAnchor('EnergyHand_R').clone();controller.pose('guard',1);const hand1=controller.worldAnchor('EnergyHand_R');assert(hand0.distanceTo(hand1)>.15);
controller.reset();controller.setHair({windX:.8,windZ:.4,spike:1,time:1.2});const hairWind=hair();assert.notEqual(hairWind,hairRest);controller.setHair({windX:.8,windZ:.4,spike:1,time:1.2});assert.equal(hair(),hairWind);controller.setHair();assert.equal(hair(),hairRest);
controller.seek(2.3);const a=tr()+hair();controller.seek(4.2);assert.notEqual(a,tr()+hair());controller.seek(2.3);assert.equal(a,tr()+hair());
controller.reset();const foot=controller.worldAnchor('FootContact_R');assert(Math.abs(foot.y)<.05,JSON.stringify(foot));assert(controller.worldAnchor('EyeBeam_L').y>4);
const morphProof=controller.hairs.map(o=>{
  const pos=o.geometry.attributes.position,morph=o.geometry.morphAttributes.position;assert.equal(morph.length,3);
  // glTF sparse/duplicated verts still include unchanged roots. Count zero deltas and nonzero tips per target.
  return morph.map(m=>{let fixed=0,changed=0;for(let i=0;i<m.count;i++){const dx=m.getX(i),dy=m.getY(i),dz=m.getZ(i);const l=Math.hypot(dx,dy,dz);if(l<1e-6)fixed++;else if(l>.01)changed++}assert(fixed>0&&changed>0);return {fixed,changed}})
});
controller.dispose();
let mesh=0,skinned=0,verts=0,triangles=0;gltf.scene.traverse(o=>{if(o.isMesh){mesh++;if(o.isSkinnedMesh)skinned++;verts+=o.geometry.attributes.position.count;triangles+=(o.geometry.index?.count??o.geometry.attributes.position.count)/3}});
assert(skinned>50);
const result={status:'pass',mesh,skinned,vertices:verts,triangles,bones:JOINTS.length+ANCHORS.length,expressions:EXPRESSIONS.length,hairStrands:controller.hairGroups.length,rootFixedMorphTargets:morphProof.flat().length,handMotion:hand0.distanceTo(hand1),footContact:foot.toArray(),deterministicSeek:true,faceControls:true,articulation:true};
fs.writeFileSync('controller-validation.json',JSON.stringify(result,null,2));console.log(JSON.stringify(result,null,2));

