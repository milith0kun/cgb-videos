"""Recorta los logos 3D que envio el usuario (fondo azul liso -> transparente)."""
from pathlib import Path
import numpy as np
from PIL import Image
P=Path(__file__).resolve().parent/"assets/logos"
im=Image.open(P/"software-usuario.webp").convert("RGB"); k=im.width/1890
a=np.asarray(im).astype(float); bg=np.median(a[:200,:200].reshape(-1,3),0)
al=np.clip((np.sqrt(((a-bg)**2).sum(2))-20)/26,0,1)
out=Image.fromarray(np.dstack([a,al*255]).astype(np.uint8),"RGBA")
for n,box in {"python":(160,440,590,925),"thm":(640,460,1250,840),"wazuh":(1295,455,1765,900),"metasploit":(110,985,635,1410),"azure":(705,1010,1130,1430),"burp":(1210,995,1785,1420)}.items():
    c=out.crop(tuple(int(v*k) for v in box)); c=c.crop(c.getchannel("A").point(lambda v:255 if v>40 else 0).getbbox()); c.save(P/f"u-{n}.png"); print(n,c.size)
h=Image.new("RGBA",(1500,800),(3,11,28,255))
for i,n in enumerate(["python","thm","wazuh","metasploit","azure","burp"]):
    c=Image.open(P/f"u-{n}.png"); c.thumbnail((480,380)); h.alpha_composite(c,(10+(i%3)*500,10+(i//3)*400))
h.convert("RGB").save(P/"hoja.jpg")
