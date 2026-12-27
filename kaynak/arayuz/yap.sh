set -e; cd /home/claude/zemin; npx esbuild z3.js --bundle --minify --format=iife --target=es2021 --outfile=dist/zemin3d.js --log-level=warning '--define:COL=ZG.COL' '--define:SETS=ZG.SETS' '--define:hsl=ZG.hsl' '--define:PCS=ZG.PCS' '--define:LIG=ZG.LIG' '--define:P2=ZG.P2' '--define:setup=ZG.setup' '--define:mk=ZG.mk' '--define:pickMove=ZG.pickMove' '--define:make=ZG.make' '--define:DROP=ZG.DROP' '--define:Brain=ZG.Brain' '--define:calm=ZG.calm' '--define:un=ZG.un' '--define:dZ=ZG.dZ' '--define:day=ZG.day' '--define:$=ZG.el'
cp page15.html page.html; python3 p18.py; python3 p19.py; python3 p20.py; python3 p21.py; python3 p22.py; python3 p23.py; python3 p24.py; python3 p25.py; python3 p26.py; python3 p27.py; python3 p28.py; python3 p29.py; python3 p30.py; python3 p31.py; python3 p32.py; python3 b2.py; python3 web.py; python3 - <<'P'
import re;h=open('dist/index.html').read();s=h[h.rindex('<script>')+8:];open('/tmp/a.js','w').write(s.split('</script>')[0])
P
node --check /tmp/a.js
