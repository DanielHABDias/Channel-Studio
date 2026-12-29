"""Testa PNG de saída com ativos sintéticos e fonte autorizada do pacote."""
import tempfile
import unittest
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from thumbnail import parser, render, crop_character, gradient, fit_word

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

if __name__=="__main__": unittest.main()
