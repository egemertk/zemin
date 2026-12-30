# açılış sırası: önce her şey (3B dahil) duran ekranın arkasında yüklenir, sonra taş zıplar, sonra hazır ana ekran açılır
h=open('page.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:110]);h=h.replace(a,b)
r('body:has(#spl:not(.go))>:not(#spl){visibility:hidden!important}','')
r('let spA=false;function l3go(){if(!WEB||lBad>2||!spA&&$("spl")&&!$("spl").classList.contains("go"))return;','function l3go(){if(!WEB||lBad>2)return;')
r('transition:transform 1.15s linear}','transition:transform .25s ease-out}')
i=h.index('function spl(){');j=h.index('\n',i)
h=h[:i]+'''function spl(){const e=$("spl");if(!e)return;const t0=performance.now();let an=0,rd=0;const bar=v=>e.querySelector("s").style.transform=`scaleX(${v})`,end=()=>{clearInterval(k);window.OLC?.("ana ekran");e.classList.add("go");lMsg({go:1});setTimeout(()=>e.remove(),240)},k=setInterval(()=>{const n=performance.now(),a=im0(),f=document.fonts.status==="loaded",g=document.body.classList.contains("l3");if($("home").hidden||document.querySelector("dialog[open]"))return end();if(an)return n-an>1240?end():0;if(!rd){bar(.2+(a?.2:0)+(f?.2:0)+(g?.4:0));if(a&&f&&g||lBad>2&&a||n-t0>5000)rd=n;return}if(n-rd<160)return;if(calm)return end();an=n;window.OLC?.("animasyon başladı");e.classList.add("an")},30)}'''+h[j:]
r('setTimeout(crowdJoin,2900);setTimeout(accStart,3300)','const sW=(f,d)=>setTimeout(function w(){$("spl")?setTimeout(w,300):f()},d);sW(crowdJoin,900);sW(accStart,1700)')
open('page.html','w').write(h)
