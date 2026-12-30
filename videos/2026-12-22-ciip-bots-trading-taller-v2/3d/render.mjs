import {chromium} from 'playwright'
import {spawn} from 'node:child_process'
import {once} from 'node:events'
import fs from 'node:fs'
import path from 'node:path'
import {pathToFileURL} from 'node:url'
const dir=import.meta.dirname,base=path.resolve(dir,'..'),args=process.argv.slice(2),film=args[0]==='film'
const browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-gpu','--ignore-gpu-blocklist','--use-angle=d3d11','--allow-file-access-from-files']})
try{
 const p=await browser.newPage({viewport:{width:1080,height:1920}})
 p.on('console',e=>console.log(e.text().slice(0,500)));p.on('pageerror',e=>console.error(String(e).slice(0,800)))
 await p.goto(pathToFileURL(dir+'/set.html').href)
 await p.waitForFunction(()=>window.drawSet,null,{timeout:60000})
 const frame=async t=>Buffer.from(await p.evaluate(t=>window.drawSet(t),t),'base64')
 if(film){
  const n=Math.round(await p.evaluate(()=>window.DUR)*30)
  const ff=spawn('ffmpeg',['-loglevel','error','-y','-framerate','30','-f','image2pipe','-vcodec','mjpeg','-i','pipe:0','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-vcodec','libx264','-crf','14','-g','15','-preset','veryfast','-movflags','+faststart',path.join(base,'assets','escena3d.mp4')],{stdio:['pipe','inherit','inherit']})
  for(let i=0;i<n;i++)if(!ff.stdin.write(await frame(i/30)))await once(ff.stdin,'drain')
  ff.stdin.end();if((await once(ff,'close'))[0])throw Error('ffmpeg')
 }else for(const t of args)fs.writeFileSync(path.join(base,'revision','set-'+t+'.jpg'),await frame(+t))
}finally{await browser.close()}
