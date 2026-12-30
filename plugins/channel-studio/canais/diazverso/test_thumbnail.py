"""Testa PNG de saída com ativos sintéticos e fonte autorizada do pacote."""
import tempfile
import unittest
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from PIL import ImageChops
from thumbnail import parser, render, crop_character, gradient, fit_word, word_masks

class ThumbnailTest(unittest.TestCase):
    def test_render(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            Image.new("RGB",(640,360),(37,45,66)).save(p/"background.png")
            ch=Image.new("RGBA",(200,400))
            d=ImageDraw.Draw(ch)
            d.ellipse((55,0,145,90),fill=(230,60,70,255))
            d.rectangle((20,85,180,215),fill=(230,60,70,255))
            d.rectangle((40,210,90,399),fill=(55,80,170,255))
            d.rectangle((110,210,160,399),fill=(55,80,170,255))
            ch.save(p/"character.png")
            font=Path(__file__).parent/"assets/brand/fonts/anton/Anton-Regular.ttf"
            args=parser().parse_args(["--character",str(p/"character.png"),"--background",str(p/"background.png"),"--font",str(font),"--word","LUAR","--color","#EE9933","--output",str(p/"output.png")])
            result=render(args)
            self.assertLessEqual(max(result["letter_occlusion"]), args.max_occlusion)
            self.assertEqual(result["character_scale"],args.character_scale)
            self.assertLessEqual(result["internal_gap"],120)
            self.assertEqual(args.blur,6)
            self.assertAlmostEqual(args.background_darkness,.46)
            self.assertAlmostEqual(args.white_start,.48)
            self.assertGreaterEqual(result["character_top"],14)
            self.assertLessEqual(result["character_top"],30)
            waist=crop_character(ch,"auto",.51)
            self.assertLess(waist.height,ch.height)
            self.assertNotIn((55,80,170,255),[color for _,color in waist.getcolors()])
            self.assertEqual(crop_character(ch,"full",.56).height,ch.height)
            self.assertEqual(crop_character(ch.crop((0,0,200,190)),"auto",.56).height,190)
            with Image.open(p/"output.png") as img:
                self.assertEqual(img.size,(1280,720))
                self.assertEqual(img.mode,"RGB")
                self.assertTrue(any(color==(230,60,70) for _,color in img.getcolors(1000000)))
            mask=Image.new("L",(20,100),255)
            g=gradient(mask,"#AA1122",0,42,.62)
            self.assertEqual(g.getpixel((0,50)),(170,17,34,255))
            self.assertEqual(g.getpixel((0,99)),(255,249,239,255))
            self.assertEqual(gradient(mask,"#AA1122",.2,42,.62).tobytes(),gradient(mask,"#AA1122",.2,42,.62).tobytes())
            self.assertNotEqual(gradient(mask,"#AA1122",.02,42,.62).tobytes(),gradient(mask,"#AA1122",.08,42,.62).tobytes())
            self.assertNotEqual(gradient(mask,"#AA1122",.02,42,.62).tobytes(),gradient(mask,"#AA1122",.02,43,.62).tobytes())
            with self.assertRaisesRegex(ValueError,"ficaria encoberta"):
                fit_word("TESTE",ImageFont.truetype(str(font),256),1240,680,-6,Image.new("L",(1240,680),255),.72)
            args.word="duas palavras"
            with self.assertRaises(ValueError): render(args)

    def test_adaptive_planeta_rochas(self):
        # Same proportions for every glyph; different silhouettes and colors.
        fontpath=Path(__file__).parent/"assets/brand/fonts/anton/Anton-Regular.ttf"
        font=ImageFont.truetype(str(fontpath),256)
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            bg=Image.new("RGB",(640,360),"#414050")
            ImageDraw.Draw(bg).rectangle((20,20,580,180),fill="#888A83")
            bg.save(p/"background.png")
            for word,color,wide in (("PLANETA","#F7D71B",False),("ROCHAS","#358DFF",True)):
                with self.subTest(word=word):
                    ch=Image.new("RGBA",(200,400))
                    draw=ImageDraw.Draw(ch)
                    draw.ellipse((60,0,140,80),fill="#FA2030")
                    draw.polygon([(85,70),(40 if wide else 65,95),(32 if wide else 52,210),
                                  (160 if wide else 145,210),(178 if wide else 136,95),(115,70)],fill="#FA2030")
                    draw.rectangle((75,200,125,399),fill="#324292")
                    ch.save(p/"character.png")
                    args=parser().parse_args(["--character",str(p/"character.png"),"--background",str(p/"background.png"),
                        "--font",str(fontpath),"--word",word,"--color",color,"--output",str(p/(word+".png"))])
                    result=render(args)
                    self.assertEqual(len(result["letter_occlusion"]),len(word))
                    self.assertLess(max(result["letter_occlusion"]),.999)
                    self.assertLessEqual(result["internal_gap"],120)
                    self.assertLessEqual(result["character_top"],30)
                    with Image.open(p/(word+".png")) as img:
                        self.assertEqual(img.size,(1280,720))
                        self.assertEqual(img.mode,"RGB")
                    # For the same silhouette width, no center letter receives a separate scale.
                    # Reconstruct the only valid output: all glyphs from one word-wide transform,
                    # optionally translated together across the gap.
                    cover=Image.new("L",(640,350))
                    ImageDraw.Draw(cover).rectangle((270 if wide else 290,0,380 if wide else 345,349),fill=255)
                    actual,_,gap=fit_word(word,font,640,350,-6,cover,.72)
                    candidates=[]
                    for spacing in (-6,-8,-4,0):
                        _,glyphs=word_masks(word,font,640-gap,350,spacing)
                        for split in (range(1,len(word)) if gap else [len(word)]):
                            candidate=Image.new("L",(640,350))
                            for i,g in enumerate(glyphs):
                                layer=Image.new("L",(640,350))
                                layer.paste(g,(gap if i>=split else 0,0))
                                candidate=ImageChops.lighter(candidate,layer)
                            candidates.append(candidate)
                    self.assertTrue(any(ImageChops.difference(actual,g).getbbox() is None for g in candidates))

if __name__=="__main__": unittest.main()
