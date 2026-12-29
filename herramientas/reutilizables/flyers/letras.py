"""Título v4: Montserrat 900 redondeada, con volumen, contorno blanco y nieve. Sale assets/titulo-v4.png (2160x1000, franja superior)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
S=2160; H0=1000; K=2
def smooth(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def linea(txt,size,base,cx,track,arco):
    f=ImageFont.truetype('assets/Montserrat-Variable.ttf',size*K); f.set_variation_by_axes([900])
    ws=[f.getlength(c)+track*K for c in txt]; x=cx*K-(sum(ws)-track*K)/2; M=np.zeros((H0,S),np.float32)
    for i,(c,w) in enumerate(zip(txt,ws)):
        mx=x+w/2; d=(mx-cx*K)/(500*K); g=Image.new('L',(900,900)); ImageDraw.Draw(g).text((450,560),c,font=f,fill=255,anchor='ms')
        dy=arco*K*d*d+(-size*.2*K if c=='¡' else 0)
        g=g.rotate(-np.degrees(np.arctan(2*arco*d/500)),center=(450,560),resample=Image.BICUBIC)
        t=Image.new('L',(S,H0)); t.paste(g,(int(mx-450),int(base*K+dy-560))); M=np.maximum(M,np.asarray(t,np.float32)/255); x+=w
    r=size*K*.022
    return smooth(.42,.58,nd.gaussian_filter(M,r))           # esquinas redondeadas
out=np.zeros((H0,S,4),np.float32)
def pon(rgb,a):
    a=np.clip(a,0,1)[...,None]; rgb=np.broadcast_to(np.asarray(rgb,np.float32),(H0,S,3)); A=out[...,3:]
    n=a+A*(1-a); out[...,:3]=np.where(n>0,(rgb*a+out[...,:3]*A*(1-a))/np.maximum(n,1e-6),0); out[...,3:]=n
def dil(M,px): return np.clip(px+.5-nd.distance_transform_edt(M<.5),0,1)
def pinta(M,claro,oscuro,borde,anc,bis,nv,rng):
    B=nd.gaussian_filter(dil(M,anc),1)
    pon([.01,.05,.18],nd.shift(nd.gaussian_filter(B,22),(20,0),order=1)*.75)
    pon(np.array(borde)*.66,nd.shift(B,(9,0),order=1)); pon(borde,B)
    D=nd.distance_transform_edt(M>.5); h=np.sqrt(np.clip(1-(1-np.clip(D/bis,0,1))**2,0,1))*bis*.8
    h=nd.gaussian_filter(h,4); gy,gx=np.gradient(h); nz=1/np.sqrt(gx**2+gy**2+1); nx,ny=-gx*nz,-gy*nz
    dif=np.clip(-.35*nx-.7*ny+.62*nz,0,1)
    v=np.clip(.12+dif*1.1,0,1)[...,None]; col=np.array(oscuro)*(1-v)+np.array(claro)*v
    L=np.array([-.32,-.62,.72]);L/=np.linalg.norm(L); H=L+[0,0,1];H/=np.linalg.norm(H)
    sp=np.clip(nx*H[0]+ny*H[1]+nz*H[2],0,1)**70
    reb=np.clip(ny,0,1)**2*.22
    col=col+sp[...,None]*.6+reb[...,None]*np.array([1,.8,.6]); pon(np.clip(col,0,1),M)
    # nieve: solo en los bordes superiores expuestos
    m=M>.5; xs=np.where(m.any(0))[0]; ys=m.argmax(0)[xs]; N=None
    sel=np.zeros((H0,S),bool); G=nd.gaussian_filter(M,6); sy,sx=np.gradient(G); ok=(sy>1.6*np.abs(sx)); sel[ys,xs]=ok[ys,xs]
    lab,n=nd.label(nd.binary_dilation(sel,np.ones((9,9))))
    im=Image.new('L',(S,H0)); dr=ImageDraw.Draw(im)
    for k in range(1,n+1):
        yy,xx=np.where((lab==k)&sel)
        if len(xx)==0 or np.ptp(xx)<34: continue
        a,b=xx.min(),xx.max(); p=a+6
        while p<b-4:
            q=np.argmin(abs(xx-p)); e=min(p-a,b-p)/max(b-a,1); r=nv*(rng.uniform(8,12)+7*min(e*2.4,1)); y=yy[q]
            dr.ellipse([p-r*1.15,y-r*.95,p+r*1.15,y+r*rng.uniform(.75,1.35)],fill=255); p+=r*.75
    N=smooth(.4,.6,nd.gaussian_filter(np.asarray(im,np.float32)/255,4))
    pon([.02,.06,.2],nd.shift(nd.gaussian_filter(N,5),(8,0),order=1)*M*.45)
    D=nd.distance_transform_edt(N>.5); h=nd.gaussian_filter(np.sqrt(np.clip(D,0,24)*24),3); gy,gx=np.gradient(h); nz=1/np.sqrt(gx**2+gy**2+1)
    v=np.clip(.45+(.3*gx+.75*gy)*nz*.55+.4*nz,0,1)[...,None]
    pon(np.array([.62,.8,.95])*(1-v)+np.array([1,1,1])*v,N)
rng=np.random.default_rng(7)
pinta(linea('¡Feliz',126,246,540,4,20),[.36,.93,1],[.03,.42,.62],[1,1,1],12,24,.72,rng)
pinta(linea('Navidad!',190,430,540,5,34),[1,.17,.2],[.58,.0,.06],[1,1,1],16,34,1,rng)
Image.fromarray((np.clip(out,0,1)*255).astype('uint8'),'RGBA').save('assets/titulo-v4.png')
