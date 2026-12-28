const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const v of (process.env.VS||'X,A,B').split(',')){
const p=await b.newPage({viewport:{width:1280,height:720}});p.on('pageerror',e=>console.log('E',e.message));p.on('console',m=>{if(m.type()==='error')console.log('C',m.text())});
await p.goto('http://localhost:8765/miniatura_n.html?v='+v+(process.env.EXTRA||''));await p.waitForFunction(()=>window.listo,{timeout:180000});
await p.screenshot({path:(process.env.OUT||'/tmp/mini')+'_'+v+'.png'});console.log('ok',v);await p.close();}
await b.close()})();
