// usage: node render.js specs/x.json outdir   (mode "carousel" -> PNGs, "reel" -> MP4 + cover)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync,spawn}=require('child_process');
(async()=>{const sp=JSON.parse(fs.readFileSync(process.argv[2])),out=process.argv[3]||'out';fs.mkdirSync(out,{recursive:true});
const reel=sp.mode=='reel',H=reel?1920:1350,b=await chromium.launch(),pg=await b.newPage({viewport:{width:1080,height:H}});
const logo='data:image/png;base64,'+fs.readFileSync(path.join(__dirname,'logo_white.png')).toString('base64');
await pg.setContent(fs.readFileSync(path.join(__dirname,'page.html'),'utf8').replace('<script>',`<script>const LOGO="${logo}";`));
const shot=async(i,t,o)=>{await pg.evaluate(([s,i,t,m])=>draw(s,i,t,m),[sp,i,t,sp.mode]);
 const ov=await pg.evaluate(H=>[...document.querySelectorAll('.txt,.sub')].filter(x=>{const r=x.getBoundingClientRect();return r.bottom>H-40||x.scrollWidth>x.clientWidth+1}).length,H);if(ov)console.log('OVERFLOW scene',i+1);return pg.screenshot(o)};
if(!reel){for(let i=0;i<sp.scenes.length;i++)await shot(i,0,{path:`${out}/${sp.id}-${String(i+1).padStart(2,'0')}.jpg`,type:'jpeg',quality:93})}
else{const f=30,mp=`${out}/${sp.id}.mp4`,ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',''+f,'-c:v','mjpeg','-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-c:a','aac','-movflags','+faststart',mp],{stdio:['pipe','inherit','inherit']});
 for(let i=0;i<sp.scenes.length;i++){const n=Math.round((sp.scenes[i].dur||4)*f);for(let k=0;k<n;k++){const buf=await shot(i,k/f,{type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await shot(0,3,{path:`${out}/${sp.id}-cover.jpg`,type:'jpeg',quality:93})}
await b.close()})();
