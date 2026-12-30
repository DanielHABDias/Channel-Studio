import tempfile, unittest
from pathlib import Path
from PIL import Image, ImageDraw
from thumbnail import render, render_icon, WIDTH, HEIGHT

class ThumbnailTest(unittest.TestCase):
    def test_all_layouts(self):
        with tempfile.TemporaryDirectory() as root:
            p=Path(root); bg=p/'bg.png'; char=p/'char.png'; icon=p/'icon.png'; out=p/'out.jpg'
            Image.new('RGB',(1280,720),'#8899aa').save(bg)
            raw=Image.new('RGBA',(200,300)); ImageDraw.Draw(raw).ellipse((10,10,190,290),fill='purple'); raw.save(char)
            raw=Image.new('RGBA',(300,180)); ImageDraw.Draw(raw).rectangle((10,10,280,170),fill='red'); raw.save(icon)
            overlap=lambda a,b: min(a[2],b[2])>max(a[0],b[0]) and min(a[3],b[3])>max(a[1],b[1])
            for pos in ('left','center','right'):
                for n in range(2,5):
                    for title in ('','QUAL LINGUAGEM ESCOLHER?'):
                        with self.subTest(pos=pos,n=n,title=title):
                            m=render(bg,char,[icon]*n,out,pos,title)
                            boxes=[m['character'],*m['icons']]+([m['title']['bbox']] if m['title'] else [])
                            self.assertEqual(len(m['icons']),n)
                            self.assertEqual(m['character'][3],HEIGHT)
                            for k,a in enumerate(boxes):
                                self.assertTrue(0<=a[0]<a[2]<=WIDTH and 0<=a[1]<a[3]<=HEIGHT)
                                for b in boxes[k+1:]: self.assertFalse(overlap(a,b),(a,b,m))
                            with Image.open(out) as im:self.assertEqual(im.size,(WIDTH,HEIGHT))
                            if pos=='center':
                                self.assertEqual(sum(b[2]<m['character'][0] for b in m['icons']),(n+1)//2)
                            elif pos=='left':self.assertTrue(all(b[0]>=m['character'][2] for b in m['icons']))
                            else:self.assertTrue(all(b[2]<=m['character'][0] for b in m['icons']))
            with self.assertRaises(ValueError):render(bg,char,[icon],out)
            with self.assertRaises(ValueError):render(bg,char,[icon]*5,out)
            with self.assertRaises(ValueError):render(bg,char,[icon]*2,out,text='UMA FRASE GRANDE DEMAIS AQUI')

    def test_projection_has_room(self):
        sample=Image.new("RGBA",(128,128));ImageDraw.Draw(sample).rectangle((10,10,118,118),fill="orange")
        for angle in ((-25,18,-9),(23,16,10),(-16,-14,6),(26,18,-7)):
            tile=render_icon(sample,220,"#3D8EFB",None,angle)
            self.assertLessEqual(max(tile.size),round(220*.94))
            self.assertGreater(min(tile.size),160)
if __name__=='__main__':unittest.main()
