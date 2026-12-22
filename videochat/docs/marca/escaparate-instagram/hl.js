const {chromium}=require('playwright');
const L=[['1_como-va','🎲','CÓMO VA'],['2_seguridad','🔒','SEGURIDAD'],['3_juegos','🎮','JUEGOS'],['4_hora-caliente','🔥','22–23 H'],['5_guindillas','🌶️','GUINDILLAS']];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
for(const [f,i,t] of L){await pg.goto('file://'+__dirname+'/hl.html?i='+encodeURIComponent(i)+'&t='+encodeURIComponent(t));await pg.waitForTimeout(300);
await pg.screenshot({path:__dirname+'/destacada_'+f+'.jpg',type:'jpeg',quality:92});}
await b.close();})();
