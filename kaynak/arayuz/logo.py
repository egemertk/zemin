exec(open('v1.py').read())
import io
from PIL import Image
F='/tmp/fnt/package/files/archivo-latin%s-wdth-normal.woff2'
c=b.new_context(viewport={'width':384,'height':800},device_scale_factor=3,service_workers='block',reduced_motion='reduce')
c.add_init_script("localStorage.setItem('zemin-1',JSON.stringify({les:4,g:9,spd:1,r:546}))");g=c.new_page()
g.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(content_type='text/css',headers={'access-control-allow-origin':'*'},body=''.join("@font-face{font-family:Archivo;font-weight:100 900;font-stretch:62%% 125%%;src:url(https://fonts.gstatic.com/x%s.woff2) format('woff2');unicode-range:%s}"%(x,u) for x,u in(('-ext','U+0100-02FF,U+1E00-1EFF'),('','U+0000-00FF')))))
g.route('**/fonts.gstatic.com/**',lambda r:r.fulfill(content_type='font/woff2',headers={'access-control-allow-origin':'*'},body=open(F%('-ext' if '-ext' in r.request.url else ''),'rb').read()))
g.goto('http://localhost:8076/')
for _ in range(120):
    g.wait_for_timeout(500)
    if g.evaluate("document.body.classList.contains('z3')&&!document.body.classList.contains('pst')"):break
g.wait_for_timeout(1500);print(g.evaluate("document.fonts.check('800 40px Archivo')"));g.add_style_tag(content='#tb,#tabs,#ht p{visibility:hidden}')
T=[]
for sg in(0,1):
    for k in range(3):
        g.evaluate("([k,s])=>Z3.logo(k,!!s)",[k,sg]);g.wait_for_timeout(1500)
        for i in range(1 if sg else 5):
            x=g.locator('#logo span').nth(i).bounding_box();T.append(Image.open(io.BytesIO(g.screenshot(clip=x))).convert('RGB').resize((156,156),Image.LANCZOS))
W=Image.new('RGB',(156*len(T),156));[W.paste(t,(i*156,0)) for i,t in enumerate(T)];W.save('/home/claude/pwa/site/lg.webp','WEBP',quality=88,method=6);W.resize((1404,78)).save('LG.png')
