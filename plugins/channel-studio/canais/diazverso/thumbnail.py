"""Compositor editável de thumbnail 16:9. Requer Pillow."""
import argparse
from PIL import Image, ImageChops, ImageColor, ImageDraw, ImageFilter, ImageFont, ImageOps

WIDTH, HEIGHT = 1280, 720

def image_rgba(path):
    return Image.open(path).convert("RGBA")

def crop_character(image, mode, ratio):
    bounds=image.getbbox()
    if not bounds: raise ValueError("PNG sem conteúdo visível")
    image=image.crop(bounds)
    if mode=="waist" or (mode=="auto" and image.height/image.width>=1.5):
        image=image.crop((0,0,image.width,round(image.height*ratio)))
    return image

def placed(image, x, y, height, crop=True):
    if crop:
        bounds=image.getbbox()
        if not bounds: raise ValueError("PNG sem conteúdo visível")
        image=image.crop(bounds)
    image=image.resize((max(1,round(image.width*height/image.height)),height),Image.Resampling.LANCZOS)
    return image,(round(x*WIDTH-image.width/2),round(y*HEIGHT-image.height/2))

def word_masks(word,font,width,height,tracking):
    size=font.getbbox(word)
    offsets=[round(font.getlength(word[:i])+i*tracking) for i in range(len(word))]
    glyphs=[]
    for letter,x in zip(word,offsets):
        layer=Image.new("L",(max(1,round(font.getlength(word)+(len(word)-1)*tracking))+64,size[3]-size[1]+64))
        ImageDraw.Draw(layer).text((32+x,32-size[1]),letter,font=font,fill=255)
        glyphs.append(layer)
    mask=Image.new("L",glyphs[0].size)
    for glyph in glyphs: mask=ImageChops.lighter(mask,glyph)
    box=mask.getbbox()
    return (mask.crop(box).resize((width,height),Image.Resampling.LANCZOS),
            [g.crop(box).resize((width,height),Image.Resampling.LANCZOS) for g in glyphs])

def gradient(mask,color):
    rgb=ImageColor.getrgb(color)[:3]
    im=Image.new("RGBA",(1,mask.height))
    im.putdata([tuple(round(v+(255-v)*y/max(1,mask.height-1)) for v in rgb)+(255,) for y in range(mask.height)])
    im=im.resize(mask.size); im.putalpha(mask)
    return im

def coverage(glyph,occlusion):
    def intensity(im): return sum(i*n for i,n in enumerate(im.histogram()))
    return intensity(ImageChops.multiply(glyph,occlusion))/max(1,intensity(glyph))

def overlay_object(a,bg):
    if not a.object:return
    obj,opos=placed(image_rgba(a.object),a.object_x,a.object_y,round(a.object_scale*HEIGHT))
    alpha=obj.getchannel("A")
    if a.object_censor=="blur":
        obj=obj.filter(ImageFilter.GaussianBlur(a.object_censor_strength))
    elif a.object_censor=="mosaic":
        n=max(2,a.object_censor_strength)
        obj=obj.resize((max(1,obj.width//n),max(1,obj.height//n)),Image.Resampling.BOX).resize(obj.size,Image.Resampling.NEAREST)
    obj.putalpha(alpha)
    bg.alpha_composite(obj,opos)

def render(a):
    if not a.word.isalpha() or len(a.word)>12:
        raise ValueError("Use uma palavra curta, sem espaço, de até 12 letras")
    for key in ("character_x","character_y","object_x","object_y"):
        if not 0<=getattr(a,key)<=1: raise ValueError("posição relativa deve estar entre 0 e 1")
    if not 0<a.character_scale<=1.5 or not 0<a.object_scale<=1 or not .2<=a.crop_ratio<=1: raise ValueError("escala/crop inválido")
    if not 0<=a.shadow_opacity<=1 or not 0<=a.max_occlusion<=.6: raise ValueError("opacidade/oclusão inválida")
    if min(a.padding,a.shadow_blur,a.blur,a.object_censor_strength)<0 or a.padding>100 or not -8<=a.tracking<=24: raise ValueError("margens/efeitos inválidos")
    bg=ImageOps.fit(image_rgba(a.background),(WIDTH,HEIGHT)).filter(ImageFilter.GaussianBlur(a.blur))
    font=ImageFont.truetype(a.font,256)
    mask,glyphs=word_masks(a.word.upper(),font,WIDTH-2*a.padding,HEIGHT-2*a.padding,a.tracking)
    shadow_mask=Image.new("L",(WIDTH,HEIGHT))
    shadow_mask.paste(mask,(a.padding+a.shadow_x,a.padding+a.shadow_y))
    shadow=Image.new("RGBA",(WIDTH,HEIGHT),"black")
    shadow.putalpha(shadow_mask.filter(ImageFilter.GaussianBlur(a.shadow_blur)).point(lambda x:round(x*a.shadow_opacity)))
    bg.alpha_composite(shadow)
    bg.alpha_composite(gradient(mask,a.color),(a.padding,a.padding))
    source=crop_character(image_rgba(a.character),a.crop,a.crop_ratio)
    # Reduz o personagem somente até que nenhuma letra fique majoritariamente escondida.
    scale=a.character_scale
    while scale>=.2:
        char,pos=placed(source,a.character_x,a.character_y,round(scale*HEIGHT),crop=False)
        if pos[1]<0:
            pos=(pos[0],0)
        if a.crop!="full" and pos[1]+char.height>HEIGHT:
            pos=(pos[0],max(0,HEIGHT-char.height))
        canvas=Image.new("RGBA",(WIDTH,HEIGHT))
        canvas.alpha_composite(char,pos)
        overlay_object(a,canvas)
        cover=canvas.getchannel("A").crop((a.padding,a.padding,WIDTH-a.padding,HEIGHT-a.padding))
        fractions=[coverage(g,cover) for g in glyphs]
        if max(fractions)<=a.max_occlusion:
            bg.alpha_composite(canvas)
            bg.convert("RGB").save(a.output,format="PNG")
            return {"character_scale":scale,"letter_occlusion":fractions}
        scale-=.04
    raise ValueError("Texto encoberto: ajuste personagem, objeto, âncora ou palavra")

def parser():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("character","background","font","word","color","output"):
        p.add_argument("--"+arg,required=True)
    p.add_argument("--object")
    p.add_argument("--crop",choices=("auto","waist","full"),default="auto")
    p.add_argument("--crop-ratio",type=float,default=.56)
    p.add_argument("--object-censor",choices=("none","blur","mosaic"),default="none")
    p.add_argument("--object-censor-strength",type=int,default=12)
    for key,default in (("character-x",.5),("character-y",.8),("character-scale",.9),("object-x",.5),("object-y",.77),("object-scale",.25),("shadow-opacity",.75),("max-occlusion",.55)):
        p.add_argument("--"+key,type=float,default=default)
    for key,default in (("padding",20),("tracking",0),("shadow-x",8),("shadow-y",12),("shadow-blur",12),("blur",15)):
        p.add_argument("--"+key,type=int,default=default)
    return p

if __name__=="__main__":
    print(render(parser().parse_args()))
