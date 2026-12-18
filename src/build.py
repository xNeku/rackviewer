import base64,json,pathlib
r=pathlib.Path(__file__).resolve().parent.parent
enc=lambda p:'data:image/webp;base64,'+base64.b64encode(p.read_bytes()).decode()
img={}
for d,pre in((r/'img',''),(r/'src/img',''),(r/'src/limg','L_')):
    if d.exists():img.update({pre+p.stem:enc(p) for p in sorted(d.glob('*.webp'))})
lib=(r/'src/lib.json').read_text() if (r/'src/lib.json').exists() else '[]'
t=(r/'src/app.html').read_text().replace('/*IMG*/{}',json.dumps(img)).replace('/*LIB*/[]',lib.strip())
(r/'dist').mkdir(exist_ok=True);(r/'dist/armarios.html').write_text(t,encoding='utf-8')
print(round(len(t)/1e6,2),'MB',len(img),'imgs')
