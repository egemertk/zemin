cd /home/claude/zemin; python3 -c "
s=open('l3.js').read().replace('/*GAMES*/[]',open('oyunlar.json').read());open('/tmp/l3t.js','w').write(s)"; npx esbuild /tmp/l3t.js --minify --target=es2021 --outfile=../pwa/site/l3.js --log-level=warning
