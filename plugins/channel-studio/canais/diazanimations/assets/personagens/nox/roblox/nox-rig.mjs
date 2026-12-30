/**
 * DiazAnimation Nox release rig controller. Three.js injected by caller.
 * GLB Y-up, front +Z. Authentic R6 dimensions with optional cinematic elbow/knee/wrist/ankle deformation.
 * Every pose/hair event deterministic when seeking, no physics integration or previous-frame requirement.
 */
import {PRESETS,faceParams,interpolateFace,renderFaceSVG} from './nox-face.mjs';
export {PRESETS,faceParams,interpolateFace,renderFaceSVG};
export const POWER=Object.freeze({red:'#e52d47',blue:'#2b60ff',fusion:'#a83dff',ocular:'#ffd128',mental:'#ffd128',anchors:{red:['EnergyHand_L','EnergyFoot_L'],blue:['EnergyHand_R','EnergyFoot_R'],shield:'ShieldAnchor',fusion:'FusionAnchor',ocular:['EyeBeam_L','EyeBeam_R'],mental:'MentalAnchor'}});
export const JOINTS=Object.freeze(['Root','Pelvis','Torso','Head',...['L','R'].flatMap(s=>['Shoulder_','Elbow_','Wrist_','Hip_','Knee_','Ankle_'].map(x=>x+s))]);
export const ANCHORS=Object.freeze(['ShieldAnchor','ChestAnchor','FusionAnchor','MentalAnchor',...['L','R'].flatMap(s=>['EnergyHand_','Grip_','EnergyFoot_','FootContact_','EyeBeam_'].map(x=>x+s))]);
export const EXPRESSIONS=Object.freeze(Object.keys(PRESETS));
const clamp=(n,a,b)=>Math.max(a,Math.min(b,n));
const D=Math.PI/180;
export function createNoxController(THREE,scene,{textureFactory}={}){
 if(!THREE||!scene?.getObjectByName)throw new TypeError('THREE + GLTF scene are required');
 const root=scene.getObjectByName('NOX');if(!root)throw new Error('NOX armature not found');
 root.updateMatrixWorld(true);
 const nodes={},rest={};
 for(const name of [...JOINTS,...ANCHORS]){
   const n=root.getObjectByName(name)??scene.getObjectByName(name);
   if(!n)throw new Error('Missing skeleton node: '+name);
   nodes[name]=n;rest[name]={p:n.position.clone(),q:n.quaternion.clone(),s:n.scale.clone(),world:n.getWorldQuaternion(new THREE.Quaternion())};
 }
 const hairs=[];root.traverse(o=>{if(o.isMesh&&o.morphTargetDictionary&&['WindX','WindY','Spike'].every(k=>k in o.morphTargetDictionary))hairs.push(o)});
 const hairByGroup=new Map();for(const o of hairs){const group=o.parent;const a=hairByGroup.get(group)||[];a.push(o);hairByGroup.set(group,a)}const hairGroups=[...hairByGroup.values()];if(hairGroups.length!==33)throw new Error('Expected 33 independently deforming hair strands, got '+hairGroups.length);
 const head=root.getObjectByName('NoxFaceMesh')??scene.getObjectByName('NoxFaceMesh');
 if(!head?.material)throw new Error('Face mesh not found');
 const faceMaterials=(Array.isArray(head.material)?head.material:[head.material]).filter(m=>m.name==='NoxFaceUV'||m.map);
 if(faceMaterials.length<1)throw new Error('UV face material missing');
 const originalMaps=faceMaterials.map(m=>m.map);let face=faceParams('neutral'),faceRequest=0,ownedTexture=null;
 function resetBody(){for(const n of JOINTS){const a=nodes[n],r=rest[n];a.position.copy(r.p);a.quaternion.copy(r.q);a.scale.copy(r.s)}return api}
 function setJoint(name,x=0,y=0,z=0){
   const node=nodes[name],r=rest[name];if(!node||!JOINTS.includes(name))throw new Error('Not an articulable joint: '+name);
   for(const n of [x,y,z])if(!Number.isFinite(n))throw new TypeError('Joint angles must be finite');
   // model-space axes converted to each rest local frame, avoiding bone-roll surprises.
   const R=new THREE.Quaternion().setFromEuler(new THREE.Euler(x*D,y*D,z*D,'XYZ'));
   const q=r.world.clone().invert().multiply(R).multiply(r.world);
   node.quaternion.copy(r.q).multiply(q);return api;
 }
 function setRootOffset(x=0,y=0,z=0){root.position.set(x,y,z);return api}
 const mix=(a,b,t)=>a+(b-a)*t;
 function pose(kind='rest',strength=1,phase=0){
   resetBody();strength=clamp(strength,0,1);
   const a=(n,x=0,y=0,z=0)=>setJoint(n,x*strength,y*strength,z*strength);
   if(kind==='wave'){
      a('Torso',0,3,-5);a('Head',-3,-7,5);a('Shoulder_R',-18,0,-38);a('Elbow_R',-62,0,-18);a('Wrist_R',0,0,20*Math.sin(phase*6));
      a('Shoulder_L',0,0,9);
   }else if(kind==='guard'){
      a('Torso',9,0,0);a('Head',-7);a('Shoulder_L',-48,0,18);a('Shoulder_R',-48,0,-18);
      a('Elbow_L',-38);a('Elbow_R',-38);a('Hip_L',-10,0,9);a('Hip_R',-10,0,-9);a('Knee_L',18);a('Knee_R',18);a('Ankle_L',-10);a('Ankle_R',-10);
      const p=nodes.Pelvis.position; p.y-=.10*strength;
   }else if(kind==='run'){
      const w=Math.sin(phase*7);a('Torso',12,0,0);a('Head',-9);a('Hip_L',25*w,0,0);a('Hip_R',-25*w,0,0);
      a('Knee_L',25*Math.max(0,-w));a('Knee_R',25*Math.max(0,w));a('Ankle_L',-8*w);a('Ankle_R',8*w);
      a('Shoulder_L',-36*w,0,6);a('Shoulder_R',36*w,0,-6);a('Elbow_L',-25);a('Elbow_R',-25);
      nodes.Pelvis.position.y+=Math.abs(Math.sin(phase*7))*.10*strength;
   }else if(kind==='surprised'){
      a('Head',-10,0,-5);a('Torso',-7);a('Shoulder_L',-22,0,24);a('Shoulder_R',-22,0,-24);a('Elbow_L',-20);a('Elbow_R',-20);
   }else if(kind!=='rest')throw new Error('Unknown pose '+kind);
   root.updateMatrixWorld(true);return api;
 }
 function setHair({windX=0,windZ=0,spike=0,time=0}={}){
    windX=clamp(windX,-1,1);windZ=clamp(windZ,-1,1);spike=clamp(spike,0,1);
    if(![windX,windZ,spike,time].every(Number.isFinite))throw new TypeError('Invalid hair controls');
    hairGroups.forEach((parts,i)=>{
      const phase=i*.19;const sway=0.86+.14*Math.sin(time*5-phase);
      for(const o of parts){const dict=o.morphTargetDictionary,w=o.morphTargetInfluences;
      w[dict.WindX]=windX*sway;w[dict.WindY]=-windZ*sway;w[dict.Spike]=spike*(.93+.07*Math.cos(time*4-phase));}
    });return api;
 }
 function setFaceState(preset='neutral',overrides={}){
    face=typeof preset==='string'?faceParams(preset,overrides):{...faceParams('neutral'),...preset,...overrides};
    renderFaceSVG(face);return api;
 }
 async function defaultTextureFactory(svg){
    if(typeof createImageBitmap!=='function')throw new Error('Browser createImageBitmap required; inject textureFactory in Node or use face SVG directly');
    const img=await createImageBitmap(new Blob([svg],{type:'image/svg+xml'}),{imageOrientation:'none'});
    const tex=new THREE.Texture(img);tex.flipY=false;tex.colorSpace=THREE.SRGBColorSpace;tex.needsUpdate=true;return tex;
 }
 async function applyFace(preset,overrides){
    if(preset!==undefined)setFaceState(preset,overrides);
    const svg=renderFaceSVG(face),id=++faceRequest;
    const tex=await(textureFactory??defaultTextureFactory)(svg,{THREE,params:{...face}});
    if(!tex?.isTexture)throw new Error('textureFactory must return a THREE.Texture');
    if(id!==faceRequest){tex.dispose();return api}
    tex.flipY=false;tex.colorSpace=THREE.SRGBColorSpace;
    faceMaterials.forEach(m=>{m.map=tex;m.needsUpdate=true});
    if(ownedTexture&&ownedTexture!==tex){ownedTexture.image?.close?.();ownedTexture.dispose()}
    ownedTexture=tex;return api;
 }
 function reset(){resetBody();root.position.set(0,0,0);setHair();setFaceState('neutral');return api}
 function worldAnchor(n,target=new THREE.Vector3()){if(!ANCHORS.includes(n))throw new Error('Unknown energy/contact anchor '+n);root.updateMatrixWorld(true);return nodes[n].getWorldPosition(target)}
 function seek(t,{applyTexture=false}={}){
    t=clamp(t,0,6);reset();let p='neutral';
    if(t<1.8){pose('wave',Math.sin(Math.PI*clamp(t/1.8,0,1)),t);p='feliz'}
    else if(t<3.25){const u=(t-1.8)/1.45;pose('surprised',Math.sin(Math.PI*u),t);setHair({windX:.8*Math.sin(Math.PI*u),windZ:.35,spike:.9*Math.sin(Math.PI*u),time:t});p=u<.4?'surpresa':'susto'}
    else if(t<5.4){const u=(t-3.25)/2.15;pose('guard',Math.sin(Math.PI*u),t);setHair({windX:.55*Math.sin(Math.PI*u),windZ:.2,spike:.3*Math.sin(Math.PI*u),time:t});p='determinado'}
    setFaceState(p);root.updateMatrixWorld(true);return applyTexture?applyFace():api;
 }
 function dispose(){faceRequest++;faceMaterials.forEach((m,i)=>{m.map=originalMaps[i];m.needsUpdate=true});if(ownedTexture){ownedTexture.image?.close?.();ownedTexture.dispose();ownedTexture=null}}
 const api={root,nodes,hairs,hairGroups,reset,resetBody,setJoint,setRootOffset,pose,setHair,setFaceState,applyFace,seek,dispose,worldAnchor,get face(){return {...face}},get faceSVG(){return renderFaceSVG(face)}};
 return reset();
}

