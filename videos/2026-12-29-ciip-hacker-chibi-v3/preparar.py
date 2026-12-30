"""Iconos de herramientas (recortados del flyer del guion) y clips de Flow ajustados a cada escena."""
import subprocess, sys, zipfile, io
from pathlib import Path
from PIL import Image
P=Path(__file__).resolve().parent
fly=Image.open(io.BytesIO(zipfile.ZipFile(Path.home()/"Downloads/Guion_audiovisual_Matrix_CIIP_LATAM.docx").read("word/media/image2.jpg"))).convert("RGB")
for n,(x,y) in {"wazuh":(269,571),"kali":(312,571),"nmap":(398,571),"burp":(354,615)}.items():
    fly.crop((x,y,x+38,y+37)).resize((304,296),Image.LANCZOS).save(P/f"assets/logos/{n}.png")
T=[0,3.80,8.50,11.90,15.75,21.00,25.75,33.90,39.80]
for i in [int(x)-1 for x in sys.argv[1:]] or range(8):
    src=P/f"assets/flow/s{i+1}.mp4"
    if not src.exists(): continue
    d=T[i+1]-T[i]+0.25
    base=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(src)]))
    fit="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920"
    if i==6: base=1.5; fit="trim=0:1.5,setpts=PTS-STARTPTS,"+fit  # solo el inicio: el acercamiento tapaba la cara con el titulo
    if d/base<=1.45: f=f"[0:v]{fit},setpts={d/base:.4f}*PTS,fps=30[v]"
    else:
        k=d/(2*base); f=f"[0:v]{fit},setpts={k:.4f}*PTS,fps=30,split[a][b];[b]reverse[r];[a][r]concat=n=2[v]"
    subprocess.run(["ffmpeg","-y","-v","error","-i",str(src),"-filter_complex",f,"-map","[v]","-t",f"{d:.2f}","-an","-c:v","libx264","-crf","17","-g","30","-pix_fmt","yuv420p",str(P/f"assets/flow/s{i+1}f.mp4")],check=True)
    print("s",i+1,round(base,2),"->",round(d,2))
if not sys.argv[1:] or "1" in sys.argv[1:]:  # intro v2: plano general, zapatos y cara (la cara debe verse al decir "Neo")
    subprocess.run(["ffmpeg","-y","-v","error","-i",str(P/"assets/flow/s1.mp4"),"-filter_complex","[0:v]scale=1080:1920:flags=lanczos,fps=30,split=3[a][b][c];[a]trim=0:1.1,setpts=(PTS-STARTPTS)*1.45[x];[b]trim=1.1:1.8,setpts=PTS-STARTPTS[y];[c]trim=2.95:4.03,setpts=(PTS-STARTPTS)*1.75[z];[x][y][z]concat=n=3,fps=30[v]","-map","[v]","-t","4.05","-an","-c:v","libx264","-crf","17","-g","30","-pix_fmt","yuv420p",str(P/"assets/flow/s1f.mp4")],check=True)
