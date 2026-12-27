set -e
cd /home/claude/zemin; python3 b2.py; python3 web.py test; mkdir -p ../gh-zemin/docs/test; cp ../pwa/site-test/*.* ../gh-zemin/docs/test/; cp page.html engine.js bank.json b2.py web.py yayinla.sh dene.sh ../gh-zemin/kaynak/
cd ../gh-zemin; git add -A; git -c user.name=egemertk -c user.email=egemertk@users.noreply.github.com commit -qm "$1"; git push -q origin main
git push -qf origin "$(git subtree split --prefix docs 2>/dev/null)":refs/heads/gh-pages; S=$(git ls-remote origin gh-pages | cut -f1)
for i in $(seq 1 20); do sleep 6; [ "$(gh api repos/egemertk/zemin/commits/$S/check-runs -q '[.check_runs[]|select(.name=="deploy")|.conclusion]|first')" = success ] && echo YAYINDA && break; done
