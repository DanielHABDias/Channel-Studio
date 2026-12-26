export function atmosphere(THREE,scene,{color,near,far,sky,ground,intensity=1}) {
  if (!(near>=0 && far>near)) throw RangeError('fog')
  scene.fog=new THREE.Fog(color,near,far)
  const light=new THREE.HemisphereLight(sky,ground,intensity)
  scene.add(light)
  return light
}
export function surface(THREE,texture) {
  texture.colorSpace=THREE.SRGBColorSpace
  texture.magFilter=THREE.LinearFilter
  texture.needsUpdate=true
  return new THREE.MeshLambertMaterial({map:texture,flatShading:true})
}
export function stage({renderer,scene,camera,width,height,scale=0.5,pose}) {
  if (![width,height,scale].every(x=>Number.isFinite(x)&&x>0) || scale>1) throw RangeError('buffer')
  renderer.setPixelRatio(1)
  renderer.setSize(Math.max(1,Math.round(width*scale)),Math.max(1,Math.round(height*scale)),false)
  return t=>{
    if (!Number.isFinite(t)) throw RangeError('time')
    pose(t)
    renderer.render(scene,camera)
  }
}
export function bindSeek(target,render) {
  const seek=e=>render(e.detail.time)
  target.addEventListener('hf-seek',seek)
  return ()=>target.removeEventListener('hf-seek',seek)
}
