import sys, glob
from pathlib import Path
from PIL import Image, ImageDraw
P=Path(__file__).resolve().parent; fs=sorted(glob.glob(str(P/"revision"/"foto-*.jpg")), key=lambda f: float(Path(f).stem.split("-")[1]))
W,H=360,640; s=Image.new("RGB",(W*6,H*((len(fs)+5)//6)),"black")
for i,f in enumerate(fs):
    im=Image.open(f).resize((W,H)); d=ImageDraw.Draw(im); d.rectangle((0,0,70,18),fill="black"); d.text((3,3),Path(f).stem[5:],fill="white"); s.paste(im,((i%6)*W,(i//6)*H))
s.save(P/"revision"/(sys.argv[1] if len(sys.argv)>1 else "hoja.jpg"),quality=88)
