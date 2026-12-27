exec(open('v1.py').read())
import os
import io
from PIL import Image
S='/home/claude/pwa/site/'
src=open('t3d.py').read();JS=src[src.index('g.evaluate("""')+14:src.index('""",[W,H,ch])')].replace('dpr:2.5','dpr:3,nologo:1')
for ch in(0,1):
    for n,H in(('t',429),('s',364)):
        g=b.new_context(viewport={'width':500,'height':H},device_scale_factor=3).new_page();g.goto('http://localhost:8088/manifest.webmanifest');g.set_content(f'<body style="margin:0;background:#14171d"><canvas id=c style="width:500px;height:{H}px;display:block"></canvas>');g.evaluate(JS,[500,H,ch]);g.wait_for_timeout(3500);g.evaluate("L3.msg({at:0})");Image.open(io.BytesIO(g.screenshot())).convert('RGB').save(f'{S}g{ch}{n}.webp','WEBP',quality=90,method=6);print(ch,n,os.path.getsize(f'{S}g{ch}{n}.webp')) if 'os' in globals() else 0
