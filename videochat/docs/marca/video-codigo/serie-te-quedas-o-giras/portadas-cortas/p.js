const { chromium } = require('playwright');
const P=[['10','proposito','🏋️❌','¿Gimnasio?<br><span class="no">NO</span>'],['11','sin-descargar','📥❌','Cero<br>descargas'],['12','guindillas','🌶️💸','<span class="no">NO</span> se<br>compran'],
['13','hora-caliente','🔥🕙','Hora<br>caliente'],['14','grabar','📹❌','Grabar:<br><span class="no">NO</span>'],['15','reyes','👑🎁','Mejor que<br>Reyes'],
['16','que-prefieres','🅰️🆚🅱️','Elige<br>solo una'],['17','piedra-papel','✊✋✌️','<span class="no">NO</span> es<br>infantil'],['18','sabado','🛋️😴','Sábado<br>sin bostezos']];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/p.html');await p.evaluate(()=>document.fonts.ready);
for(const [n,s,i,t] of P){await p.evaluate(([n,i,t])=>{document.getElementById('n').textContent=n;document.getElementById('i').textContent=i;document.getElementById('t').innerHTML=t},[n,i,t]);
await p.screenshot({path:`ruleta_r${n}_${s}_portada_corta.jpg`,type:'jpeg',quality:92});}
await b.close();})();
