const {chromium}=require('playwright');
const N={1:'como-va',2:'seguridad',3:'juegos',4:'hora-caliente',5:'guindillas'};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const n in N){await p.goto('file://'+__dirname+'/st.html?n='+n);await p.waitForTimeout(400);
await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())));const w=await p.evaluate(()=>fit());console.log('w',w);const ov=await p.evaluate(()=>{const r=c.getBoundingClientRect();return r.bottom});console.log(n,'card bottom',ov);
await p.screenshot({path:__dirname+`/historia_${n}_${N[n]}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
