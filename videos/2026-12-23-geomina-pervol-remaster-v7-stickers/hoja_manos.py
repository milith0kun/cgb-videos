import json,subprocess,sys,io
from PIL import Image,ImageDraw
M=json.load(open('manos.json'));T=[float(x) for x in sys.argv[2].split(',')]
S=Image.new('RGB',(2700,313*((len(T)+9)//10)))
for i,n in enumerate(T):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(n),'-i','assets/natural.mp4','-frames:v','1','-vf','scale=994:1766','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    b=Image.new('RGB',(1080,1920));b.paste(Image.open(io.BytesIO(r)),(43,154));d=ImageDraw.Draw(b)
    for m in M[int(n*30)]:
        for k,c in(('palma','red'),('indice','lime')):
            x,y=m[k];d.ellipse((x-18,y-18,x+18,y+18),fill=c)
    b=b.crop((0,450,1080,1700)).resize((270,312));ImageDraw.Draw(b).text((4,4),f'{n:.2f}',fill='blue',font_size=26);S.paste(b,(i%10*270,i//10*313))
S.save(sys.argv[1])
