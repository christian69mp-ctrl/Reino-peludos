const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('E',e.message));p.on('console',m=>console.log('C',m.text()));
await p.goto('http://localhost:8765/'+(process.env.PAGE||'prueba.html')+(process.env.Q||''));await p.waitForFunction(()=>window.renderAt&&window.ready);
const ts=(process.env.TS||'0,1,2,3').split(',').map(Number);
for(const t of ts){const s=Date.now();await p.evaluate(t=>renderAt(t),t);await p.screenshot({path:(process.env.OUT||'/tmp/pv')+`_${t}.jpg`,type:'jpeg',quality:85});console.log(t,Date.now()-s,'ms')}
await b.close()})();
