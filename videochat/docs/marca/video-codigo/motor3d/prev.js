const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('console',m=>console.log('C',m.text()));p.on('pageerror',e=>console.log('E',e.message));
await p.goto('http://localhost:8765/scene.html?hook='+(process.env.HOOK||'A'));await p.waitForFunction(()=>window.renderAt);await p.evaluate(()=>window.ready);await p.evaluate(()=>document.fonts.ready);
const ts=(process.env.TS||'0,1.5,3.2,4.6,6.6,9,10.8,12.2,14.8').split(',').map(Number);
for(const t of ts){const s=Date.now();await p.evaluate(t=>renderAt(t),t);await p.screenshot({path:`pv_${t}.jpg`,type:'jpeg',quality:80});console.log(t,Date.now()-s,'ms')}
await b.close()})();
