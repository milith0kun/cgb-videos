// Crea un video con el estilo «plastilina»: npm run plastilina -- <slug> --marca geomina|ciip|biomedic|cgb
import fs from 'node:fs'
import path from 'node:path'
import {execSync} from 'node:child_process'
const aqui=import.meta.dirname,raiz=path.resolve(aqui,'../..'),a=process.argv.slice(2),k=a.indexOf('--marca'),marca=k<0?'cgb':a[k+1],slug=a.find((x,i)=>!x.startsWith('--')&&i!==k+1||(k<0&&i===0))
const LOGOS={geomina:'geomina-horizontal-blanco-cian',ciip:'ciip-horizontal-cian-blanco',biomedic:'biomedic-horizontal-cian-blanco',cgb:'cgb-horizontal-blanco'}
if(!slug||!/^[a-z0-9-]+$/.test(slug)||!LOGOS[marca]){console.error('Uso: npm run plastilina -- <slug-en-minusculas> --marca geomina|ciip|biomedic|cgb');process.exit(1)}
const hoy=new Date().toLocaleDateString('en-CA',{timeZone:'America/Lima'}),dest=path.join(raiz,'videos',`${hoy}-${slug}`)
if(fs.existsSync(dest)){console.error('Ya existe '+dest+'. Usa otro nombre (v2, v3…).');process.exit(1)}
fs.mkdirSync(dest,{recursive:true})
for(const f of['3d','guion','hoja.py','voz.py','preparar.py','audio.py'])fs.cpSync(path.join(aqui,f),path.join(dest,f),{recursive:true,filter:s=>!s.includes('node_modules')})
for(const d of['assets/fonts','assets/marca','renders','revision'])fs.mkdirSync(path.join(dest,d),{recursive:true})
fs.copyFileSync(path.join(raiz,'marca/fuentes/Montserrat-Variable.ttf'),path.join(dest,'assets/fonts/Montserrat-Variable.ttf'))
fs.copyFileSync(path.join(raiz,'marca/logos',marca,LOGOS[marca]+'.png'),path.join(dest,'assets/marca/logo.png'))
const c=path.join(dest,'3d/contenido.js');fs.writeFileSync(c,fs.readFileSync(c,'utf8').replace("marca:'geomina'",`marca:'${marca}'`).replace("fondo:'mina'",marca==='geomina'?"fondo:'mina'":"fondo:'estudio'"))
fs.writeFileSync(path.join(dest,'brief.json'),JSON.stringify({idea:slug,marca,tipo:'promo',motor:'plastilina-3d (Three.js)',formato:'1080x1920',fps:24,estado:'borrador',hechosConfirmados:[],supuestos:[]},null,1))
// Three.js: copia local compartida; solo se descarga la primera vez
const three=path.join(aqui,'3d/node_modules/three');if(!fs.existsSync(three))execSync('npm install --no-audit --no-fund',{cwd:path.join(aqui,'3d'),stdio:'inherit'})
fs.cpSync(three,path.join(dest,'3d/node_modules/three'),{recursive:true})
console.log(dest)
