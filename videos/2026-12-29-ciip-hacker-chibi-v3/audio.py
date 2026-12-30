"""Musica original sintetizada + efectos + voz -> assets/mezcla.wav a -14 LUFS."""
import subprocess
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
P=Path(__file__).resolve().parent; SR=48000; DUR=39.8; rg=np.random.default_rng(7)
m=np.zeros(int(SR*(DUR+3)))
def tt(d): return np.arange(int(d*SR))/SR
def f(x,c,t="low"): return sosfilt(butter(2,c,t,fs=SR,output="sos"),x)
def hz(n): return 440*2**((n-69)/12)
def put(x,t,g):
    i=int(t*SR); x=x[:len(m)-i]; m[i:i+len(x)]+=x*g
def pad(ns,d):
    t=tt(d); s=sum(np.sin(2*np.pi*hz(n)*(1+k*.003)*h*t)/h**1.4 for n in ns for k in(-1,1) for h in(1,2,3))
    return f(s,900)*np.minimum(1,t/.6)*np.clip((d-t)/.5,0,1)
def kick(): t=tt(.3); return np.sin(2*np.pi*(48*t+2.5*(1-np.exp(-t*28))))*np.exp(-t/.09)
def hat(): t=tt(.06); return f(rg.standard_normal(len(t)),7000,"high")*np.exp(-t/.012)
def pl(n): t=tt(.35); return np.sin(2*np.pi*hz(n)*t+1.5*np.sin(4*np.pi*hz(n)*t)*np.exp(-t*20))*np.exp(-t/.1)
def whoosh(d=.45): t=tt(d); return f(rg.standard_normal(len(t)),[400,5000],"band")*np.sin(np.pi*t/d)**3
def impact(): t=tt(1.4); return np.sin(2*np.pi*(38*t+3*(1-np.exp(-t*16))))*np.exp(-t/.4)+.3*f(rg.standard_normal(len(t)),900)*np.exp(-t/.1)
def scratch():
    t=tt(.6); fr=900+700*np.sin(2*np.pi*4.5*t); return (np.sin(2*np.pi*np.cumsum(fr)/SR)*.5+f(rg.standard_normal(len(t)),[800,4000],"band"))*np.abs(np.sin(2*np.pi*4.5*t))*np.clip((.6-t)/.1,0,1)
# misterio 0-11.9
for k,c in enumerate([[45,52,57],[41,48,56],[45,52,60]]): put(pad(c,4.2),k*3.9,.035)
for k in range(int(11.6/.3)): put(pl([57,60,64,63][k%4]),k*.3,.07 if k%4 else .1)
for t in np.arange(0,11.5,1.2): put(kick(),t,.35); put(kick(),t+.22,.2)
# vida real 11.9-15.75: ligero
for k in range(12): put(pl([72,76,79,76][k%4]),12.6+k*.26,.09)
# mundo CIIP
B=60/112; ac=[[48,55,64],[45,52,60],[41,53,57],[43,50,59]]
for k in range(int((DUR-15.75)/B)):
    t=15.75+k*B; c=ac[(k//4)%4]
    if k%4==0: put(pad(c,4*B+.3),t,.03)
    put(kick(),t,.32); put(hat(),t+B/2,.12); put(pl(c[k%3]+24),t,.07); put(pl(c[(k+1)%3]+12),t+B/2,.05)
for t in(3.8,8.5,15.75,21.0,25.75,33.9): put(whoosh(),t-.25,.2)
for t in(0.02,10.9,25.75): put(impact(),t,.45)
put(scratch(),11.65,.4)
def glitch(): t=tt(.16); return np.sign(np.sin(2*np.pi*(300+1800*(np.floor(t*60)%5)/5)*t))*np.exp(-t/.08)
for t in(1.2,2.75,5.1,6.84,9.66,13.18,17.07,19.81,28.14,30.3,35.26): put(whoosh(.25),t-.08,.13); put(glitch(),t,.05)
for i,t in enumerate((22.56,23.49,24.30,25.12)): put(pl(76+i*3),t,.25)
for t in(29.1,30.3,31.5,32.5): put(pl(84),t,.14)
m=m[:int(SR*DUR)]; m*=np.clip((DUR-tt(DUR))/1.2,0,1)
m=m/np.abs(m).max()*.55
wavfile.write(P/"assets/fx.wav",SR,(m*32767).astype(np.int16))
subprocess.run(["ffmpeg","-y","-v","error","-i",str(P/"assets/voz.mp3"),"-i",str(P/"assets/fx.wav"),"-filter_complex",
 "[0:a]aresample=48000,apad=whole_dur=39.8,asplit[v][s];[1:a][s]sidechaincompress=threshold=0.03:ratio=5:release=300[m];[m]volume=0.6[mm];[v][mm]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000",
 "-t","39.8","-ac","2",str(P/"assets/mezcla.wav")],check=True)
print("ok")
