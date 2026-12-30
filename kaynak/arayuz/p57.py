# az sayıda 7×7 bulmaca: ilk iki ligde yok, sonra lig başına 3-4-5-6; serbest çözde 60. sorudan sonra araya serpilir. Günün sorusu ve dersler 6×6
import json
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:110]);h=h.replace(a,b)
B7=json.load(open('bank7.json'));g=lambda n:[z for z in B7 if z[4]==n]
def sec(L,k):return [L[round(i*(len(L)-1)/(k-1))] for i in range(k)]
m2,m3=g(2),g(3);y=len(m2)//2
L7=sec(m2[:y],3)+sec(m2[y:-6],4)+sec(m2[-6:],5)+sec(m3,6)
kal=[z for z in B7 if z not in L7]
assert len(L7)==len({z[0]+z[1] for z in L7})==18
r('/*BANK*/;','/*BANK*/,B7L=%s,B7F=%s;'%(json.dumps(L7,separators=(',',':')),json.dumps(kal,separators=(',',':'))))
r('const un=z=>({N:6,','const FRE=(()=>{const o=[],q=[1,2,3].map(n=>B7F.filter(z=>z[4]===n)),t=[0,0,0,0],c=[0,0,0,0];for(const z of BANK)t[z[4]]++;q[0]=q[0].filter((_,i)=>i%5===2);BANK.forEach((z,i)=>{const n=z[4],Q=q[n-1];o.push(z);c[n]++;if(n===1){if(i>=20&&i%6===2&&Q.length)o.push(Q.shift());return}const v=Math.floor(c[n]*Q.length/t[n]);if(v>Math.floor((c[n]-1)*Q.length/t[n]))o.push(Q[v-1])});return o})();\nconst un=z=>({N:z[0].length===49?7:6,')
r('const z=BANK[(k%BANK.length+BANK.length)%BANK.length];puz0(','const Q=isDay?BANK:FRE,z=Q[(k%Q.length+Q.length)%Q.length];puz0(')
r('const l=i/LN|0,j=i%LN;return BANK[','const l=i/LN|0,j=i%LN,s7=[[],[],[5,9,13],[3,7,10,13],[2,5,8,11,13],[2,4,7,9,11,13]],q=s7[l].indexOf(j);if(q>=0)return B7L[s7.slice(0,l).flat().length+q];return BANK[')
r('${BANK.length} soru var','${FRE.length} soru var')
r('Şah her karede yalnızca bir adım gider."}]','Şah her karede yalnızca bir adım gider. Dersler küçük tahtada; normal maç 7×7 oynanır, kurallar aynı."}]')
open('page.html','w').write(h)
