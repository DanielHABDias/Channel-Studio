"""Compositor editável de thumbnail 16:9. Requer Pillow."""
import argparse
from PIL import Image, ImageColor, ImageDraw, ImageFilter, ImageFont, ImageOps

WIDTH, HEIGHT = 1280, 720

def image_rgba(path):
    return Image.open(path).convert("RGBA")

def placed(image, x, y, height):
    bounds = image.getbbox()
    if not bounds:
        raise ValueError("PNG sem conteúdo visível")
    image = image.crop(bounds)
    image = image.resize((max(1, round(image.width*height/image.height)), height), Image.Resampling.LANCZOS)
    return image, (round(x*WIDTH-image.width/2), round(y*HEIGHT-image.height/2))

def gradient_mask(word, font, color, size, outline):
    x0,y0,x1,y1=font.getbbox(word)
    raw=Image.new("L",(x1-x0+32,y1-y0+32))
    ImageDraw.Draw(raw).text((16-x0,16-y0),word,font=font,fill=255)
    mask = raw.crop(raw.getbbox()).resize(size, Image.Resampling.LANCZOS)
    rgb = ImageColor.getrgb(color)[:3]
    gradient = Image.new("RGBA",(1,size[1]))
    gradient.putdata([tuple(round(v+(255-v)*y/max(1,size[1]-1)) for v in rgb)+(255,) for y in range(size[1])])
    gradient = gradient.resize(size)
    gradient.putalpha(mask)
    if outline:
        margin=outline+2
        padded=Image.new("L",(size[0]+2*margin,size[1]+2*margin))
        padded.paste(mask,(margin,margin))
        edge=padded.filter(ImageFilter.MaxFilter(2*outline+1))
        layer=Image.new("RGBA",padded.size,"white"); layer.putalpha(edge)
        layer.alpha_composite(gradient,(margin,margin))
        return layer, margin
    return gradient,0

def render(a):
    if not a.word.isalpha() or len(a.word)>12:
        raise ValueError("Use uma palavra curta, sem espaço, de até 12 letras")
    for key in ("character_x","character_y","object_x","object_y"):
        if not 0<=getattr(a,key)<=1: raise ValueError("posição relativa deve estar entre 0 e 1")
    if not 0<a.character_scale<=1.5 or not 0<a.object_scale<=1: raise ValueError("escala inválida")
    if min(a.padding,a.gap,a.outline,a.shadow,a.blur,a.object_censor_strength)<0 or a.padding>100 or a.outline>12: raise ValueError("margens/efeitos inválidos")
    bg=ImageOps.fit(image_rgba(a.background),(WIDTH,HEIGHT)).filter(ImageFilter.GaussianBlur(a.blur))
    char,pos=placed(image_rgba(a.character),a.character_x,a.character_y,round(a.character_scale*HEIGHT))
    if pos[0]<0 or pos[0]+char.width>WIDTH: raise ValueError("personagem fora do quadro; ajuste escala e x")
    bg.alpha_composite(char,pos)
    if a.object:
        obj,opos=placed(image_rgba(a.object),a.object_x,a.object_y,round(a.object_scale*HEIGHT))
        alpha=obj.getchannel("A")
        if a.object_censor=="blur":
            obj=obj.filter(ImageFilter.GaussianBlur(a.object_censor_strength))
        elif a.object_censor=="mosaic":
            n=max(2,a.object_censor_strength)
            obj=obj.resize((max(1,obj.width//n),max(1,obj.height//n)),Image.Resampling.BOX).resize(obj.size,Image.Resampling.NEAREST)
        obj.putalpha(alpha)
        bg.alpha_composite(obj,opos)
    font=ImageFont.truetype(a.font,256)
    left=max(0,pos[0]-a.gap-a.padding)
    right=max(0,WIDTH-a.padding-pos[0]-char.width-a.gap)
    word=a.word.upper()
    # Escolhe a divisão que maximiza a menor largura por letra; nenhum caractere some.
    splits=range(1,len(word)) if len(word)>1 else range(2)
    split=max(splits,key=lambda n:min(left/max(1,n),right/max(1,len(word)-n)) if 0<n<len(word) else (left if n else right))
    for text,x,width in [(word[:split],a.padding,left),(word[split:],WIDTH-a.padding-right,right)]:
        if not text: continue
        if width/len(text)<20: raise ValueError("texto sem espaço legível; reduza ou desloque o personagem")
        layer,margin=gradient_mask(text,font,a.color,(width,HEIGHT-2*a.padding),a.outline)
        xy=(x-margin,a.padding-margin)
        if a.shadow:
            shadow=Image.new("RGBA",layer.size,"black")
            shadow.putalpha(layer.getchannel("A").filter(ImageFilter.GaussianBlur(a.shadow)))
            bg.alpha_composite(shadow,(xy[0]+a.shadow//2,xy[1]+a.shadow//2))
        bg.alpha_composite(layer,xy)
    bg.convert("RGB").save(a.output,format="PNG")

def parser():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("character","background","font","word","color","output"):
        p.add_argument("--"+arg,required=True)
    p.add_argument("--object")
    p.add_argument("--object-censor",choices=("none","blur","mosaic"),default="none")
    p.add_argument("--object-censor-strength",type=int,default=12)
    for key,default in (("character-x",.5),("character-y",.53),("character-scale",.9),("object-x",.5),("object-y",.77),("object-scale",.25)):
        p.add_argument("--"+key,type=float,default=default)
    for key,default in (("padding",20),("gap",8),("outline",2),("shadow",5),("blur",15)):
        p.add_argument("--"+key,type=int,default=default)
    return p

if __name__=="__main__":
    render(parser().parse_args())
