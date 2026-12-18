global.window={};require('./spec.js');require('./spec2.js');
const strip=s=>(s||'').replace(/<br>/g,' ').replace(/<[^>]+>/g,'').replace(/\s+/g,' ').trim();
const out={};
for(const v of ['10','11','12','13','14','15','16','17','18']){const s=window.SPECS[v];let t=0;const bs=[];
 for(const b of s.beats){bs.push({t0:t,t1:t+b.d,type:b.type,txt:strip(b.text||b.title||b.q),sub:strip(b.sub||b.title2||b.kind||''),q:strip(b.q||''),icon:b.icon||'',items:(b.items||[]).map(strip),next:b.next||''});t+=b.d}
 out[v]={dur:Math.round(t*10)/10,beats:bs};}
console.log(JSON.stringify(out));
