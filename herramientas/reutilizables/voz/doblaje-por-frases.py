"""Toma 33 de Brian sin cambiar velocidad ni tono; timbre acercado a la grabación real y eco corto de patio -> assets/brian.wav"""
import subprocess
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import welch,firwin2,fftconvolve,butter,sosfilt
P=Path(__file__).resolve().parents[1]; SR=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',P/'assets/brian/brian33.mp3','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
sr,r=wavfile.read(P/'assets/brian/referencia-chico.wav'); r=r.astype(float); r=r[:,0] if r.ndim>1 else r; r=r[int(3.4*sr):int(6.9*sr)]; assert sr==SR
def ltas(y):
    f,p=welch(y,SR,nperseg=4096); c=np.geomspace(100,9000,27); return c,np.array([10*np.log10(p[(f>=k/1.19)&(f<k*1.19)].mean()+1e-15) for k in c])
c,a=ltas(x); _,b=ltas(r); g=b-a; g-=np.median(g[(c>200)&(c<4000)]); g=np.clip(np.convolve(np.pad(g,2,'edge'),np.ones(5)/5,'valid')*.6,-4,4); print('ajuste de timbre dB',dict(zip(c.astype(int).tolist(),g.round(1).tolist())))
x=fftconvolve(x,firwin2(2047,[0,60,*c,12000,SR/2],10**(np.array([-20,-8,*g,g[-1],g[-1]])/20),fs=SR),'same')
# desde, hasta (s de la toma), entrada en el montaje: frases separadas solo por sus silencios
T=[(.12,1.04,.57),(2.17,2.86,1.77),(3.37,3.76,2.47),(3.88,5.19,2.86)]
o=np.zeros(5*SR)
for d,h,i in T:
    s=x[int(d*SR):int(h*SR)].copy(); n1,n2=int(.012*SR),int(.04*SR); s[:n1]*=np.linspace(0,1,n1); s[-n2:]*=np.linspace(1,0,n2)**2; k=int(i*SR); o[k:k+len(s)]+=s
rg=np.random.default_rng(5); n=int(.32*SR); q=np.arange(n)/SR; ir=rg.standard_normal(n)*np.exp(-6.9*q/.32)*(q>.012); ir=sosfilt(butter(2,[250,5200],'band',fs=SR,output='sos'),ir); ir/=np.sqrt((ir**2).sum())
for t,v in ((.009,.5),(.017,-.4),(.027,.3)): ir[int(t*SR)]+=v
w=fftconvolve(o,ir)[:len(o)]; w*=10**(-15/20)*np.sqrt((o**2).mean()/(w**2).mean()); o=o+w; o*=.5/abs(o).max()
wavfile.write(P/'assets/brian.wav',SR,(o*32767).astype(np.int16))
