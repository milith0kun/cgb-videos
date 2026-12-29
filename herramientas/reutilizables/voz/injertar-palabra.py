"""Kate omitió «CIIP»: se inserta su propio «CIIP» de la toma del video anterior en la pausa previa a «LATAM» -> assets/voz/kate-corregida.wav"""
import subprocess, json, numpy as np
from scipy.io import wavfile
SR=44100
def lee(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32).copy()
x=lee('assets/voz/kate.mp3'); y=lee('../2026-12-28-taller-burp-suite-desconocido-v2/assets/voz/kate.mp3')
C=34.56-.7; a,b=int((C+.685)*SR),int((C+1.2)*SR); s=y[a:b].copy()
rms=lambda q:np.sqrt(np.mean(q**2)); lx=x[int(35.65*SR):int(36.05*SR)]; ly=y[int((C+.985)*SR):int((C+1.4)*SR)]; s*=rms(lx)/rms(ly)
f=int(.008*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
fin=int(35.855*SR); x[int(35.2*SR):fin]=0; x[fin-len(s):fin]=s; wavfile.write('assets/voz/kate-corregida.wav',SR,(np.clip(x,-1,1)*32767).astype(np.int16))
P=json.load(open('assets/voz/kate.json',encoding='utf-8'))
for i,w in enumerate(P):
    if w['text']=='CIIP': w['start'],w['end']=round(fin/SR-len(s)/SR,3),35.62; P[i+1]['start']=35.635; print(P[i-1:i+3])
json.dump(P,open('assets/voz/kate.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
