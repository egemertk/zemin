import base64,io
from PIL import Image
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);g=b.new_page();g.on('pageerror',lambda e:print(e));g.on('console',lambda m:print(m.text[:300]) if m.type=='error' else 0)
    g.goto('file:///tmp/tac/index.html');g.wait_for_function("window.HAZ",timeout=60000);u=g.evaluate("TAC(.3,7.4,.62)");Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).save('tac.png')
