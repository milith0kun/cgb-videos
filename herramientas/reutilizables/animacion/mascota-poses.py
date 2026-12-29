"""Recorta las poses de Flow (fondo blanco) y prepara cara: párpados, boca abierta y boca media. -> assets/topo/*.png + poses.json"""
import cv2,json,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy import ndimage as nd
E=.72; H='saluda taza celebra salta senala gracias cuenta laptop tnt reloj baila1 baila2 brazos'.split(); S='C:/Users/user/AppData/Local/Temp/claude/s/342973130564/scratchpad/'
L=lambda n:cv2.imread(f'dev/flow/{n}.jpg')
def recorta(a,nar=None):
    g=a.min(2); claro=g>243; lab,n=nd.label(claro); bor=np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]); fon=np.isin(lab,bor[bor>0])
    sz=nd.sum(claro,lab,range(1,n+1)); med=nd.mean(a.min(2),lab,range(1,n+1)); hu=[]
    for i,(s,m) in enumerate(zip(sz,med)):
        if s>2500 and m>252.5 and i+1 not in bor: ys,xs=np.where(lab==i+1); hu.append((int(s),int(xs.mean()),int(ys.mean()),round(float(m),2))); fon|=lab==i+1
    # restos de fondo blanco vistos a través del lente (fuera de la cabeza): blanco puro, pequeño y arriba
    for i,(s_,m) in enumerate(zip(sz,med)):
        if 250<s_<=2500 and i+1 not in bor:
            q=lab==i+1; ys,xs=np.where(q); pct=(a.min(2)[q]>251).mean(); hu.append(('p',int(s_),int(xs.mean()),int(ys.mean()),round(float(m),1),round(float(pct),2)))
            if ys.mean()<750 and (pct>.6 or (pct>.4 and xs.mean()>1000)): fon|=nd.binary_dilation(q,iterations=3)&(a.min(2)>205)
    fon=nd.binary_opening(fon,iterations=2)|(fon&(nd.uniform_filter(fon.astype(np.float32),9)>.55))
    fig=~fon; lab,n=nd.label(fig); sz=nd.sum(fig,lab,range(1,n+1)); fig=np.isin(lab,1+np.where(sz>3000)[0])
    # borde: el alfa sale de cuánto se aparta del blanco respecto del color interior más cercano
    den=nd.binary_erosion(fig,iterations=5); idx=nd.distance_transform_edt(~den,return_distances=False,return_indices=True); C=a[idx[0],idx[1]].astype(np.float32)
    x=a.astype(np.float32); w=255-C; al=np.clip(((255-x)*w).sum(2)/np.maximum((w*w).sum(2),200),0,1); al=np.where(den,1,al); al[~nd.binary_dilation(fig,iterations=2)]=0
    al=np.clip((al-.12)/.8,0,1); col=np.where((al<.98)[...,None],np.clip((x-(1-al[...,None])*255)/np.maximum(al[...,None],.35),0,255),x); m=al<.5; col[m]=C[m]
    osc=C.max(2)<120; bd=(~den)&osc; col[bd]=np.minimum(col[bd],C[bd]*1.1+8)  # pelaje: sin halo blanco
    if nar: # pelaje de la cabeza: separa el pelo gris del blanco del estudio en una banda más ancha
        Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]]; zona=((X-nar[0]+15)/450)**2+((Y-nar[1])/470)**2<1; d2=nd.binary_erosion(fig,iterations=16); i2=nd.distance_transform_edt(~d2,return_distances=False,return_indices=True)
        lisa=cv2.erode(a,np.ones((9,9),np.uint8)); C2=lisa[i2[0],i2[1]].astype(np.float32); C2=cv2.GaussianBlur(C2,(0,0),4); sat=a.max(2).astype(int)-a.min(2)
        b2=zona&~d2&(C2.max(2)<95)&(sat<34); a2=np.clip((250-x.mean(2))/np.maximum(250-C2.mean(2)-45,60),0,1); cl=np.clip(C2*1.25+14,0,255); gr=x.mean(2)>C2.mean(2)*1.25+14
        m=b2&gr; col[m]=cl[m]; al[b2]=np.minimum(al[b2],a2[b2])
    return np.dstack([col,al*255]).astype(np.uint8),hu
