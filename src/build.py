import base64,json,pathlib
r=pathlib.Path(__file__).resolve().parent.parent
img={p.stem:'data:image/webp;base64,'+base64.b64encode(p.read_bytes()).decode() for p in sorted((r/'img').glob('*.webp'))}
(r/'dist/armarios.html').write_text((r/'src/app.html').read_text().replace('/*IMG*/{}',json.dumps(img)),encoding='utf-8')
