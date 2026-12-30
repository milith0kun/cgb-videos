import subprocess, numpy as np
p=subprocess.Popen(['ffmpeg','-v','error','-c:v','libvpx-vp9','-i','../2026-12-28-geomina-1228-dinamico-v2/assets/presentador-alpha.webm','-vf','fps=5,alphaextract,scale=270:480','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE)
r={};n=0
while True:
    b=p.stdout.read(270*480)
    if len(b)<270*480: break
    a=np.frombuffer(b,np.uint8).reshape(480,270); t=n/5; n+=1
    col=a[:,70:200]>128; ys=np.where(col.sum(1)>8)[0]
    k=next(i for i,(x,y) in enumerate([(0,3.5),(3.5,5.47),(5.47,13.2),(13.2,17.4),(17.4,18.93),(18.93,40)]) if x<=t<y)
    if len(ys): r.setdefault(k,[]).append(ys[0]*4)
for k,v in sorted(r.items()): print(k,'min',min(v),'p10',int(np.percentile(v,10)),'mediana',int(np.median(v)))
