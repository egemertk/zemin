exec(open('v1.py').read())
import os
import base64,io,struct,gzip,numpy as np
from PIL import Image
F='/tmp/fnt/package/files/archivo-latin%s-wdth-normal.woff2';S='/home/claude/pwa/site/'
c=b.new_context(viewport={'width':900,'height':800},service_workers='block');g=c.new_page();g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
g.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(content_type='text/css',headers={'access-control-allow-origin':'*'},body=''.join("@font-face{font-family:Archivo;font-weight:100 900;font-stretch:62%% 125%%;src:url(https://fonts.gstatic.com/x%s.woff2) format('woff2');unicode-range:%s}"%(x,u) for x,u in(('-ext','U+0100-02FF,U+1E00-1EFF'),('','U+0000-00FF')))))
g.route('**/fonts.gstatic.com/**',lambda r:r.fulfill(content_type='font/woff2',headers={'access-control-allow-origin':'*'},body=open(F%('-ext' if '-ext' in r.request.url else ''),'rb').read()))
g.goto('http://localhost:8075/');g.wait_for_function("window.BAKE",timeout=60000);g.wait_for_timeout(1500);g.evaluate("document.fonts.load('800 40px Archivo','ZEMİN')")
d=g.evaluate("BAKE()");V=np.array(d['V'],dtype=np.int64).reshape(-1,10);print('kose',len(V),'ucgen',len(d['I'])//3,d['parts'],V.min(0),V.max(0))
vb=np.zeros(len(V),dtype=[('p','<i2',3),('m','<i2'),('n','i1',4),('u','<i2',2)]);vb['p']=V[:,:3];vb['m']=V[:,3];vb['n']=V[:,4:8];vb['u']=V[:,8:10]
assert len(V)<65536;ib=np.array(d['I'],dtype='<u2')
C=np.array(d['cap'],dtype=np.float32).reshape(-1,64,64,4)[...,:3];print('isik',C.shape,C.max((1,2,3)).round(2),C.min((1,2,3)).round(3))
C=np.clip(C,0,60000)
def e5(a):
    m=np.maximum(a.max(-1),1e-9);e=np.maximum(-16,np.floor(np.log2(m)))+1+15;d=2.0**(e-15-9);q=np.floor(m/d+.5);e=np.where(q==512,e+1,e);d=2.0**(e-15-9);r=np.floor(a/d[...,None]+.5).astype(np.uint32);return (r[...,0]|(r[...,1]<<9)|(r[...,2]<<18)|(e.astype(np.uint32)<<27)).astype('<u4').tobytes()
cap=b''.join(e5(a.reshape(16,4,16,4,3).mean((1,3)) if i%4<2 else a) for i,a in enumerate(C))
def pack(names,name,tail=b''):
    used=[];P={};I=[]
    for k in names:
        o,n=d['parts'][k];P[k]=[len(I),n];I+=list(ib[o:o+n])
    I=np.array(I);u,inv=np.unique(I,return_inverse=True)
    # koseleri kullanim sirasina diz
    _,fi=np.unique(inv,return_index=True);order=np.argsort(fi);rank=np.empty_like(order);rank[order]=np.arange(len(order));vv=vb[u][order];ii=rank[inv].astype('<u2')
    head=json.dumps({'nv':len(vv),'ni':len(ii),'parts':P,'caps':len(C) if tail else 0}).encode();head+=b' '*((4-(len(head)+4)%4)%4)
    raw=struct.pack('<I',len(head))+head+vv.tobytes()+ii.tobytes()+(b'\0\0' if len(ii)%2 else b'')+tail;z=gzip.compress(raw,9);open(S+name,'wb').write(z);print(name,len(vv),len(raw),len(z))
for f in('l3.bin',):
    if os.path.exists(S+f):os.remove(S+f)
pack(['tile','frame'],'l3a.bin',cap);pack(['man','king'],'l3b0.bin');pack(['c0','c1','c2','c3','c4'],'l3b1.bin')
im=lambda u:Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
s=im(d['sym']);n=s.height//256;s.save(S+'l3s.webp','WEBP',lossless=True,method=6);im(d['wood']).save(S+'l3w.webp','WEBP',quality=88,method=6);s.save('L3S.png');print(n,[os.path.getsize(S+f) for f in('l3s.webp','l3w.webp')])
