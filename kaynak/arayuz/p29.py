import re
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]); h=h.replace(a,b)
r('''<button data-e="watch">Baştan izle</button><button data-e="share">Paylaş</button>'+''','''<button data-e="watch">Baştan izle</button><button data-e="last">Sona git</button><button data-e="share">Paylaş</button>'+''')
r('look(0);if(sh){if(G.hist.length)watch()}else if(rOpen(m.rv,G.hist)){rFin();openRev()}}','if(m.win>=0)G.fell=1-m.win;look(sh?0:G.hist.length);if(sh){if(G.hist.length)watch()}else if(rOpen(m.rv,G.hist))rFin()}')
m=re.search(r'if\((\w+)==="watch"\)',h);assert m
h=h.replace(m[0],f'if({m[1]}==="last"){{auw++;look(G.hist.length)}}'+m[0],1)
open('page.html','w').write(h)
