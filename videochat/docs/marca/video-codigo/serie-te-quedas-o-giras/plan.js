global.window={};require('./spec.js');require('./spec2.js');require('./spec3.js');require('./spec4.js');const fs=require('fs');const out={};
for(const [v,s] of Object.entries(window.SPECS)){let t=0;const ev=[];
  s.beats.forEach((b,k)=>{const t0=t;t+=b.d;
    if(k===0){ev.push([0,'boom',1],[0,'stamp',.7],[.6,'pop',.4]);return}
    ev.push([t0-.05,'whoosh',.5]);
    if(b.type==='text')ev.push([t0,'stamp',.6]);
    if(b.type==='list'||b.type==='shield'){(b.items||[]).forEach((x,j)=>ev.push([t0+(b.type==='shield'?1:.5)+j*(b.gap||(b.type==='shield'?.7:.6)),'pop',.5]))}
    if(b.type==='count'){const n=b.from;for(let j=0;j<n;j++)ev.push([t0+.3+j*(b.d-.4)/n,'tick',.7])}
    if(b.type==='connect')ev.push([t0+.6,'pop',.6],[t0+1.8,'ding',.7]);
    if(b.type==='chat')b.msgs.forEach((m,j)=>{const t1=t0+.5+j*(b.gap||1.1);ev.push([t1,'pop',.5]);if(m.tr)ev.push([t1+.6,'ting',.3])});
    if(b.type==='card')ev.push([t0+.2,'whoosh',.4],[t0+.7,'ding2',.5]);
    if(b.type==='end')ev.push([t0,'boing',.6],[t0+.3,'sparkle',1],[t0+.7,'ting',.4]);
    if(b.burst&&b.type!=='end')ev.push([t0+.1,'sparkle',1]);
  });
  out[v]=Math.round(t*100)/100;fs.writeFileSync(`evr${v}.json`,JSON.stringify(ev));}
console.log(JSON.stringify(out));
