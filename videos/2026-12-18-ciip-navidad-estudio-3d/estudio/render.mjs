import {chromium} from 'playwright'
import {spawn} from 'node:child_process'
import {once} from 'node:events'
import fs from 'node:fs'
import path from 'node:path'
import {pathToFileURL} from 'node:url'
const dir=import.meta.dirname,base=path.resolve(dir,'..')
const args=process.argv.slice(2), film=args[0]==='film', w=+process.env.ANCHO||1080
const browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-gpu','--ignore-gpu-blocklist','--use-angle=d3d11','--allow-file-access-from-files','--disable-background-timer-throttling']})
try{
 const p=await browser.newPage({viewport:{width:w,height:w*16/9}})
 p.on('console',e=>console.log(e.text().slice(0,1000)));p.on('pageerror',e=>console.error(e))
 await p.goto(pathToFileURL(dir+'/set.html').href)
 await p.waitForFunction(()=>window.drawSet,null,{timeout:24000})
 async function frame(t){return Buffer.from(await p.evaluate(t=>window.drawSet(t),t),'base64')}
 if(film){
 const ini=+(args[1]||0),fin=+(args[2]||900)
 const ff=spawn('ffmpeg',['-hide_banner','-loglevel','error','-y','-framerate','30','-f','image2pipe','-vcodec','mjpeg','-i','pipe:0','-vf','scale=1080:1920:flags=lanczos:in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-vcodec','libx264','-threads','5','-crf','12','-g','15','-preset','veryfast','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-movflags','+faststart',path.join(base,'assets',args[3]||'estudio.mp4')],{stdio:['pipe','inherit','inherit']})
 let ts=Date.now()
 for(let i=ini;i<fin;i++){if(!ff.stdin.write(await frame(i/30)))await once(ff.stdin,'drain');if(!(i%60))console.log(i,Math.round((Date.now()-ts)/100)/10+'s')}
 ff.stdin.end();if((await once(ff,'close'))[0])throw Error('ffmpeg')
 }else{for(let t of args)fs.writeFileSync(base+'/revision/set-'+t+'.jpg',await frame(+t))}
}finally{await browser.close()}
