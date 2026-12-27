import sys,base64,time,os,subprocess,threading
from playwright.sync_api import sync_playwright
ch,H,name=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];LIM=int(sys.argv[4]) if len(sys.argv)>4 else 0
FPS=30;T=9.0;X=.6;N=int((T+X)*FPS);W=500
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
    c=b.new_context(viewport={'width':W,'height':900},device_scale_factor=2.75,service_workers='block')
    c.add_init_script("localStorage.setItem('zemin-1',JSON.stringify({les:4,g:9,spd:1,r:546,ch:%d}));window.VT=1000;window.FILM=1;{const R=requestAnimationFrame.bind(window);window.RAF=null;window.requestAnimationFrame=f=>{const s=f.toString();if(/shadowMap|clientWidth!==/.test(s)){window.RAF=f;return 1}return R(f)}}"%ch)
    g=c.new_page();g.on("pageerror",lambda e:print("ERR",str(e)[:300]));g.on("console",lambda m:print(m.text[:160]) if m.type=="error" else 0);g.goto('http://localhost:8077/');g.add_style_tag(content=f'#hero{{height:{H}px!important;min-height:0!important;max-height:none!important;margin:0!important}}#tb,#ht,#tabs{{display:none!important}}')
    [g.wait_for_timeout(500) for _ in range(60) if not g.evaluate("!!window.RAF")];g.wait_for_timeout(1500)
    # sanal saat
    print(g.evaluate("[document.querySelector('#demo3').width,document.querySelector('#demo3').height,Math.round(performance.now())]"))
    t0=g.evaluate("performance.now()+50");out=f'/tmp/film/{name}';os.makedirs(out,exist_ok=True);a=time.time()
    for i in range(LIM or N):
        u=g.evaluate("t=>{const f=window.RAF;f(t);const d=document.querySelector('#demo3'),e=window.KC||=document.createElement('canvas');if(e.width!==d.width){e.width=d.width;e.height=d.height}const c=e.getContext('2d');c.fillStyle='#14171d';c.fillRect(0,0,e.width,e.height);c.drawImage(d,0,0);return e.toDataURL('image/jpeg',.96)}",t0+i*1000/FPS)
        open(f'{out}/{i:04d}.jpg','wb').write(base64.b64decode(u.split(',')[1]))
    print(name,'kare basi',(time.time()-a)/(LIM or N))
