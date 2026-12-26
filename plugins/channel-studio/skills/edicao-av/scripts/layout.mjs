// Insets are fractions of the respective axis. Caption and gap use the short side.
export function layout(width,height,{top=0,right=0,bottom=0,left=0,caption=0,gap=0.03}={}) {
  if (![width,height].every(v=>Number.isSafeInteger(v)&&v>0) ||
      ![top,right,bottom,left,caption,gap].every(v=>Number.isFinite(v)&&v>=0&&v<1))
    throw RangeError('invalid dimensions or fractions')
  const unit=Math.min(width,height), vertical=height>width
  const x=Math.ceil(left*width), y=Math.ceil(top*height)
  const w=width-x-Math.ceil(right*width), h=height-y-Math.ceil(bottom*height)
  const pad=Math.ceil(unit*gap), cap=Math.ceil(unit*caption)
  const body=h-(cap?cap+pad:0)
  const first=Math.floor(((vertical?body:w)-pad)*0.6)
  const rest=(vertical?body:w)-pad-first
  if (Math.min(first,rest,w,body)<1) throw RangeError('no room for content')
  const rect=(x,y,width,height)=>({x,y,width,height})
  return {unit,vertical,safe:rect(x,y,w,h),
    visual:vertical?rect(x,y,w,first):rect(x,y,first,body),
    text:vertical?rect(x,y+first+pad,w,rest):rect(x+first+pad,y,rest,body),
    captions:cap?rect(x,y+h-cap,w,cap):null}
}
