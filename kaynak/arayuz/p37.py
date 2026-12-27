# saat durmasi (lgT=1 baska zamanlayiciyi kapatiyordu), sohbet dugmesi (cift id)
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]);h=h.replace(a,b)
r('lgT=1;return;','return;')
r('<linearGradient id="cb"','<linearGradient id="cbg"')
r('$(i?"cb":"cw")','$(i?"cbg":"cw")')
r('url(#${w?"cw":"cb"})','url(#${w?"cw":"cbg"})')
import re
ids=re.findall(r'\sid="([\w-]+)"',re.sub(r'<script>.*?</script>','',h,flags=re.S));d={x for x in ids if ids.count(x)>1};assert not d,d
open('page.html','w').write(h)
