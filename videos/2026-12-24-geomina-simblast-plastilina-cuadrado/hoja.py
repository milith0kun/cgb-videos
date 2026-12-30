import sys;from PIL import Image,ImageOps
a=sys.argv;k=int(a[2]);f=a[3:];w=2000//k
o=Image.new("RGB",(w*k,w*((len(f)+k-1)//k)))
for i,x in enumerate(f): o.paste(ImageOps.expand(Image.open(x).convert("RGB").resize((w-4,w-4)),2,"white"),((i%k)*w,(i//k)*w))
o.save(a[1],quality=90)
