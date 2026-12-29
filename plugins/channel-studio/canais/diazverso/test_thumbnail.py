"""Testa PNG de saída com ativos sintéticos e fonte autorizada do pacote."""
import tempfile
import unittest
from pathlib import Path
from PIL import Image, ImageDraw
from thumbnail import parser, render

class ThumbnailTest(unittest.TestCase):
    def test_render(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            Image.new("RGB",(640,360),(37,45,66)).save(p/"background.png")
            ch=Image.new("RGBA",(200,400))
            ImageDraw.Draw(ch).ellipse((0,0,199,399),fill=(230,60,70,255))
            ch.save(p/"character.png")
            font=Path(__file__).parent/"assets/brand/fonts/anton/Anton-Regular.ttf"
            args=parser().parse_args(["--character",str(p/"character.png"),"--background",str(p/"background.png"),"--font",str(font),"--word","TESTE","--color","#EE9933","--output",str(p/"output.png")])
            render(args)
            with Image.open(p/"output.png") as img:
                self.assertEqual(img.size,(1280,720))
                self.assertEqual(img.mode,"RGB")
                self.assertEqual(img.getpixel((640,360)),(230,60,70))
            args.word="duas palavras"
            with self.assertRaises(ValueError): render(args)

if __name__=="__main__": unittest.main()
