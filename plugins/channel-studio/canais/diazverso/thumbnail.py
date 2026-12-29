"""Compositor editável de thumbnail 16:9. Requer Pillow."""
import argparse
import random
from PIL import Image, ImageChops, ImageColor, ImageEnhance, ImageDraw, ImageFilter, ImageFont, ImageOps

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

def gradient(mask,color,intensity,seed,white_start):
    rgb=ImageColor.getrgb(color)[:3]
    warm_white=(255,249,239)
    im=Image.new("RGBA",(1,mask.height))
    im.putdata([tuple(round(v+(end-v)*max(0,(y/max(1,mask.height-1)-white_start)/(1-white_start))) for v,end in zip(rgb,warm_white))+(255,) for y in range(mask.height)])
    im=im.resize(mask.size)
    if intensity:
        rng=random.Random(seed)
        material=Image.new("L",(max(2,mask.width//5),max(2,mask.height//5)))
        material.putdata([rng.randrange(256) for _ in range(material.width*material.height)])
        material=material.resize(mask.size,Image.Resampling.BICUBIC)
        fine=Image.new("L",mask.size)
        fine.putdata([rng.randrange(256) for _ in range(mask.width*mask.height)])
        noise=Image.blend(material,fine,.35).point(lambda v:round(255-intensity*(255-v)))
        im=Image.merge("RGBA",tuple(ImageChops.multiply(channel,noise) for channel in im.split()[:3])+(Image.new("L",mask.size,255),))
    im.putalpha(mask)
    return im

def coverage(glyph,occlusion):
    def intensity(im): return sum(i*n for i,n in enumerate(im.histogram()))
    return intensity(ImageChops.multiply(glyph,occlusion))/max(1,intensity(glyph))

def overlay_object(a,bg):
    if not a.object:return
    obj,opos=placed(image_rgba(a.object),a.object_x,a.object_y,round(a.object_scale*HEIGHT))
    bg.alpha_composite(obj,opos)

def fit_word(word,font,width,height,tracking,cover,center,max_occlusion):
    full,glyphs=word_masks(word,font,width,height,tracking)
    fractions=[coverage(g,cover) for g in glyphs]
    if max(fractions)<=max_occlusion:
        return full,fractions,0
    # Redistribuição contínua por glifo: amplia os dois glifos que atravessam
    # a silhueta e comprime os demais, sem espaço vazio entre grupos.
    if len(word)<2:
        raise ValueError("A letra única está muito encoberta; mude a âncora do personagem")
    shapes=[]
    for glyph in glyphs:
        box=glyph.getbbox()
        shapes.append(glyph.crop((box[0],0,box[2],height)))
    gap=max(2,min(8,tracking+8))
    splits=sorted(range(1,len(word)),key=lambda i:abs(i/len(word)-center/width))
    best=None
    def allocate(items,total,inner,stretch):
        natural=[g.width*(stretch if index==inner else 1) for index,g in enumerate(items)]
        available=total-gap*(len(items)-1)
        widths=[round(available*n/sum(natural)) for n in natural]
        widths[-1]+=available-sum(widths)
        return widths
    def place_batch(widths,offset,selected):
        output=[]
        for shape,w in zip(selected,widths):
            output.append((shape,w,offset)); offset+=w+gap
        return output
    def assess(layout,preview=True):
        factor=4 if preview else 1
        fractions=[]
        for shape,w,x in layout:
            if w<28:return None
            crop=cover.crop((x,0,x+w,height))
            dimensions=(max(1,w//factor),max(1,height//factor))
            glyph=shape.resize(dimensions,Image.Resampling.LANCZOS)
            fractions.append(coverage(glyph,crop.resize(dimensions,Image.Resampling.BOX)))
        return fractions
    for split in splits:
        for shift in (0,-24,24,-48,48,-72,72):
            boundary=round(center+shift)
            left=boundary-gap//2; right_start=left+gap
            for stretch in (1,1.3,1.7,2.2,2.8,3.5,4.4,5.5):
                for extra in (1,1.25):
                    lw=allocate(shapes[:split],left,split-1,stretch*extra)
                    rw=allocate(shapes[split:],width-right_start,0,stretch)
                    layout=place_batch(lw,0,shapes[:split])+place_batch(rw,right_start,shapes[split:])
                    hidden=assess(layout)
                    if hidden is None:continue
                    score=max(hidden)+.015*stretch+.0005*abs(shift)
                    if best is None or score<best[0]:best=(score,layout,hidden)
                    if max(hidden)<=max_occlusion-.015:
                        exact=assess(layout,False)
                        if exact and max(exact)<=max_occlusion:
                            result=Image.new("L",(width,height))
                            for shape,w,x in layout:result.paste(shape.resize((w,height),Image.Resampling.LANCZOS),(x,0))
                            return result,exact,gap
    # Confirme o melhor candidato em resolução integral.
    if best:
        exact=assess(best[1],False)
        if exact and max(exact)<=max_occlusion:
            result=Image.new("L",(width,height))
            for shape,w,x in best[1]:result.paste(shape.resize((w,height),Image.Resampling.LANCZOS),(x,0))
            return result,exact,gap
    raise ValueError("Não cabe uma palavra legível com esta silhueta; escolha palavra/posição mais adequada")

def render(a):
    if not a.word.isalpha() or len(a.word)>12:
        raise ValueError("Use uma palavra curta, sem espaço, de até 12 letras")
    for key in ("character_x","character_y","object_x","object_y"):
        if not 0<=getattr(a,key)<=1: raise ValueError("posição relativa deve estar entre 0 e 1")
    if not 0<a.character_scale<=1.5 or not 0<a.object_scale<=1 or not .2<=a.crop_ratio<=1: raise ValueError("escala/crop inválido")
    if not 0<=a.shadow_opacity<=1 or not 0<=a.max_occlusion<=.6 or not 0<=a.texture_intensity<=.35 or not 0<=a.glow_opacity<=1 or not 0<=a.white_start<1 or not 0<=a.background_darkness<1: raise ValueError("opacidade/oclusão/textura inválida")
    if min(a.padding,a.shadow_blur,a.glow_blur,a.blur)<0 or a.padding>100 or not -8<=a.tracking<=24: raise ValueError("margens/efeitos inválidos")
    bg=ImageOps.fit(image_rgba(a.background),(WIDTH,HEIGHT)).filter(ImageFilter.GaussianBlur(a.blur))
    bg=ImageEnhance.Brightness(bg).enhance(1-a.background_darkness)
    source=crop_character(image_rgba(a.character),a.crop,a.crop_ratio)
    char,pos=placed(source,a.character_x,a.character_y,round(a.character_scale*HEIGHT),crop=False)
    if pos[1]<0: pos=(pos[0],0)
    canvas=Image.new("RGBA",(WIDTH,HEIGHT)); canvas.alpha_composite(char,pos); overlay_object(a,canvas)
    font=ImageFont.truetype(a.font,256)
    width,height=WIDTH-2*a.padding,HEIGHT-2*a.padding
    cover=canvas.getchannel("A").crop((a.padding,a.padding,WIDTH-a.padding,HEIGHT-a.padding))
    mask,fractions,gap=fit_word(a.word.upper(),font,width,height,a.tracking,cover,a.character_x*WIDTH-a.padding,a.max_occlusion)
    shadow_mask=Image.new("L",(WIDTH,HEIGHT))
    shadow_mask.paste(mask,(a.padding+a.shadow_x,a.padding+a.shadow_y))
    shadow=Image.new("RGBA",(WIDTH,HEIGHT),"black")
    shadow.putalpha(shadow_mask.filter(ImageFilter.GaussianBlur(a.shadow_blur)).point(lambda x:round(x*a.shadow_opacity)))
    bg.alpha_composite(shadow)
    glow_mask=Image.new("L",(WIDTH,HEIGHT))
    glow_mask.paste(mask,(a.padding,a.padding))
    glow=Image.new("RGBA",(WIDTH,HEIGHT),a.color)
    glow.putalpha(glow_mask.filter(ImageFilter.GaussianBlur(a.glow_blur)).point(lambda x:round(x*a.glow_opacity)))
    bg.alpha_composite(glow)
    bg.alpha_composite(gradient(mask,a.color,a.texture_intensity,a.texture_seed,a.white_start),(a.padding,a.padding))
    bg.alpha_composite(canvas)
    bg.convert("RGB").save(a.output,format="PNG")
    return {"character_scale":a.character_scale,"letter_occlusion":fractions,"internal_gap":gap,"character_top":pos[1]}

def parser():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("character","background","font","word","color","output"):
        p.add_argument("--"+arg,required=True)
    p.add_argument("--object")
    p.add_argument("--crop",choices=("auto","waist","full"),default="auto")
    p.add_argument("--crop-ratio",type=float,default=.56)
    for key,default in (("character-x",.5),("character-y",.51),("character-scale",.94),("object-x",.5),("object-y",.77),("object-scale",.25),("shadow-opacity",.5),("max-occlusion",.55),("texture-intensity",.10),("white-start",.48),("background-darkness",.46),("glow-opacity",.4)):
        p.add_argument("--"+key,type=float,default=default)
    for key,default in (("padding",20),("tracking",-6),("shadow-x",4),("shadow-y",8),("shadow-blur",10),("glow-blur",16),("blur",6),("texture-seed",42)):
        p.add_argument("--"+key,type=int,default=default)
    return p

if __name__=="__main__":
    print(render(parser().parse_args()))
