exec(open('v1.py').read())
import io,base64,os,glob
from PIL import Image
S='/home/claude/pwa/site/';bank=json.load(open('bank.json'));LC=None
for ch in(0,1):
    c=b.new_context(viewport={'width':384,'height':640},device_scale_factor=3,service_workers='block',reduced_motion='reduce')
    c.add_init_script("localStorage.setItem('zemin-1',JSON.stringify({les:4,g:9,spd:1,r:546,ch:%d}))"%ch);c.add_init_script('window.PST=1');g=c.new_page();g.on('pageerror',lambda e:print(str(e)[:200]));g.goto('http://localhost:8076/');
    for _ in range(80):
        g.wait_for_timeout(500)
        if g.evaluate("document.body.classList.contains('z3')"):break
    g.wait_for_timeout(1500)
    if ch==0:
        T=[]
        g.set_viewport_size({'width':384,'height':800});g.wait_for_timeout(500);st=g.add_style_tag(content='#tb,#tabs,#ht p{visibility:hidden}')
        for sg in(0,1):
            for k in range(3):
                g.evaluate("([k,s])=>Z3.logo(k,!!s)",[k,sg]);g.wait_for_timeout(250)
                for i in range(1 if sg else 5):
                    x=g.locator('#logo span').nth(i).bounding_box();T.append(Image.open(io.BytesIO(g.screenshot(clip=x))).convert('RGB').resize((156,156),Image.LANCZOS))
        W=Image.new('RGB',(156*len(T),156));[W.paste(t,(i*156,0)) for i,t in enumerate(T)];W.save(S+'lg.webp','WEBP',quality=86,method=6);W.save('LG.png');print(len(T))
    def cap(call,w,h,name,q=84,size=None):
        if os.path.exists(S+name):return
        u=g.evaluate("([w,h])=>{const e=document.createElement('canvas');e.style.cssText=`position:fixed;left:0;top:0;width:${w}px;height:${h}px`;document.body.append(e);%s;const u=e.toDataURL();e.remove();return u}"%call,[w,h])
        im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1])))
        if size:im=im.resize((size,round(im.height*size/im.width)),Image.LANCZOS)
        im.save(S+name,'WEBP',quality=q,method=6)
    for k in range(3):
        for now in(0,1):cap("Z3.node(e,%d,{now:%s})"%(k,'true' if now else 'false'),110,110,f'n{ch}-{k}{now}.webp')
    for l in range(6):cap("Z3.node(e,0,{gate:true,c:shade2(ZG.LIG[%d][1],1.25)})"%l,130,130,f'n{ch}-g{l}.webp')
    for k in('b0','b1','b2','b3','b4','p0','p1','p2'):cap("Z3.set(e,'%s')"%k,130,130,f's{ch}-{k}.webp')
    for i in range(55,len(bank)):cap("Z3.dayi(e,%s)"%json.dumps(bank[i][:4]),158,150,f'd{ch}-{i}.webp',80,430)
    print(ch,er)
print(sum(os.path.getsize(f) for f in glob.glob(S+'d*.webp'))/1e6,'MB gun')
