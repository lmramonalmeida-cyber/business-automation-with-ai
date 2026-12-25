const {chromium}=require('playwright'),fs=require('fs'),path=require('path');process.chdir(__dirname);const FONT='node_modules/@fontsource-variable/archivo/files',OUT=process.argv[2]||'out';fs.mkdirSync(OUT,{recursive:true});
const b=(f,m)=>`data:${m};base64,`+fs.readFileSync(f).toString('base64');
const ff=fs.readdirSync(FONT).find(x=>/latin-full-normal/.test(x)&&!/ext/.test(x))||fs.readdirSync(FONT).find(x=>/latin-wdth-normal/.test(x)&&!/ext/.test(x));
console.log(ff);
const S=[
['What did they leave<br><m>out of your quote?</m>','4 things to check before you buy new windows','',0],
['Make sure they<br><m>counted every window</m>','And that both quotes have the same sizes and the same glass','1',0],
['Ask who’s fixing<br><m>the stucco after</m>','The paint and the cleanup should be on the quote too','2',0],
['Find out who’s<br><m>pulling the permit</m>','And if the permit fees are already in the price','3',0],
['Look up their license<br><m>before you pay</m>','You can do it at MyFloridaLicense.com, and ask to see their insurance while you’re at it','4',0],
['Get all of it in writing<br><m>before you sign</m>','And save this for when the quotes come in','',0]];
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1350}});
for(let i=0;i<6;i++){const [t,s,n,z]=S[i],end=i==5;
await p.setContent(`<style>@font-face{font-family:A;src:url(${b(FONT+'/'+ff,'font/woff2')});font-weight:100 900;font-stretch:62% 125%}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:A;color:#0D0D0D;position:relative;overflow:hidden;background:url(${b('backgrounds/b'+(i+1)+'.jpg','image/jpeg')})}
.t{position:absolute;left:60px;width:960px;top:52px}h1{white-space:nowrap;font-weight:900;font-stretch:62%;font-size:${z}px;line-height:1;letter-spacing:-.005em;word-spacing:.07em;text-transform:uppercase}
m{display:inline-block;background:#0D0D0D;color:#FFD21F;padding:.04em .1em .07em;line-height:.94;white-space:nowrap}
p{font-weight:650;font-stretch:88%;font-size:43px;line-height:1.22;margin-top:24px;max-width:900px;text-wrap:balance}
.n{position:absolute;right:60px;top:46px;width:88px;height:88px;background:#0D0D0D;color:#FFD21F;border-radius:50%;font-weight:900;font-stretch:75%;font-size:56px;display:flex;align-items:center;justify-content:center}
.b{position:absolute;left:0;right:0;bottom:0;height:112px;background:#0D0D0D;color:#fff;display:flex;justify-content:space-between;align-items:center;padding:0 60px;font-weight:700;font-size:32px}</style>
${n?`<div class=n>${n}</div>`:''}<div class=t><h1>${t}</h1><p>${s}</p></div>${end?`<div class=b><img src="${b('../kit/logo_white.png','image/png')}" style="height:70px"><span>License CGC1538045</span></div>`:''}`);
await p.evaluate(()=>document.fonts.ready);
await p.evaluate(n=>{const h=document.querySelector('h1');h.style.display='inline-block';let z=146;const f=()=>{h.style.fontSize=z+'px';const r=document.createRange();r.selectNode(h.firstChild);return r.getBoundingClientRect().width<=(n?815:955)&&document.querySelector('m').offsetWidth<=955};while(!f()&&z>80)z--;},!!n);
console.log(i+1,await p.evaluate(()=>[Math.round(document.querySelector('.t').getBoundingClientRect().bottom),document.querySelector('h1').scrollWidth,document.querySelector('h1').offsetHeight]));
await p.screenshot({path:`${OUT}/CAR-0101-v8-0${i+1}.jpg`,type:'jpeg',quality:94});}
await br.close()})()
