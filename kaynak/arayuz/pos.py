exec(open('v1.py').read())
import io,base64
from PIL import Image
P={}
def enc(im,q):
    o=io.BytesIO();im.convert('RGB').save(o,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
for ch in(0,1):
    c=b.new_context(viewport={'width':384,'height':640},device_scale_factor=2,service_workers='block',reduced_motion='reduce')
    c.add_init_script("localStorage.setItem('zemin-1',JSON.stringify({les:4,g:9,spd:1,r:546,ch:%d}))"%ch);c.add_init_script('window.PST=1');g=c.new_page();g.goto('http://localhost:8088/');g.wait_for_function("document.body.classList.contains('z3')&&!document.body.classList.contains('pst')");g.wait_for_timeout(1500)
    d={}
    for a in g.evaluate("[...document.querySelectorAll('#home canvas[data-art]')].filter(e=>e.clientWidth&&!['coin','day'].includes(e.dataset.art)).map(e=>[e.dataset.art,e.toDataURL('image/png')])"):
        im=Image.open(io.BytesIO(base64.b64decode(a[1].split(',')[1])))
        w=min(im.width,360);im=im.resize((w,im.height*w//im.width));o=io.BytesIO();im.save(o,'WEBP',quality=68,method=6);d[a[0]]='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
    for i in range(5):
        x=g.locator('#logo span').nth(i).bounding_box();d[f'l{i+1}']=enc(Image.open(io.BytesIO(g.screenshot(clip=x))),80)
    g.add_style_tag(content='#tb,#ht,#tabs{display:none!important}#hero::after{display:none}')
    g.evaluate("document.querySelector('#logo').replaceChildren()")
    for k,H in(('hero',627),('herot',790)):
        g.set_viewport_size({'width':430,'height':H});g.wait_for_timeout(300);g.evaluate("Z3.start()");g.wait_for_timeout(500);d[k]=enc(Image.open(io.BytesIO(g.locator('#demo3').screenshot())),72)
    P[str(ch)]=d;print(ch,{k:len(v) for k,v in d.items()},er)
json.dump(P,open('poster.json','w'))
