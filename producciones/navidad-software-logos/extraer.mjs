import sharp from 'sharp';
import { fileURLToPath } from 'node:url';
import { dirname,join } from 'node:path';
import { readFileSync,writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
const here=dirname(fileURLToPath(import.meta.url));
const pdf=process.argv[2], py=process.argv[3];
const uiUrl='https://uipath.gallerycdn.vsassets.io/extensions/uipath/vsts-uipath-package/6.2.14496431/1796199211507/Microsoft.VisualStudio.Services.Icons.Default';
const sha=x=>createHash('sha256').update(x).digest('hex');
const source={pdf:'Primer Inicio - Ingeniería de Software y Automatización Inteligente con IA.pdf',sha256:sha(readFileSync(pdf)),referencia:'Símbolos de la portada y herramientas de la pág. 15. Mostrar sobre blanco con su proporción original.',marcas:[]};
const nextUrl='https://k2mkucxia43oc7fa.public.blob.vercel-storage.com/front/press/nextjs-assets.zip';
const pdfAssets = JSON.parse(execFileSync(py,['-c',String.raw`
from pypdf import PdfReader
from zipfile import ZipFile
from io import BytesIO
import sys, json, base64
d=PdfReader(sys.argv[1])
out={}
for i in [1311,1318,2793,2796,2847]:
 o=d.get_object(i)
 out[i]={"width":o["/Width"],"height":o["/Height"],"data":base64.b64encode(o.get_data()).decode("ascii")}
out['next']=base64.b64encode(ZipFile(BytesIO(sys.stdin.buffer.read())).read('NEXTJS/icon/light-background/nextjs-icon-light-background.png')).decode('ascii')
print(json.dumps(out))
`,pdf],{input:Buffer.from(await (await fetch(nextUrl)).arrayBuffer()),maxBuffer:5000000}).toString());
const assets=[
 ['python','Python',null,null,{origen:'marca/software/python.svg',nota:'Vector del archivo de marca local.'}],
 ['n8n','n8n',1318,[16,69,102,67],{pagina:15}],
 ['chatgpt','ChatGPT',2847,[0,0,196,196],{pagina:17}],
 ['claude','Claude',2793,[44,32,121,114],{pagina:16}],
 ['cursor','Cursor',1311,[27,25,177,173],{pagina:15}],
 ['uipath','UiPath',null,null,{origen:'https://marketplace.visualstudio.com/items?itemName=uipath.vsts-uipath-package',recurso:uiUrl,nota:'Símbolo cuadrado de la portada, extraído de la marca publicada por UiPath en Visual Studio Marketplace para mayor nitidez.'}],
 ['next','Next.js',null,null,{origen:'https://vercel.com/geist/brands',recurso:nextUrl,nota:'Símbolo sobre claro del archivo oficial de Vercel. El del folleto estaba recortado.'}],
 ['power','Power Automate',2796,[18,0,104,81],{pagina:16}],
];
const layers=[];
for (const [id,nombre,num,crop,desc] of assets) {
 let out;const archivo=id+'.png';
 if(id==='python')out=await sharp(join(here,'../../marca/software/python.svg'),{density:360}).ensureAlpha().png().toBuffer();
 else if(id==='next')out=await sharp(Buffer.from(pdfAssets.next,'base64')).ensureAlpha().png().toBuffer();
 else if(id==='uipath')out=await sharp(Buffer.from(await (await fetch(uiUrl)).arrayBuffer())).extract({left:0,top:119,width:145,height:146}).png().toBuffer();
 else{
 const {width,height,data}=pdfAssets[num];const [left,top,w,h]=crop;
 const rgb=await sharp(Buffer.from(data,'base64'),{raw:{width,height,channels:3}}).extract({left,top,width:w,height:h}).removeAlpha().raw().toBuffer();
 // Decomponer el fondo del folleto y recuperar los valores de alfa de los bordes.
 const rgba=Buffer.alloc(w*h*4);
 const matte=id==='cursor'?239:255;
 for(let i=0;i<w*h;i++){
 const c=Array.from(rgb.subarray(3*i,3*i+3));
 let alpha=Math.min(1,Math.max(0,(matte-Math.min(...c))/matte));
 if(id==='cursor'&&i%w>35&&i%w<145&&Math.floor(i/w)>26&&Math.floor(i/w)<149)alpha=1;
 if(id==='claude'||id==='n8n')alpha=Math.max(...c)-Math.min(...c)<7?0:Math.min(1,alpha/(id==='claude'?0.74:0.73));
 if(id==='power' && alpha>0.10)alpha=1;
 if(alpha<0.025)alpha=0;
 for(let j=0;j<3;j++)rgba[4*i+j]=alpha?Math.max(0,Math.min(255,Math.round((c[j]-matte*(1-alpha))/alpha))):0;
 rgba[4*i+3]=Math.round(255*alpha);
 }
 out=await sharp(rgba,{raw:{width:w,height:h,channels:4}}).trim({background:'#00000000',threshold:4}).png().toBuffer();
 }
 const {width,height}=await sharp(out).metadata();
 const size=185;const {data:buf,info:inf}=await sharp(out).resize(140,124,{fit:'inside'}).png().toBuffer({resolveWithObject:true});
 const i=source.marcas.length,x=28+i%4*205,y=28+Math.floor(i/4)*230;
 layers.push({input:Buffer.from(`<svg width="185" height="220" xmlns="http://www.w3.org/2000/svg"><rect width="185" height="178" rx="28" fill="#fff"/><text x="92.5" y="208" text-anchor="middle" font-family="Arial" font-size="21" fill="#fff">${nombre}</text></svg>`),left:x,top:y});
 layers.push({input:buf,left:x+Math.round((size-inf.width)/2),top:y+Math.round((178-inf.height)/2)});
 source.marcas.push({nombre,archivo,...desc,...(num?{objetoPDF:num}:{}),ancho:width,alto:height,sha256:sha(out)});
 console.log(nombre,width,height);
 writeFileSync(join(here,archivo),out);
}
await sharp({create:{width:856,height:500,channels:3,background:'#092448'}}).composite(layers).png().toFile(join(here,'revision.png'));
writeFileSync(join(here,'fuentes.json'),JSON.stringify(source,null,2)+'\n');
