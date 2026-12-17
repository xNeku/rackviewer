import sys
from PIL import Image
src=sys.argv[1]+'/elevation-images/'
for n,f,w in [('c9500','Cisco/cisco-c9500-16x.front.png',1800),('c9300-48','Cisco/cisco-c9300-48p.front.png',1800),('c9300-24','Cisco/cisco-c9300-24p.front.png',1800),('isr4331','Cisco/cisco-isr4331.rear.png',1800),('c9800','Cisco/cisco-c9800-40-k9.front.png',1800),('ie3300','Cisco/cisco-ie-3300-8u2x.front.png',700),('ie4000','Cisco/cisco-ie-4000-16t4g-e.front.png',700),('c9200','Cisco/cisco-c9200-24p.front.png',1800),('c2960x','Cisco/cisco-ws-c2960x-24ts-l.front.png',1800),('ats','APC/apc-ap4421a.front.jpg',1800)]:
    p=src+f
    if len(sys.argv)>2 and n not in sys.argv[2:]: continue
    i=Image.open(p).convert('RGBA')
    i.resize((w,round(i.height*w/i.width)),Image.LANCZOS).save(f'img/{n}.webp',quality=86)
