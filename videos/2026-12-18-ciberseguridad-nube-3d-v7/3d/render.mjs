import {chromium} from 'playwright'
import {spawn} from 'node:child_process'
import {once} from 'node:events'
import fs from 'node:fs'
import path from 'node:path'
import {pathToFileURL} from 'node:url'
const dir=import.meta.dirname,base=path.resolve(dir,'..')
const args=process.argv.slice(2),film=args[0]==='film'
const browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-gpu','--ignore-gpu-blocklist','--use-angle=d3d11','--allow-file-access-from-files','--disable-background-timer-throttling']})
try{
 const p=await browser.newPage({viewport:{width:1080,height:1920}})
 p.on('console',e=>console.log(e.text().slice(0,800)));p.on('pageerror',e=>console.error(String(e).slice(0,800)))
 await p.goto(pathToFileURL(dir+'/set.html').href)
 await p.waitForFunction(()=>window.drawSet,null,{timeout:60000})
 const frame=async t=>Buffer.from(await p.evaluate(t=>window.drawSet(t),t),'base64')
 if(film){
  const ff=spawn('ffmpeg',['-hide_banner','-loglevel','error','-y','-framerate','30','-f','image2pipe','-vcodec','mjpeg','-i','pipe:0','-vf','scale=1080:1920:flags=lanczos:in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-vcodec','libx264','-crf','12','-g','15','-preset','veryfast','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-movflags','+faststart',path.join(base,'assets',args[1]||'escena3d.mp4')],{stdio:['pipe','inherit','inherit']})
  const t0=Date.now()
  for(let i=0;i<1050;i++){if(!ff.stdin.write(await frame(i/30)))await once(ff.stdin,'drain');if(!(i%90))console.log(i,((Date.now()-t0)/1000).toFixed(1)+'s')}
  ff.stdin.end();if((await once(ff,'close'))[0])throw Error('ffmpeg')
 }else for(const t of args)fs.writeFileSync(path.join(base,'revision','set-'+t+'.jpg'),await frame(+t))
}finally{await browser.close()}
