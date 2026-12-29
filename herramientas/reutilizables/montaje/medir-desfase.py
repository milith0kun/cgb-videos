import subprocess,sys,json,numpy as np
from scipy.signal import correlate
def L(f,ss,t,ch):
    b=subprocess.check_output(['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',f,'-vn','-af',f'pan=mono|c0=c{ch},highpass=f=200,lowpass=f=3500','-ar','8000','-f','f32le','-']);return np.frombuffer(b,np.float32)
for p in sys.argv[1:]:
    C=json.load(open(p+'/corte.json',encoding='utf8'));ks=list(C['inicio'])
    for k,(toma,a,b) in zip(ks,C['segmentos']):
        t0=C['inicio'][k];d=min(b-a,15.6)
        for off in ([0] if d<6 else [0,d-5]):
            n=min(d-off,5);x=L('C:/Users/user/Desktop/VID_20261226_%s.mp4'%{'a':'110321','b':'110321','c':'114423'}.get(k,'115054'),a+off,n,1);y=L(p+'/assets/voz.wav',max(0,t0+off-.4),n+.8,0)
            c=correlate(y,x,'valid');i=np.argmax(np.abs(c));print(p[-3:],k,'%.1f'%off,'desfase ms',round((i/8000-min(.4,t0+off))*1000), 'nivel', round(20*np.log10(np.sqrt((y**2).mean())),1))
