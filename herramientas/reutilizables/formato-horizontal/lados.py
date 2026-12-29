# genera lados por escena: python lados.py <grupo>
import cv2,numpy as np,pickle,sys
from placas import *
mov=pickle.load(open('mov.pkl','rb')); VID='C:/Users/user/Desktop/kkk.mp4'; ST=420
def borde(i): return 0 if not 381<=i<=611 else (26 if 518<=i<=546 else 9)
def limpio(s,i):
    b=borde(i)
    if b: s=s.copy(); s[:,:b]=s[:,b:2*b][:,::-1]; s[:,-b:]=s[:,-2*b:-b][:,::-1]
    return s
def tr(n,lado,i): # matriz i->i+1 en coords de escena
    a,S=mov[n,lado]; k=min(max(i-a,0),len(S)-1)
    if n==0 and lado==1: return np.float64([[1,0,(S[k]@[W,763,1])[0]],[0,1,0],[0,0,1]])
    return np.vstack([(S[k])+np.eye(3)[:2],[0,0,1]])
def warp(ext,s,M,lado):
    if lado==0:
        t=s[:,:ST]; x=ext.shape[0]-H
        if x: t=np.vstack([t,t[::-1][1:x+1]])
        C=np.hstack([ext,t.astype(np.float32)])
        O=np.float64([[1,0,E],[0,1,0],[0,0,1]])
    else:
        C=np.hstack([s[:,-ST:].astype(np.float32),ext]); O=np.float64([[1,0,ST-W],[0,1,0],[0,0,1]])
    R=cv2.warpAffine(C,(O@M@np.linalg.inv(O))[:2],(C.shape[1],C.shape[0]),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    return R[:,:E] if lado==0 else R[:,ST:]
def escena(n,a,b,lado):
    c=cv2.VideoCapture(VID); c.set(1,a); Z=680; F=[]
    for i in range(a,b):
        q=limpio(c.read()[1][362:1888],i); F.append((q[:,:Z] if lado==0 else q[:,-Z:]).copy())
    def g(i):
        q=np.zeros((H,W,3),'u1')
        if lado==0: q[:,:Z]=F[i-a]
        else: q[:,-Z:]=F[i-a]
        return q
    out=np.lib.format.open_memmap(f'L{n}_{lado}.npy','w+','u1',(b-a,H,840,3)); u8=lambda e:np.clip(e[:H,-840:] if lado==0 else e[:H,:840],0,255).astype('u1'); inv=np.linalg.inv
    adelante=True; k0=a; ref=None
    if n in(0,):
        if lado==0: ini=lambda f:rosa_izq(f)
        else: adelante=False; f2=cuadro(2); ini=lambda f:rosa_der(f,f2)
    elif n in(3,6):
        ini=azul_izq if lado==0 else azul_der
        if n==6: k0=635 if lado else a
        if lado==1: ref={3:16500,6:24000}[n]
    else:
        L=TL if lado==0 else TR; ini=lambda f:mon(f,L,lado==0)
        if n in(4,5): adelante=False
    ks=b-1 if not adelante else k0
    if n==4: ks=516
    if n==5: ks=600
    if n==3 and lado==1: ini=lambda f:azul_der(f,395)
    if n==6 and lado==1: ini=lambda f:azul_der(f,395)
    if n==6 and lado==0: ini=lambda f:azul_izq(f,(545,400),760)
    if n==3 and lado==0: ini=lambda f:azul_izq(f,alto=760)
    SIN={}
    if n==0 and lado==0:
        c.set(1,178)
        for i in range(8,85):
            q=c.read()[1][362:1888]; q[:,Z:]=0; SIN[i]=q
        SIN[0]=cuadro(0)
        for i in range(1,8): SIN[i]=cv2.warpAffine(SIN[i-1],tr(0,0,i-1)[:2],(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    ext=ini(limpio(cuadro(ks),ks)).astype(np.float32); out[ks-a]=u8(ext)
    todo=None
    m4=(1-ss(TL if lado==0 else TR,110,230))*(1-ss(yy,520,560)); m4=m4[...,None]*.2
    def calido(q): # mano dentro de la zona reflejada (mitad inferior, panel azul)
        r=q[880:,-430:].astype(int); return int(((r[...,2]>110)&(r[...,2]>r[...,0]+15)).sum())>250
    CAL=[calido(q) for q in F] if n==6 and lado==1 else []
    if CAL: print('mano',n,[a+k for k,v in enumerate(CAL) if v])
    def refresca(e,i):
        if n in(3,6) and lado==1:
            w=np.full((H,1,1),.28,np.float32)
            if any(CAL[max(0,i-a-3):i-a+4]): w[:,0,0]*=1-ss(np.arange(H),760,860)
            if n==6 and i<628: return e
            return e*(1-w)+azul_der(g(i),395)*w
        if n in(4,5) and not 524<=i<=546:
            t=TL if lado==0 else TR; v=rm(g(i),(t+10) if lado==0 else (W-11-t),yy); return e*(1-m4)+v*m4
        return e
    e=ext
    for i in range(ks+1,b):
        q=g(i-1) if not(n==0 and lado==0 and i-1<=84) else SIN[i-1]
        e=refresca(warp(e,q,tr(n,lado,i-1),lado),i)
        if todo is not None: todo[i-a]=np.clip(e,0,255)
        out[i-a]=u8(e)
    e=ext
    for i in range(ks-1,a-1,-1):
        s=g(i+1)
        if n==4 and lado==1 and i<397: s=np.repeat(e[:,:1],W,1)
        e=refresca(warp(e,s,inv(tr(n,lado,i)),lado),i); out[i-a]=u8(e)
    out.flush()
    if todo is not None: np.save('S3_0_ext.npy',todo)
PAR=int(open('par.txt').read()) if __import__('os').path.exists('par.txt') else 0
ES={0:(0,140),1:(140,170),3:(256,381),4:(381,533),5:(533,612),6:(612,719)}
if __name__=='__main__':
    cv2.setNumThreads(5)
    for t in sys.argv[1:]:
        n,l=map(int,t.split(',')); escena(n,*ES[n],l); print(t,flush=True)
