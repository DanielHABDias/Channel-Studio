"""Compositor de capa DiazCode. PNG/JPEG locais, Pillow, fonte Oxanium (OFL)."""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path
from PIL import Image, ImageColor, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps, ImageStat

WIDTH, HEIGHT = 1280, 720
ROOT = Path(__file__).resolve().parent
DEFAULT_FONT = ROOT / "fonts" / "Oxanium.ttf"
MARGIN = 36

def rgba(path):
    with Image.open(path) as image:
        result = ImageOps.exif_transpose(image).convert("RGBA")
    box = result.getchannel("A").getbbox()
    if not box:
        raise ValueError(f"Imagem transparente sem conteúdo: {path}")
    return result.crop(box)

def contain(image, width, height):
    scale = min(width / image.width, height / image.height)
    return image.resize((max(1, round(image.width * scale)), max(1, round(image.height * scale))), Image.Resampling.LANCZOS)

def center_in(image, rect):
    x, y, w, h = rect
    return (round(x + (w-image.width)/2), round(y + (h-image.height)/2))

def bounding(pos, image):
    return (pos[0], pos[1], pos[0]+image.width, pos[1]+image.height)

def box_at(cx, cy, side):
    return (round(cx-side/2), round(cy-side/2), side, side)

def layout(position, count, top=154):
    if position not in ("left", "center", "right") or not 2 <= count <= 4:
        raise ValueError("Posição inválida ou quantidade fora de 2–4 ícones.")
    height = HEIGHT - top
    cy = top + height / 2
    if position == "center":
        char_rect = (380, top, 520, height)
        n_left = (count + 1) // 2
        n_right = count // 2
        def side(cx, n):
            size = min(242, height-20) if n == 1 else min(204, (height-30)//2)
            if n == 1:
                return [box_at(cx, cy, size)]
            delta = size/2 + 14
            return [box_at(cx, cy-delta, size), box_at(cx, cy+delta, size)]
        return char_rect, side(219, n_left) + side(1061, n_right)
    char_rect = (18 if position=="left" else WIDTH-18-520, top, 520, height)
    group_x = (545 + WIDTH-MARGIN)/2 if position=="left" else (MARGIN + 735)/2
    if count == 2:
        size = min(260, height-10)
        d = size/2+22
        boxes = [box_at(group_x-d, cy, size), box_at(group_x+d, cy, size)]
    else:
        size = min(220, (height-30)//2)
        d = size/2+18
        y = size/2+14
        boxes = [box_at(group_x-d, cy-y, size), box_at(group_x+d, cy-y, size)]
        boxes += [box_at(group_x, cy+y, size)] if count==3 else [box_at(group_x-d, cy+y, size), box_at(group_x+d, cy+y, size)]
    return char_rect, boxes

def soft_shadow(canvas, mask, pos, blur=14, opacity=.55, dy=9):
    layer = Image.new("L", canvas.size)
    layer.paste(mask, (pos[0],pos[1]+dy))
    shadow = Image.new("RGBA", canvas.size, (4, 5, 12, 0))
    shadow.putalpha(layer.filter(ImageFilter.GaussianBlur(blur)).point(lambda p: int(p*opacity)))
    canvas.alpha_composite(shadow)

def _solve_linear(matrix, vector):
    a=[list(row)+[v] for row,v in zip(matrix, vector)]
    for i in range(len(a)):
        pivot=max(range(i,len(a)),key=lambda j:abs(a[j][i]))
        a[i],a[pivot]=a[pivot],a[i]
        scale=a[i][i]
        if abs(scale)<1e-10: raise ValueError("Projeção degenerada.")
        a[i]=[v/scale for v in a[i]]
        for j in range(len(a)):
            if i==j:continue
            d=a[j][i]; a[j]=[v-d*w for v,w in zip(a[j],a[i])]
    return [row[-1] for row in a]

def _warp(image, points, size):
    src=[(0,0),(image.width-1,0),(image.width-1,image.height-1),(0,image.height-1)]
    matrix=[]; values=[]
    for (x,y),(u,v) in zip(points,src):
        matrix.extend(([x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]))
        values.extend((u,v))
    coeff=_solve_linear(matrix,values)
    return image.transform((size,size),Image.Transform.PERSPECTIVE,coeff,Image.Resampling.BICUBIC)

def _shade(rgb, factor):
    return tuple(max(0,min(255,round(c*factor))) for c in rgb)

def _projected_quad(side, face_size, z, yaw, pitch, roll):
    yaw,pitch,roll=map(math.radians,(yaw,pitch,roll))
    cy,sy=math.cos(yaw),math.sin(yaw)
    cp,sp=math.cos(pitch),math.sin(pitch)
    cr,sr=math.cos(roll),math.sin(roll)
    h=face_size/2; cam=side*3.5
    points=[]
    for x,y in ((-h,-h),(h,-h),(h,h),(-h,h)):
        x,z1=x*cy+z*sy,-x*sy+z*cy
        y,z1=y*cp-z1*sp,y*sp+z1*cp
        x,y=x*cr-y*sr,x*sr+y*cr
        k=cam/(cam-z1)
        points.append((side/2+x*k,side/2+y*k))
    return points

def render_icon(source, side, fill="#30384C", tint=None, angle=(18,12,-7)):
    # Projeta um bloco arredondado extrudado, com superfícies lateral e frontal separadas.
    # A marca é aplicada ao material antes da projeção (não é uma figurinha plana sobreposta).
    # A área da projeção é deliberadamente maior do que o slot final: nenhuma face, canto ou bisel toca a borda.
    logical=side*2; ss=round(logical*1.6); f=round(logical*.90); depth=logical*.16
    rgb=ImageColor.getrgb(fill)[:3]
    mask=Image.new("L",(f,f))
    ImageDraw.Draw(mask).rounded_rectangle((1,1,f-2,f-2),radius=round(f*.18),fill=255)
    block=Image.new("RGBA",(ss,ss))
    for i in range(13):
        z=-depth+depth*i/12
        shade=_shade(rgb,.48+.25*i/12)
        layer=Image.new("RGBA",(f,f),shade+(0,));layer.putalpha(mask)
        block.alpha_composite(_warp(layer,_projected_quad(ss,f,z,*angle),ss))
    # Gradiente de luz e bisel delicado na face, na cor da própria marca.
    v=Image.linear_gradient("L").resize((f,f))
    h=v.transpose(Image.Transpose.TRANSPOSE)
    light=Image.blend(v,h,.45)
    face=ImageOps.colorize(light,_shade(rgb,1.13),_shade(rgb,.91)).convert("RGBA")
    face.putalpha(mask)
    ImageDraw.Draw(face).rounded_rectangle((3,3,f-4,f-4),radius=round(f*.18),outline=_shade(rgb,1.22)+(255,),width=max(2,round(f*.012)))
    mark=contain(source,round(f*.72),round(f*.72))
    if tint:
        recolored=Image.new("RGBA",mark.size,ImageColor.getrgb(tint)[:3]+(255,))
        recolored.putalpha(mark.getchannel("A"));mark=recolored
    mpos=center_in(mark,(0,0,f,f))
    # Sombra curta dá relevo à marca, sem alterar a silhueta.
    raised=Image.new("RGBA",(f,f),(0,0,0,0))
    ma=Image.new("L",(f,f)); ma.paste(mark.getchannel("A"),(mpos[0]+2,mpos[1]+4))
    raised.putalpha(ma.filter(ImageFilter.GaussianBlur(2)).point(lambda v:int(v*.26)))
    face.alpha_composite(raised);face.alpha_composite(mark,mpos)
    block.alpha_composite(_warp(face,_projected_quad(ss,f,0,*angle),ss))
    bounds=block.getchannel("A").getbbox()
    if not bounds or min(bounds[0],bounds[1],ss-bounds[2],ss-bounds[3])<6:
        raise ValueError("Projeção excedeu a margem de segurança do ícone.")
    # Retira somente a transparência exterior, depois acomoda o objeto 3D inteiro no slot.
    block=contain(block.crop(bounds),round(side*.94),round(side*.94))
    return block

def glow_on_canvas(canvas,mask,pos,color,blur=18,opacity=.45):
    spread=Image.new("L",canvas.size);spread.paste(mask,pos)
    spread=spread.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(blur))
    layer=Image.new("RGBA",canvas.size,(ImageColor.getrgb(color)[:3] if isinstance(color,str) else tuple(color[:3]))+(0,))
    layer.putalpha(spread.point(lambda p:round(p*opacity)))
    canvas.alpha_composite(layer)

def icon_tile(canvas, source, rect, fill="#30384C", tint=None, angle=(18,12,-7)):
    block=render_icon(source,rect[2],fill,tint,angle)
    pos=center_in(block,rect)
    soft_shadow(canvas,block.getchannel("A"),pos,blur=15,opacity=.68,dy=12)
    rgb=ImageColor.getrgb(fill)[:3]
    glow_color=tuple(round(c*.7+255*.3) for c in rgb)
    glow_on_canvas(canvas,block.getchannel("A"),pos,glow_color,blur=19,opacity=.58)
    canvas.alpha_composite(block,pos)
    return bounding(pos,block)

def heading(canvas, text, font_path, color, top=26, max_width=1200, max_height=102):
    # Renderiza como uma máscara única; comprime a linha inteira, nunca glifos isolados.
    font = ImageFont.truetype(str(font_path), 140)
    try:
        font.set_variation_by_axes([800])
    except (OSError, AttributeError, ValueError):
        pass
    bbox = font.getbbox(text, stroke_width=1)
    mask = Image.new("L",(bbox[2]-bbox[0]+8,bbox[3]-bbox[1]+8))
    ImageDraw.Draw(mask).text((4-bbox[0],4-bbox[1]),text,font=font,fill=255,stroke_width=1)
    mask=mask.crop(mask.getbbox())
    scale = min(1, max_height/mask.height)
    h=round(mask.height*scale); natural_w=round(mask.width*scale)
    w=min(max_width,natural_w)
    mask=mask.resize((w,h),Image.Resampling.LANCZOS)
    pos=((WIDTH-w)//2, top+(max_height-h)//2)
    # Máscaras de quadro inteiro, para que sombra e brilho jamais sejam cortados. Sem contorno.
    shadow=Image.new("RGBA",canvas.size,(5,8,17,0))
    shifted=Image.new("L",canvas.size);shifted.paste(mask,(pos[0]+3,pos[1]+6))
    shadow.putalpha(shifted.filter(ImageFilter.GaussianBlur(9)).point(lambda p:round(p*.85)))
    canvas.alpha_composite(shadow)
    glow_on_canvas(canvas,mask,pos,color,blur=12,opacity=.57)
    title=Image.new("RGBA",(w,h),ImageColor.getrgb(color)+(255,))
    title.putalpha(mask); canvas.alpha_composite(title,pos)
    return {"bbox":bounding(pos,mask),"compression":round(w/natural_w,3)}

def render(background, character, icons, output, position="center", text="", font=DEFAULT_FONT, blur=5.5, darkness=.22, title_color="#FFFFFF", icon_colors=None, icon_tints=None):
    if not 2<=len(icons)<=4:
        raise ValueError("Forneça de 2 a 4 ícones.")
    text = " ".join(text.split()).upper()
    if text and (len(text.split())>4 or len(text)>72):
        raise ValueError("A chamada deve ser curta, com até quatro palavras.")
    if not math.isfinite(blur) or not math.isfinite(darkness) or not 0<=blur<=40 or not 0<=darkness<=.85:
        raise ValueError("Desfoque ou escurecimento inválido.")
    if icon_colors is not None and len(icon_colors)!=len(icons):
        raise ValueError("Uma cor por ícone, na mesma ordem.")
    if icon_tints is not None and len(icon_tints)!=len(icons):
        raise ValueError("Uma tinta por ícone, na mesma ordem.")
    with Image.open(background) as im:
        bg=ImageOps.fit(ImageOps.exif_transpose(im).convert("RGB"),(WIDTH,HEIGHT),Image.Resampling.LANCZOS)
    bg=bg.filter(ImageFilter.GaussianBlur(blur))
    # Evita fundo lavado se a imagem original for muito clara, mas preserva sua estrutura reconhecível.
    avg=ImageStat.Stat(bg.convert("L")).mean[0]
    dim=max(darkness,min(.76,1-113/max(1,avg)))
    bg=ImageEnhance.Brightness(bg).enhance(1-dim).convert("RGBA")
    # Sombras graduais mantêm a leitura sem apagar a origem do fundo.
    gradient=Image.new("L",(1,HEIGHT))
    gradient.putdata([int(74*max(0,1-y/200)+30*max(0,(y-500)/220)) for y in range(HEIGHT)])
    overlay=Image.new("RGBA",bg.size,(5,8,22,0)); overlay.putalpha(gradient.resize(bg.size)); bg.alpha_composite(overlay)
    char_rect, icon_rects = layout(position,len(icons),154 if text else 36)
    char=contain(rgba(character),char_rect[2],char_rect[3]); char_pos=(center_in(char,char_rect)[0],HEIGHT-char.height)
    # Preserve exatamente a pose e as cores do PNG canônico, sem espelhar.
    soft_shadow(bg,char.getchannel("A"),char_pos,blur=16,opacity=.75,dy=12)
    actual_icon_bounds=[]
    for i,(path,rect) in enumerate(zip(icons,icon_rects)):
        angles=((-25,18,-9),(23,16,10),(-16,-14,6),(26,18,-7))
        actual_icon_bounds.append(icon_tile(bg,rgba(path),rect,(icon_colors or ["#E5EAF5"]*len(icons))[i],(icon_tints or [None]*len(icons))[i],angles[i]))
    bg.alpha_composite(char,char_pos)
    title=heading(bg,text,font,title_color) if text else None
    bg.convert("RGB").save(output,quality=95)
    return {"position":position,"character":bounding(char_pos,char),"icons":actual_icon_bounds,"title":title,"resolution":[WIDTH,HEIGHT]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("background","character","output"):
        p.add_argument("--"+arg,required=True)
    p.add_argument("--icon",action="append",required=True,help="PNG/JPEG. Repetir 2–4 vezes, na ordem desejada.")
    p.add_argument("--position",choices=("left","center","right"),default="center")
    p.add_argument("--text",default="")
    p.add_argument("--font",default=DEFAULT_FONT)
    p.add_argument("--blur",type=float,default=5.5)
    p.add_argument("--darkness",type=float,default=.22)
    p.add_argument("--title-color",default="#FFFFFF")
    p.add_argument("--icon-color",action="append",help="Cor da base 3D, uma por ícone.")
    p.add_argument("--icon-tint",action="append",help="Cor opcional do símbolo, ou auto para preservar as cores.")
    a=p.parse_args()
    print(json.dumps(render(a.background,a.character,a.icon,a.output,a.position,a.text,a.font,a.blur,a.darkness,a.title_color,a.icon_color,[None if t=="auto" else t for t in a.icon_tint] if a.icon_tint else None),ensure_ascii=False))
if __name__=="__main__":
    main()
