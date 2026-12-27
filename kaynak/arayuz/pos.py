exec(open('v1.py').read())
import io,base64,hashlib,glob,os
from PIL import Image
S='/home/claude/pwa/site/';P={'0':{},'1':{}};AR={};F=[]
for f in glob.glob(S+'a[01]-*.webp'):os.remove(f)
def sv(im,name,q,alpha=False):
    im.convert('RGBA' if alpha else 'RGB').save(S+name,'WEBP',quality=q,method=6);F.append(name)
def uri(im,q):
    o=io.BytesIO();im.convert('RGB').save(o,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
for ch in(0,1):
    c=b.new_context(viewport={'width':384,'height':640},device_scale_factor=3,service_workers='block',reduced_motion='reduce')
    c.add_init_script("localStorage.setItem('zemin-1',JSON.stringify({les:4,g:9,spd:1,r:546,ch:%d}))"%ch);c.add_init_script('window.PST=1');g=c.new_page();g.goto('http://localhost:8088/');g.wait_for_function("document.body.classList.contains('z3')&&!document.body.classList.contains('pst')",timeout=60000);g.wait_for_timeout(1500)
    for n,w,h,full in[(x,163,196,1) for x in('net','ai')]+[(x,163,131,1) for x in('two','ed')]+[(x,120,120,0) for x in('chest','pz','sw','sb','bot','lig0','lig1','lig2','lig3','lig4','lig5')]:
        u=g.evaluate("([n,w,h,f])=>{const e=document.createElement('canvas');e.dataset.art=n;if(f)e.className='full';e.style.cssText=`position:fixed;left:0;top:0;width:${w}px!important;height:${h}px!important`;document.body.append(e);e.style.setProperty('width',w+'px','important');e.style.setProperty('height',h+'px','important');Z3.art(e);const u=e.toDataURL();e.remove();return u}",[n,w,h,full])
        im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1])));sv(im,f'a{ch}-{n}.webp',86,not full)
        if full:AR[n]=w/h
    for i in range(5):
        x=g.locator('#logo span').nth(i).bounding_box();P[str(ch)][f'l{i+1}']=uri(Image.open(io.BytesIO(g.screenshot(clip=x))),86)
    g.add_style_tag(content='#tb,#ht,#tabs{display:none!important}#hero::after{display:none}')
    g.evaluate("document.querySelector('#logo').replaceChildren()")
    for k,H in(('hero',627),('herot',790)):
        g.set_viewport_size({'width':430,'height':H});g.wait_for_timeout(300);g.evaluate("Z3.start()");g.wait_for_timeout(900);sv(Image.open(io.BytesIO(g.locator('#demo3').screenshot())),f'a{ch}-{k}.webp',84)
    print(ch,er)
h=hashlib.sha1(b''.join(open(S+f,'rb').read() for f in F)).hexdigest()[:8]
print(sum(os.path.getsize(S+f) for f in F),h)
json.dump({'v':h,'ar':AR,'l':P},open('poster2.json','w'))
