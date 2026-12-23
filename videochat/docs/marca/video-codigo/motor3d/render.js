const {chromium}=require('playwright');const {spawn}=require('child_process');
const FPS=+process.env.FPS||60, DUR=+process.env.DUR||16, OUT=process.argv[2];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('E',e.message));
await p.goto('http://localhost:8765/scene.html?hook='+(process.env.HOOK||'A'));await p.waitForFunction(()=>window.renderAt);await p.evaluate(()=>window.ready);await p.evaluate(()=>document.fonts.ready);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',OUT],{stdio:['pipe','inherit','inherit']});
const n=Math.round(FPS*DUR);const t0=Date.now();
for(let i=0;i<n;i++){await p.evaluate(t=>renderAt(t),i/FPS);const buf=await p.screenshot({type:'jpeg',quality:95});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%120==0)console.log(i,'/',n,Math.round((Date.now()-t0)/1000)+'s')}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',OUT)})();
