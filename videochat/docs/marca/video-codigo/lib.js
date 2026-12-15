
const $=id=>document.getElementById(id);
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const prog=(t,a,b)=>clamp((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3);
const back=x=>{const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
function rnd(seed){let s=seed;return()=>{s=(s*16807)%2147483647;return(s-1)/2147483646}}
const MASCOT=`
  <svg class="gl-mascot" viewBox="0 0 120 140" aria-hidden="true" focusable="false">
  <defs>
    <linearGradient id="glBody" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff5a5f"/><stop offset=".55" stop-color="#e8283f"/><stop offset="1" stop-color="#b3122f"/></linearGradient>
    <linearGradient id="glLeaf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7be06a"/><stop offset="1" stop-color="#2f9e44"/></linearGradient>
  </defs>
  <g class="gl-all">
    <path d="M33 66 Q20 72 24 84" fill="none" stroke="#b3122f" stroke-width="6" stroke-linecap="round"/>
    <circle cx="24" cy="85" r="5" fill="#e8283f"/>
    <path d="M34 36 C44 26 76 26 86 38 C96 54 92 84 80 104 C70 122 54 132 40 130 C34 129 34 123 40 121 C56 116 60 100 56 88 C40 80 26 56 34 36 Z" fill="url(#glBody)"/>
    <path d="M44 40 C50 36 58 35 64 37" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="4" stroke-linecap="round"/>
    <path d="M40 34 C46 24 74 24 80 34 C72 38 66 34 60 36 C54 34 48 38 40 34 Z" fill="url(#glLeaf)"/>
    <path d="M60 30 C60 20 64 12 74 8" fill="none" stroke="#2f9e44" stroke-width="5" stroke-linecap="round"/>
    <g class="gl-eyes">
      <ellipse cx="50" cy="56" rx="7" ry="8" fill="#fff"/><ellipse cx="72" cy="56" rx="7" ry="8" fill="#fff"/>
      <g class="gl-pupils"><circle cx="52" cy="57" r="3.6" fill="#2a1420"/><circle cx="74" cy="57" r="3.6" fill="#2a1420"/>
      <circle cx="53.4" cy="55.4" r="1.2" fill="#fff"/><circle cx="75.4" cy="55.4" r="1.2" fill="#fff"/></g>
    </g>
    <path class="gl-brows" d="M44 45 Q50 42 55 45 M67 45 Q72 42 78 45" fill="none" stroke="#7a0f22" stroke-width="2.2" stroke-linecap="round"/>
    <ellipse cx="44" cy="68" rx="5" ry="3" fill="#ff9aa8" opacity=".7"/><ellipse cx="80" cy="68" rx="5" ry="3" fill="#ff9aa8" opacity=".7"/>
    <path class="gl-smile" d="M53 68 Q61 77 70 68" fill="none" stroke="#5a0b1b" stroke-width="3" stroke-linecap="round"/>
    <path class="gl-talk" d="M54 68 Q61 81 69 68 Z" fill="#5a0b1b"/>
    <g class="gl-arm-r">
      <path d="M86 58 Q98 50 100 38" fill="none" stroke="#b3122f" stroke-width="6" stroke-linecap="round"/>
      <circle cx="100" cy="36" r="5.5" fill="#e8283f"/>
    </g>
  </g>
  </svg>`;
const ctx=$('bg').getContext('2d');
const R0=rnd(7);const BOK=[...Array(26)].map(()=>({x:R0()*1080,y:R0()*1920,r:40+R0()*140,s:.3+R0()*1,p:R0()*6,c:R0()<.5?'255,61,110':'255,138,61'}));
const R1=rnd(42);const CONF=[...Array(170)].map(()=>({a:R1()*Math.PI*2,v:500+R1()*1300,r:R1()*Math.PI,vr:(R1()-.5)*14,w:14+R1()*18,h:8+R1()*12,c:['#FF3D6E','#FF8A3D','#FFC53D','#F5F2F8','#7be06a'][Math.floor(R1()*5)],e:R1()<.18}));
function drawBg(t,cuts,bursts){
  ctx.fillStyle='#0C0A0F';ctx.fillRect(0,0,1080,1920);
  const g=ctx.createRadialGradient(540+Math.sin(t*.7)*200,700+Math.cos(t*.5)*200,0,540,900,1200);
  g.addColorStop(0,'rgba(255,61,110,.22)');g.addColorStop(.5,'rgba(255,138,61,.07)');g.addColorStop(1,'rgba(12,10,15,0)');
  ctx.fillStyle=g;ctx.fillRect(0,0,1080,1920);
  for(const b of BOK){const y=(b.y-t*60*b.s+1920*3)%2120-100;const a=.06+.05*Math.sin(t*1.5+b.p);
    const gg=ctx.createRadialGradient(b.x,y,0,b.x,y,b.r);gg.addColorStop(0,`rgba(${b.c},${a*2})`);gg.addColorStop(1,`rgba(${b.c},0)`);
    ctx.fillStyle=gg;ctx.beginPath();ctx.arc(b.x,y,b.r,0,7);ctx.fill();}
  for(const ct of cuts){const k=1-prog(t,ct,ct+.35);if(t>=ct&&k>0){ctx.fillStyle=`rgba(255,180,150,${.35*k*k})`;ctx.fillRect(0,0,1080,1920)}}
  for(const [t0,cx,cy] of bursts){const dt=t-t0;if(dt>0&&dt<2.6){
    for(const p of CONF){const x=cx+Math.cos(p.a)*p.v*dt*.9;const y=cy+Math.sin(p.a)*p.v*dt*.9+900*dt*dt;
      ctx.save();ctx.translate(x,y);ctx.rotate(p.r+p.vr*dt);ctx.globalAlpha=clamp(1.6-dt*.7);ctx.fillStyle=p.c;
      if(p.e){ctx.font='54px "Noto Color Emoji"';ctx.fillText('🌶️',-27,20)}else ctx.fillRect(-p.w/2,-p.h/2,p.w,p.h*Math.abs(Math.cos(dt*8+p.r)));ctx.restore();}}}
}
function scene(id,t,a,b){const inP=eo(prog(t,a,a+.28)),outP=prog(t,b-.25,b);const el=$(id);
  el.style.opacity=t<a||t>b?0:inP*(1-outP);el.style.transform=`scale(${(0.9+.1*inP)*(1+.12*outP)})`;}
function pop(id,t,t0,d=.45,from=0,extra=''){const p=prog(t,t0,t0+d);const s=from+(1-from)*back(p);const el=$(id);
  el.style.transform=`scale(${p<=0?from:s}) ${extra}`;el.style.opacity=p<=0?0:clamp(p*3);}
function fadeUp(id,t,t0,d=.35){const p=eo(prog(t,t0,t0+d));const el=$(id);el.style.opacity=p;el.style.transform=`translateY(${(1-p)*50}px)`;}
function shake(t,t0,amp=14,d=.4){const k=t>=t0&&t<t0+d?(1-(t-t0)/d)*amp:0;return `translate(${Math.sin(t*90)*k}px,${Math.cos(t*77)*k}px)`}
function mascot(t,t0){const m=$('masc');const mp=prog(t,t0,t0+.5);
  m.style.transform=`translateY(${Math.abs(Math.sin((t-t0)*7))*-50*Math.exp(-(t-t0)*1.5)}px) scale(${back(mp)}) rotate(${Math.sin(t*5)*5}deg)`;
  m.style.opacity=mp>0?1:0;const eyes=m.querySelectorAll('.gl-eyes ellipse');
  if(eyes[1]){const wink=t>t0+.75&&t<t0+1.1;eyes[1].setAttribute('ry',wink?1.2:8);m.querySelectorAll('.gl-pupils circle').forEach((c,i)=>{if(i%2==1)c.style.opacity=wink?0:1});}
  const arm=m.querySelector('.gl-arm-r');if(arm){arm.style.transformOrigin='86px 58px';arm.style.transform=`rotate(${Math.sin(t*12)*18}deg)`}}
document.addEventListener('DOMContentLoaded',()=>{const m=$('masc');if(m)m.innerHTML=MASCOT;window.ready=true});
