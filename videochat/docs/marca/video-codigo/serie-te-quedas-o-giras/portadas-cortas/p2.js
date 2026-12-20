const { chromium } = require('playwright');
const P=[['e2','ruleta_e2_loteria','🎟️🍀','Hoy también<br>toca',true],['19','ruleta_r19_cuesta-enero','💸❌','Gratis<br>en enero',false]];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/p.html');await p.evaluate(()=>document.fonts.ready);
for(const [n,f,i,t,hide] of P){await p.evaluate(([n,i,t,hide])=>{document.getElementById('n').textContent=n;document.getElementById('i').textContent=i;document.getElementById('t').innerHTML=t;document.querySelector('.s').style.display=hide?'none':''},[n,i,t,hide]);
await p.screenshot({path:`../v/out/${f}_portada_corta.jpg`,type:'jpeg',quality:92});}
await b.close();})();
