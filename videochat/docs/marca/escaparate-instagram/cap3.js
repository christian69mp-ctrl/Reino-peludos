const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2.77,locale:'es-ES',timezoneId:'Europe/Madrid',isMobile:true,hasTouch:true});
const p=await c.newPage();
await p.goto('http://localhost:3999/es/',{waitUntil:'networkidle'});await p.getByText('Soy mayor de 18 años').click();await p.waitForTimeout(1500);
await p.screenshot({path:'cap/H.png',fullPage:true});
const box=async(sel)=>p.evaluate(s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return [r.top+scrollY,r.bottom+scrollY]},sel);
for(const u of ['juegos','como-funciona','seguridad']){await p.goto('http://localhost:3999/es/'+u,{waitUntil:'networkidle'});await p.waitForTimeout(400);
 const hs=await p.$$eval('h2',a=>a.filter(h=>h.offsetParent).map(h=>h.textContent.trim()+' @'+Math.round(h.getBoundingClientRect().top+scrollY)));console.log(u,hs.join(' | '));
 await p.screenshot({path:`cap/${u}.png`,fullPage:true});}
await b.close();})();
