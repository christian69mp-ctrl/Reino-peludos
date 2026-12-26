// Render de un bloque (o de un tramo) a vídeo sin audio: node render.js <v> <bloque> <salida.mp4> [desde] [hasta]
const {chromium}=require('playwright');const {spawn}=require('child_process');
const [V,B,OUT,DESDE,HASTA]=process.argv.slice(2);const FPS=30;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('E',e.message));
await p.goto(process.env.PAGE ? `http://localhost:8765/${process.env.PAGE}` : `http://localhost:8765/escena.html?v=${V}&b=${B}`);await p.waitForFunction(()=>window.renderAt&&window.ready,null,{timeout:120000});
const dur=await p.evaluate(()=>window.duracion);const f0=Math.round((+DESDE||0)*FPS), f1=Math.round((HASTA?+HASTA:dur)*FPS);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p',OUT],{stdio:['pipe','inherit','inherit']});
const t0=Date.now();
for(let i=f0;i<f1;i++){await p.evaluate(t=>renderAt(t),i/FPS);const buf=await p.screenshot({type:'jpeg',quality:93});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if((i-f0)%300==0)console.log(B,i,'/',f1,Math.round((Date.now()-t0)/1000)+'s')}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('hecho',OUT,Math.round((Date.now()-t0)/1000)+'s')})();
