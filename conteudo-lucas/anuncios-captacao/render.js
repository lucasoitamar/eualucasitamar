// S=<scratch>/k node render.js <anuncio> preview t1 t2 ... | range i n
const { chromium } = require('playwright'); const fs=require('fs');
const S=process.env.S,[,,ad,mode,...r]=process.argv, D=S+'/'+ad;
const html=fs.readFileSync('anuncio.html','utf8').replaceAll('__DIR__','file://'+__dirname).replaceAll('__AD__',ad).replace('__TL__',fs.readFileSync('timeline.json','utf8'));
const f0=`${D}/p${process.pid}.html`; fs.writeFileSync(f0,html);
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}}); p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('file://'+f0); await p.evaluate(()=>document.fonts.load('900 40px Mont')); await p.evaluate(()=>document.fonts.ready);
 const n=Math.round(await p.evaluate(()=>TOTAL)*30), M=fs.readdirSync(D+'/src').length;
 const go=async(i,out)=>{await p.evaluate(([t,f])=>render(t,f),[i/30,`file://${D}/src/f${String(Math.min(M,i+1)).padStart(5,'0')}.jpg`]); await p.screenshot({path:out,type:'jpeg',quality:92});};
 if(mode==='cfg') fs.writeFileSync(D+'/cfg.json',JSON.stringify({...await p.evaluate(()=>CFG),total:n/30}));
 else if(mode==='preview') for(const t of r) await go(Math.round(t*30),`${D}/prev_${t}.jpg`);
 else for(let i=+r[0];i<n;i+=+r[1]) await go(i,`${D}/out/o${String(i).padStart(5,'0')}.jpg`);
 await b.close(); fs.unlinkSync(f0);})();
