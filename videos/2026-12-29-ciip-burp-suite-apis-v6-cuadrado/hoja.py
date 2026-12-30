import sys;from PIL import Image
a=sys.argv; k=int(a[2]);f=[Image.open(x).convert("RGB") for x in a[3:]];w=1900//k if len(f)>=k else 1900//len(f);w=min(w,700);h=w*16//9
o=Image.new("RGB",(w*min(k,len(f)),h*((len(f)+k-1)//k)))
for i,x in enumerate(f): o.paste(x.resize((w,h),1),((i%k)*w,(i//k)*h))
o.save(a[1],quality=90)
