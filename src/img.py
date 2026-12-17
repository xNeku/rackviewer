import sys
from PIL import Image
src=sys.argv[1]+'/elevation-images/Cisco/cisco-'
for n,f,w in [('c9500','c9500-16x.front',1800),('c9300-48','c9300-48p.front',1800),('c9300-24','c9300-24p.front',1800),('isr4331','isr4331.rear',1800),('c9800','c9800-40-k9.front',1800),('ie3300','ie-3300-8u2x.front',700),('ie4000','ie-4000-16t4g-e.front',700)]:
    i=Image.open(src+f+'.png').convert('RGBA')
    i.resize((w,round(i.height*w/i.width)),Image.LANCZOS).save(f'img/{n}.webp',quality=86)
