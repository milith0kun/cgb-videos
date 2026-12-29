import cv2,numpy as np
W,H,E=2160,1526,1400
cap=None
def cuadro(i):
    global cap
    cap=cap or cv2.VideoCapture('C:/Users/user/Desktop/kkk.mp4'); cap.set(1,i); return cap.read()[1][362:362+H]
yy,xx=np.mgrid[0:H,0:E].astype(np.float32); TL=E-xx; TR=xx+1
def rm(f,u,v): return cv2.remap(f,u.astype(np.float32),v.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
def tri(t,a): m=np.mod(t,2*a); return np.where(m>a,2*a-m,m)
def mez(A,B,a): a=a[...,None]; return A*(1-a)+B*a
def ss(t,a,b): x=np.clip((t-a)/(b-a),0,1); return x*x*(3-2*x)
def desenfoque(I,t,s,a,b): return mez(I.astype(np.float32),cv2.GaussianBlur(I,(0,0),s).astype(np.float32),ss(t,a,b))
def vin(I,t,k=.3): return I*(1-k*ss(t,250,840))[...,None]
def azul_izq(f,c=(650,560),alto=0):
    y=np.repeat(np.arange(H+alto,dtype=np.float32)[:,None],E,1); T=np.repeat(TL[:1],H+alto,0)
    c1=np.interp(y,[0,H],list(c)); u=tri(T,c1); return vin(rm(f,u,y-.31*(T+u)),T)
def azul_der(f,lim=565):
    u=tri(TR,lim); m=np.interp(yy,[0,500,1000,H],[.33,.26,.21,.16]); return vin(rm(f,W-1-u,yy+m*(TR+u)),TR)
def hueco(f): # separación oscura entre monitores, sin la presentadora
    s=np.median(f[60:430,775:895].astype(np.float32),0); return cv2.GaussianBlur(np.repeat(s[None],H,0),(0,0),2)
def mon(f,t,izq):
    b=10
    if izq:
        A=rm(f,np.where(t<300,t+b,1650+tri(t-420,490)),yy); g=hueco(f)
        B1=rm(f,b+tri(t,440),yy); B2=rm(f,b+tri(t/3.2,170),yy)
    else:
        u=np.abs(775-(t-420)); u=np.where((yy>590)&(u>630)&(t>300),1260-u,u); A=rm(f,np.where(t<300,W-1-b-t,u),yy); g=hueco(f)[:,::-1]
        B1=rm(f,W-1-b-tri(t/1.7,300),yy); B2=rm(f,W-1-b-tri(t/3.6,240),yy)
    G=np.zeros_like(A,np.float32); k=np.clip((t[0]-300),0,119).astype(int); G[:]=g[:,k]
    A=mez(A,G,((t>=300)&(t<420)).astype(np.float32))
    B1=desenfoque(B1,t,16,40,300)
    B=mez(B1,B2,ss(yy,1150,1290)); 
    I=mez(A,B,np.clip((yy-800)/16+.5,0,1))
    return vin(I,t)
VP=(3231.,652.)
def rosa_izq(f,s=1.36):
    x=xx-E; D=rm(f,VP[0]-(VP[0]-x)/s,VP[1]+(yy-VP[1])/s)
    D=cv2.GaussianBlur(D,(0,0),5); M=rm(f,TL,yy); return vin(mez(M,D,ss(TL,5,110)),TL,.15)
def rosa_der(f,f2=None):
    m0=(VP[1]-yy)/1071.; M=rm(f,W-1-TR,yy-2*m0*260*(1-np.exp(-TR/260.)))
    C=rm(f if f2 is None else f2,1180+TR*.68,VP[1]+(yy-VP[1])*1.12)
    I=mez(M,C,ss(TR,40,330)).astype('u1'); I=desenfoque(cv2.GaussianBlur(I,(0,0),5),TR,20,150,840); return vin(I,TR,.25)
if __name__=='__main__':
    f=cuadro(600); print([f[300,x].tolist() for x in(0,2,4,6,8,10,12,2147,2150,2152,2154,2156,2159)])
    o=[]
    f=cuadro(2); o.append(np.hstack([rosa_izq(f),f,rosa_der(f)]))
    f=cuadro(258); o.append(np.hstack([azul_izq(f),f,azul_der(f)]))
    f=cuadro(525); o.append(np.hstack([mon(f,TL,1),f,mon(f,TR,0)]))
    f=cuadro(600); o.append(np.hstack([mon(f,TL,1),f,mon(f,TR,0)]))
    cv2.imwrite('placas.jpg',np.vstack([cv2.resize(np.clip(i,0,255).astype('u1'),None,fx=.45,fy=.45,interpolation=3) for i in o]),[1,90])