NAR={**{k:v['nariz'] for k,v in json.load(open('assets/topo/poses.json')).items() if 'nariz' in v},'aprieta':[800,730],'taza':[881,651]}
def peq(x): return cv2.resize(x,None,fx=E,fy=E,interpolation=cv2.INTER_AREA)
def una(n):
    a=L(n); r,hu=recorta(a,NAR.get(n)); y,x=np.where(r[...,3]>60); caja=[x.min()-6,y.min()-6,x.max()+7,y.max()+7]; d=dict(n=n,hu=hu)
    if n in H:
        b=L(n+'-b'); ga,gb=[cv2.resize(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),None,fx=.35,fy=.35).astype(np.float32) for q in(a,b)]; W=np.eye(2,3,dtype=np.float32); cc,W=cv2.findTransformECC(ga,gb,W,cv2.MOTION_AFFINE,(3,80,1e-6),None,5); W[:,2]/=.35; d['cc']=round(cc,4)
        b=cv2.warpAffine(b,W,(a.shape[1],a.shape[0]),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderValue=(255,)*3)
        if n=='taza': # la boca de esta edición salió con colmillos: usa la de «gracias», mismo rostro de frente
            g0,g1=L('gracias'),L('gracias-b'); x0,y0,x1,y1=560,380,1180,1000; ca,cb_=[cv2.cvtColor(q,cv2.COLOR_BGR2GRAY).astype(np.float32)[y0:y1,x0:x1] for q in(a,g0)]; W2=np.eye(2,3,dtype=np.float32); W2[:,2]=[-9,7]; cg,W2=cv2.findTransformECC(ca,cb_,W2,cv2.MOTION_AFFINE,(3,150,1e-6),None,5)
            W2[:,2]+=np.array([x0,y0])-W2[:,:2]@np.array([x0,y0]); g=cv2.warpAffine(g1,W2,(a.shape[1],a.shape[0]),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP); d['cg']=round(cg,3); YY,XX=np.mgrid[0:a.shape[0],0:a.shape[1]]; Yb=(np.clip((1-np.sqrt(((XX-870)/265)**2+((YY-785)/190)**2))/.18,0,1)*np.clip((YY-625)/25,0,1))[...,None]; b=(b*(1-Yb)+g*Yb).astype(np.uint8)
        df=cv2.GaussianBlur(np.abs(a.astype(int)-b).max(2).astype(np.float32),(0,0),9); m=df>(26 if n=='tnt' else 14); lab,k=nd.label(m); sz=nd.sum(m,lab,range(1,k+1)); o=np.argsort(-sz)[:5]; cs=nd.center_of_mass(m,lab,1+o); 
        bo=int(o[0]); cb=cs[0]; ojos=[(int(i),c) for i,c in zip(o[1:],cs[1:]) if c[0]<cb[0]-60 and sz[i]>2500][:2]; d['partes']=[(int(sz[i]),int(c[1]),int(c[0])) for i,c in zip(o,cs)]
        suave=lambda q,k=9: np.clip(cv2.GaussianBlur(nd.binary_dilation(q,iterations=k+5).astype(np.float32),(0,0),k*.6),0,1)
        mb=suave(lab==bo+1); mo=suave(np.isin(lab,[i+1 for i,_ in ojos]),6)
        # boca media: comprime en vertical la boca abierta hacia el labio superior
        yy,xx=np.where(lab==bo+1); y0,y1,x0,x1=yy.min(),yy.max(),xx.min(),xx.max(); h=y1-y0; Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32)
        ya=y0+.12*h; yb=y0+.74*h; yd=ya+.55*(yb-ya); yf=y1+.10*h; src=np.interp(Y[:,0],[0,ya,yd,yf,a.shape[0]],[0,ya,yb,yf,a.shape[0]]).astype(np.float32)[:,None]; wx=np.clip(1.25*np.cos((X-(x0+x1)/2)/(x1-x0)*np.pi*.92),0,1); med=cv2.remap(b,X,(Y+(src-Y)*wx).astype(np.float32),cv2.INTER_CUBIC)
        t=np.maximum(mb,mo)>.003; ty,tx=np.where(t); rc=[tx.min()-4,ty.min()-4,tx.max()+5,ty.max()+5]; q=lambda im,ms:peq(np.dstack([im,ms*255]).astype(np.uint8)[rc[1]:rc[3],rc[0]:rc[2]])
        cara=np.vstack([q(b,mo),q(b,mb),q(med,mb)]); cv2.imwrite(f'assets/topo/{n}-cara.png',cara)
        d.update(cara=[int(v) for v in rc],nariz=[int(np.mean([c[1] for _,c in ojos])),int((cb[0]+np.mean([c[0] for _,c in ojos]))/2)],boca=[int(cb[1]),int(cb[0])])
    d['caja']=[int(v) for v in caja]; cv2.imwrite(f'assets/topo/{n}.png',peq(r[max(0,caja[1]):caja[3],max(0,caja[0]):caja[2]])); return d,r
with ThreadPoolExecutor(6) as ex: R=list(ex.map(una,H+['aprieta','caja','caja2']))
J={d['n']:d for d,_ in R}; json.dump(J,open('assets/topo/poses.json','w'))
for d,_ in R: print({k:v for k,v in d.items() if k!='cara'})
T=[]
for d,r in R:
    f=np.full(r.shape[:2]+(3,),(120,50,90),np.uint8); al=r[...,3:]/255.; im=(r[...,:3]*al+f*(1-al)).astype(np.uint8); T.append(cv2.resize(im,(330,440),interpolation=cv2.INTER_AREA))
cv2.imwrite(S+'re.jpg',np.vstack([np.hstack(T[:8]),np.hstack(T[8:])]))
C=[]
for d,r in R[:13]:
    x0,y0,x1,y1=d['cara']; p=cv2.imread(f"assets/topo/{d['n']}-cara.png",-1); h=p.shape[0]//3; base=peq(L(d['n'])[y0:y1,x0:x1])[:h,:p.shape[1]].astype(np.float32); fila=[base]
    for i in(1,2):
        im=base.copy(); a=p[i*h:(i+1)*h][...,3:]/255.; im=im*(1-a)+p[i*h:(i+1)*h][...,:3]*a
        if i==1: a=p[:h][...,3:]/255.; im=im*(1-a)+p[:h][...,:3]*a
        fila.append(im)
    C.append(cv2.resize(np.vstack([fila[0],fila[2],fila[1]]).astype(np.uint8),(200,540)))
cv2.imwrite(S+'ca.jpg',np.hstack(C))
