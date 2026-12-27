h=open('page.html').read()
for k,v in (('/*ENGINE*/',open('engine.js').read()),('/*BANK*/',open('bank.json').read()),('/*ELO*/','[500,660,980,1360,1680,2020,2150]')):
    assert h.count(k)==1,k; h=h.replace(k,v)
open('dist/index.html','w').write(h);print(len(h))