const { chromium } = require('playwright');
const { spawn } = require('child_process');
(async () => {
  const [,, out, fps='30', dur='12', only] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + __dirname + '/' + (process.env.PAGE || 'anim.html'));
  await p.waitForFunction(() => window.ready);
  await p.evaluate(() => document.fonts.ready);
  if (only) { for (const t of only.split(',')) { await p.evaluate(t => render(+t), t); await p.screenshot({ path: `${out}-${t}.jpg`, type: 'jpeg', quality: 80 }); } await b.close(); return; }
  const n = Math.round(+fps * +dur);
  const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-framerate',fps,'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf',process.env.CRF||'18','-maxrate','2600k','-bufsize','5200k','-preset','medium','-movflags','+faststart',out]);
  for (let i = 0; i < n; i++) {
    await p.evaluate(t => render(t), i / +fps);
    const buf = await p.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
})();
