"""Recorta las mascotas desde el verde (sin suelo) y mide la cabeza por fotograma para el gorro. -> assets/m/<n>/NNN.webp + cabezas.json"""
import subprocess, json, sys, numpy as np, cv2
from pathlib import Path
from scipy.signal import savgol_filter
P=Path(__file__).resolve().parent.parent; W,H=720,1280; res={}
for n in sys.argv[1:]:
    (P/f'assets/m/{n}').mkdir(parents=True,exist_ok=True)
    raw=subprocess.run(['ffmpeg','-v','error','-i',str(P/f'fuentes/{n}.mp4'),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout
    F=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); med=[]
    for i,fr in enumerate(F):
        a=fr.astype(np.float32); R,G,B=a[...,0],a[...,1],a[...,2]; mx=np.maximum(R,B); verde=G-mx
        al=np.clip((62-verde)/44,0,1)
        # suelo claro de la referencia: gris luminoso, en la parte baja y en una mancha grande
        mn,ma=a.min(2),a.max(2)
        y0,um,sat={'topo':(850,150,50),'gotita':(940,120,95),'buho':(1030,115,70)}[n]
        s=((mn>um)&(ma-mn<sat)).astype(np.uint8); s[:y0]=0
        if n=='topo': s=cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
        k,lab,st,_=cv2.connectedComponentsWithStats(s); g=np.zeros_like(s)
        for c in range(1,k):
            if st[c,4]>(1500 if n=='topo' else 120): g[lab==c]=1
        cerca=cv2.dilate(g,np.ones((13,13),np.uint8))
        claro=(mn>(95 if n!='gotita' else 105))&(ma-mn<(60 if n!='gotita' else 110))
        al[(g>0)|((cerca>0)&claro)]=0
        if n!='gotita': al[(cerca>0)&(verde>4)]=0
        # solo la figura principal
        k,lab,st,_=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8),connectivity=4)
        m=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
        m=cv2.dilate(m,np.ones((3,3),np.uint8)); al=al*m
        al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3),np.uint8)),(0,0),.7)
        G2=np.where(verde>0,mx,G)
        out=np.dstack([B,G2,R,al*255]).clip(0,255).astype(np.uint8)
        cv2.imwrite(str(P/f'assets/m/{n}/{i:03d}.webp'),out,[cv2.IMWRITE_WEBP_QUALITY,93])
        # tramo mas ancho de cada fila
        ab=al
        if n=='topo': ab=cv2.resize(cv2.morphologyEx(cv2.resize((al>.5).astype(np.float32),(W//4,H//4),interpolation=cv2.INTER_AREA),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31))),(W,H))  # quita brazos en alto
        def fila(y):
            f=np.flatnonzero(np.diff(np.r_[0,(ab[y]>.5).astype(np.int8),0])); q=f.reshape(-1,2); j=np.argmax(q[:,1]-q[:,0]); return q[j]
        filas=np.flatnonzero((ab>.5).sum(1)>(30 if n!='buho' else 60)); top=int(filas[0])
        if n=='topo':   # cabeza = pelo oscuro
            ys=range(top+20,top+110,5)
        elif n=='buho': ys=range(top+50,top+150,5)
        else: ys=range(top+230,top+420,10)
        c=np.array([[y,sum(fila(y))/2,np.diff(fila(y))[0]] for y in ys]); pend=np.polyfit(c[:,0],c[:,1],1)[0]
        pies=int(np.flatnonzero((al>.5).sum(1)>8)[-1])
        if n=='gotita': x=sum(fila(top+18))/2; an=float(np.median(c[:,2]))
        else: x=float(np.polyval(np.polyfit(c[:,0],c[:,1],1),top)); an=float(c[-1,2])
        med.append([x,top,pend,an,pies])
    M=np.array(med); 
    from scipy.ndimage import median_filter
    for j in range(4): M[:,j]=savgol_filter(median_filter(M[:,j],5),9,2)
    res[n]=M.round(2).tolist(); print(n,len(F),M[::24].round(1).tolist())
for n in res: (P/f'3d/cabezas-{n}.json').write_text(json.dumps(res[n]),encoding='utf-8')
