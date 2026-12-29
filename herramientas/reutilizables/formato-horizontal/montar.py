# python montar.py previa|final
import cv2,numpy as np,subprocess,sys
from lados import *
modo=sys.argv[1]; L={(n,l):np.load(f'L{n}_{l}.npy',mmap_mode='r') for n in ES for l in(0,1)}
V=subprocess
if modo=='final':
    ff=V.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','3840x2160','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','16','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-movflags','+faststart',sys.argv[2]],stdin=V.PIPE)
def lado(i,l):
    j=i-170 if 170<=i<256 else i
    n=[k for k in ES if ES[k][0]<=j<ES[k][1]][0]; return L[n,l][j-ES[n][0]].astype(np.float32)
TL=TL[:,-840:]; TR=TR[:,:840]; E=840
D0=[np.exp(-TL/90.)[...,None],np.exp(-TR/90.)[...,None]]
A,B=(int(sys.argv[3]),int(sys.argv[4])) if modo=='final' else (0,10**6)
c=cv2.VideoCapture(VID); i=0; hoja=[]
QU=[0,10,30,45,62,69,100,136,141,155,168,170,172,175,190,215,250,257,290,320,350,379,382,389,400,440,500,520,527,531,533,540,560,609,612,630,660,690,705,714,717]
while 1:
    ok,f=c.read()
    if not ok or i>=B:break
    if i<A: i+=1;continue
    if modo=='previa' and i not in QU: i+=1;continue
    s=limpio(f[362:1888],i); X=[]
    for l in(0,1):
        e=lado(i,l)
        if i>=715: e*=0
        else:
            v=(s[:,:8] if l==0 else s[:,-8:]).astype(np.float32).mean(1,keepdims=True); p=(e[:,-8:] if l==0 else e[:,:8]).mean(1,keepdims=True)
            d=v-p
            if 168<=i<=178 or 524<=i<=546:
                g=cv2.GaussianBlur(d,(1,0),sigmaX=1,sigmaY=130).reshape(H,1,3); e+=g*np.exp(-(TL if l==0 else TR)/1500.)[...,None]; d=d-g
            d=cv2.GaussianBlur(d,(1,0),sigmaX=1,sigmaY=9).reshape(H,1,3)
            if 384<=i<=394 and l==1: d[540:1030]=0
            e+=d*(D0[l]**(.38 if l==0 and 34<=i<=88 else 1))
        if l==0 and (i<140 or 170<=i<256): e=mez(e,cv2.GaussianBlur(e,(0,0),sigmaX=8,sigmaY=1),ss(TL,20,140))
        if l==1 and (i<140 or 170<=i<256): e=mez(e,cv2.GaussianBlur(e,(0,0),sigmaX=15,sigmaY=2),ss(TR,10,150))
        if l==0 and 612<=i<715: e=mez(e,cv2.GaussianBlur(e,(0,0),sigmaX=9,sigmaY=2),1-ss(TL,30,110))
        z={529:6,530:14,531:22,532:30,533:34,534:32,535:26,536:20,537:14,538:9,539:5}.get(i)
        if z and i<715: e=cv2.GaussianBlur(e,(0,0),sigmaX=z,sigmaY=z/4)
        X.append(np.clip(e,0,255).astype('u1'))
    f=f.copy(); f[:362,:3]=f[:362,5:6]; f[1888:,:3]=f[1888:,5:6]; f[:362,-6:]=f[:362,-9:-8]; f[1888:,-6:]=f[1888:,-9:-8]; f[362:1888]=s
    o=np.empty((2160,3840,3),'u1'); o[:,E:E+W]=f
    o[:362,:E]=f[:362,5:6]; o[1888:,:E]=f[1888:,5:6]; o[:362,E+W:]=f[:362,-9:-8]; o[1888:,E+W:]=f[1888:,-9:-8]
    o[362:1888,:E]=X[0]; o[362:1888,E+W:]=X[1]
    if modo=='final': ff.stdin.write(o.tobytes())
    else:
        q=cv2.resize(o,(960,540),interpolation=3); cv2.putText(q,str(i),(5,20),0,.6,(0,255,255),2); hoja.append(q)
    i+=1
if modo=='final': ff.stdin.close(); print('ffmpeg',ff.wait(),i)
else:
    while len(hoja)%3: hoja.append(hoja[0]*0)
    for k in range(0,len(hoja),12): cv2.imwrite(f'prev{k//12}.jpg',np.vstack([np.hstack(hoja[j:j+3]) for j in range(k,min(k+12,len(hoja)),3)]),[1,88])
