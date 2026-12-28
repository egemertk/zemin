h=open('page.html').read()
for k,v in (('/*ENGINE*/',open('engine.js').read()),('/*BANK*/',open('bank.json').read()),('/*ELO*/','[200,600,1050,1500,1850,2150,2500]')):
    assert h.count(k)==1,k; h=h.replace(k,v)
open('dist/index.html','w').write(h);print(len(h))