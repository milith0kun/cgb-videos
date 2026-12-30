import subprocess,sys,numpy as np
d=sys.argv[1]
for n in ['gotita','topo','buho']:
    r=subprocess.Popen(['ffmpeg','-v','error','-i',f'{d}/{n}.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','720x1280','-r','24','-i','-','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','0','-crf','24','-g','12','-auto-alt-ref','0',f'{d}/{n}-alpha.webm'],stdin=subprocess.PIPE)
    while True:
        b=r.stdout.read(720*1280*3)
        if len(b)<720*1280*3: break
        a=np.frombuffer(b,np.uint8).reshape(1280,720,3).astype(np.int16)
        R,G,B=a[...,0],a[...,1],a[...,2]
        verde=G-np.maximum(R,B)
        al=np.clip((70-verde.astype(np.float32))*255/45,0,255)
        # la elipse clara del piso que venia en la imagen de referencia
        mn=a.min(2); y0,um=(930,170) if n=='topo' else (1035,100); sombra=(mn>um)&(a.max(2)-mn<(105 if n=='gotita' else 75))
        sombra[:(990 if n=='gotita' else y0)]=False; al[sombra]=0
        G2=np.where(verde>0,np.maximum(R,B),G)
        out=np.dstack([R,G2,B,al]).astype(np.uint8)
        w.stdin.write(out.tobytes())
    w.stdin.close(); w.wait()
