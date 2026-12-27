exec(open('v1.py').read())
import io,base64
from PIL import Image
S='/home/claude/pwa/site/'
for ch in(0,1):
    c=b.new_context(viewport={'width':600,'height':700},device_scale_factor=2,service_workers='block',reduced_motion='reduce');c.add_init_script("localStorage.setItem('zemin-1',JSON.stringify({les:4,g:9,ch:%d}))"%ch)
    g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)[:200]));g.goto('http://localhost:8088/');g.wait_for_timeout(1500)
    if not g.evaluate("!!window.Z3"):g.add_script_tag(url='/zemin3d.js')
    g.wait_for_function("window.Z3",timeout=60000);g.wait_for_timeout(500)
    def cap(call,w,h,name,cls='',q=86):
        u=g.evaluate("([w,h,cl])=>{const e=document.createElement('canvas');e.className=cl;e.style.cssText=`position:fixed;left:0;top:0;width:${w}px;height:${h}px;max-width:none;margin:0`;document.body.append(e);%s;const u=e.toDataURL();e.remove();return u}"%call,[w,h,cls]);Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).save(S+name,'WEBP',quality=q,method=6)
    g.evaluate("window.TALL=1.32")
    for k in('b0','b1','b2','b3','b4','p0','p1','p2'):cap("Z3.set(e,'%s')"%k,130,104,f's{ch}-{k}.webp')
    g.evaluate("window.TALL=%s"%('1.5' if ch else '1.3'))
    for n,h in(('net',230),('ai',230),('two',140),('ed',140)):cap("e.dataset.art='%s';Z3.art(e)"%n,510,h,f'a{ch}-{n}w.webp','art full')
print(er)
