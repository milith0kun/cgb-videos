// node render.mjs film [muestras] [i0 i1 salida] | node render.mjs foto <muestras> t1 t2 ...
import {chromium} from 'playwright'
import {spawn} from 'node:child_process'
import {once} from 'node:events'
import http from 'node:http'
import fs from 'node:fs'
import path from 'node:path'
const dir=import.meta.dirname,base=path.resolve(dir,'..'),[modo,mu='16',...args]=process.argv.slice(2)
const mime={'.js':'text/javascript','.html':'text/html','.json':'application/json','.png':'image/png','.ttf':'font/ttf','.woff2':'font/woff2','.webp':'image/webp','.jpg':'image/jpeg'}
const tres=path.resolve(dir,'../../../plantillas/plastilina-3d/3d/node_modules')
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]),f=path.join(u.startsWith('/three/')?tres:base,u);if(!fs.existsSync(f)||!fs.statSync(f).isFile()){r.writeHead(404);return r.end()}
  r.writeHead(200,{'content-type':mime[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0,'127.0.0.1');await once(srv,'listening')
const b=await chromium.launch({channel:'chrome',headless:true,args:['--enable-gpu','--ignore-gpu-blocklist','--use-angle=d3d11']})
try{
  const p=await b.newPage({viewport:{width:1080,height:1920}});let err=0
  p.on('console',e=>{if(e.type()!='log'||!/^\[/.test(e.text()))console.log(e.text().slice(0,900))});p.on('pageerror',e=>{err=1;console.error(String(e.stack||e).slice(0,1200));if(!p.listo)process.exit(1)})
  await p.goto(`http://127.0.0.1:${srv.address().port}/3d/set.html`)
  await p.waitForFunction(()=>window.LISTO,null,{timeout:25000}).catch(e=>{throw Error('no cargó')})
  p.listo=1;const T0=Date.now(),fr=async(t,q)=>Buffer.from(await p.evaluate(([t,m,q])=>window.dibuja(t,m,q),[t,+mu,q]),'base64')
  if(modo=='film'){
    const tot=Math.round(await p.evaluate(()=>window.DUR)*24),[i0,i1,sal]=[+args[0]||0,Math.min(+args[1]||tot,tot),args[2]||'assets/imagen.mp4']
    const ff=spawn('ffmpeg',['-loglevel','error','-y','-framerate','24','-f','image2pipe','-vcodec','mjpeg','-i','pipe:0','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-vcodec','libx264','-profile:v','high','-crf','18','-preset','slow','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',path.join(base,sal)],{stdio:['pipe','inherit','inherit']})
    for(let i=i0;i<i1;i++){if(!ff.stdin.write(await fr(i/24,.97)))await once(ff.stdin,'drain');if(i%60==0)console.log(i,((Date.now()-T0)/1000).toFixed(0)+'s')}
    ff.stdin.end();if((await once(ff,'close'))[0])throw Error('ffmpeg')
  }else for(const t of(fs.mkdirSync(path.join(base,'revision'),{recursive:true}),args))fs.writeFileSync(path.join(base,'revision',modo+'-'+(+t).toFixed(2).padStart(5,'0')+'.jpg'),await fr(+t,.92))
  console.log('ok',((Date.now()-T0)/1000).toFixed(1)+'s');if(err)process.exitCode=1
}finally{await b.close();srv.close()}
