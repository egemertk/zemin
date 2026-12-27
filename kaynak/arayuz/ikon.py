# uygulama ikonlari: k0 varsayilan, k1..k3 jetonla acilir
import io,base64
from PIL import Image
from playwright.sync_api import sync_playwright
Q=[("#3a8db5",0,0),("#e3a636",1,0),("#c9506f",0,1),("#3a8db5",1,1)];CR='M-13.500 10.500V-7.500l7.300 6.300 6.200-11.500 6.200 11.500 7.300-6.300V10.500z'
def quad(gap=4):
    return '<rect width="512" height="512" fill="#15171b"/>'+''.join(f'<rect x="{x*(256+gap)}" y="{y*(256+gap)}" width="{256-gap}" height="{256-gap}" fill="{c}"/><rect x="{x*(256+gap)}" y="{y*(256+gap)}" width="{256-gap}" height="{256-gap}" fill="url(#sh)"/>' for c,x,y in Q)
D='<defs><linearGradient id="sh" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".2"/><stop offset="1" stop-color="#000" stop-opacity=".1"/></linearGradient><radialGradient id="iv" cx=".38" cy=".28"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#e6dabf"/></radialGradient><radialGradient id="bk" cx=".38" cy=".28"><stop offset="0" stop-color="#4b5059"/><stop offset="1" stop-color="#17181b"/></radialGradient><linearGradient id="gd" x2="0" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset="1" stop-color="#dc9a22"/></linearGradient><radialGradient id="k3" cx=".5" cy=".46" r=".72"><stop offset="0" stop-color="#3a9cc4"/><stop offset=".45" stop-color="#1d5f85"/><stop offset="1" stop-color="#0e2440"/></radialGradient><radialGradient id="nt" cx=".5" cy=".4" r=".75"><stop offset="0" stop-color="#2c4a5a"/><stop offset="1" stop-color="#10141a"/></radialGradient></defs>'
def king(r,body,ring,crown,edge):
    k=r/32
    return f'<circle cx="256" cy="{256+r*.1}" r="{r*1.02}" fill="#0009"/><circle cx="256" cy="256" r="{r}" fill="{body}" stroke="{edge}" stroke-width="{r*.045}"/><circle cx="256" cy="256" r="{r*.85}" fill="none" stroke="{ring}" stroke-width="{r*.06}"/><path d="{CR}" transform="translate(256 256) scale({k*1.22})" fill="{crown}" stroke="{crown}" stroke-width="1" stroke-linejoin="round"/>'
def art(i,r):
    if i==0:return quad()+king(r,'url(#iv)','#23252a','#23252a','#a99f8b')
    if i==1:return quad()+king(r,'url(#bk)','url(#gd)','url(#gd)','#0c0d0f')
    if i==2:return '<rect width="512" height="512" fill="url(#nt)"/>'+f'<path d="{CR}" transform="translate(256 262) scale({r/32*1.95})" fill="#0007"/><path d="{CR}" transform="translate(256 252) scale({r/32*1.95})" fill="url(#gd)" stroke="#ffe9ad" stroke-width=".5" stroke-linejoin="round"/>'+''.join(f'<rect x="{256+(j-1)*r*.62-r*.25}" y="{252+r*.92}" width="{r*.5}" height="{r*.2}" rx="{r*.05}" fill="{c}"/>' for j,c in enumerate(("#6e93a6","#d3a04c","#b0647a")))
    w=r*3.02
    return '<rect width="512" height="512" fill="url(#k3)"/>'+f'<ellipse cx="256" cy="{256+r*.93}" rx="{r*1.02}" ry="{r*.2}" fill="#04101f" opacity=".55" filter="blur({r*.09}px)"/><image href="{K3}" x="{256-w/2}" y="{256-w/2+r*.03}" width="{w}" height="{w}"/>'
R='/home/claude/gh-zemin/android/res';S='/home/claude/pwa/site'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    im=Image.open('tac.png').resize((1024,1024),Image.LANCZOS);f=io.BytesIO();im.save(f,'PNG');K3='data:image/png;base64,'+base64.b64encode(f.getvalue()).decode()
    g=b.new_page(viewport={'width':512,'height':512})
    def out(i,r,s,f):
        g.set_content(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="512" height="512">{D}{art(i,r)}</svg>');g.wait_for_timeout(250);Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((s,s),Image.LANCZOS).save(f)
    import os
    for i in range(4):
        n='' if i==0 else str(i)
        os.makedirs(R+'/mipmap-xxhdpi',exist_ok=True)
        out(i,152+(12 if i<2 else 0),192,f'{S}/icon-{"192" if i==0 else "k"+n}.png')
        if i==0:out(i,164,512,f'{S}/icon-512.png');out(i,120,512,f'{S}/icon-mask.png')
        out(i,107+(9 if i<2 else 0),432,f'{R}/drawable-xxhdpi/fg{n}.png');out(i,152+(12 if i<2 else 0),192,f'{R}/mipmap-xxhdpi/ic{n}.png')
        open(f'{R}/mipmap-anydpi-v26/ic{n}.xml','w').write(f'<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@color/bg"/><foreground android:drawable="@drawable/fg{n}"/></adaptive-icon>\n')
