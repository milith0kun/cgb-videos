"""Desde la raíz de VideosCGB. Los intervalos son [inicio, fin) a 30 fps."""
from pathlib import Path
import subprocess as sp
import json,shutil,sys,os
P=Path(__file__).resolve().parent
R=P.parents[1]
src=Path(os.environ.get('TOMAS_CIIP',R.parents[1]/'Downloads'))
# altura del foco en cuadro de destino calculada para preservar las manos al hablar
plan={
 'principal':[(122819,63,117,1.26,.510,320),(122819,117,228,1.42,.522,322),
              (122819,228,285,1.15,.553,331),(122819,340,527,1.25,.54,325),
              (122819,527,574,1.40,.529,330),(122819,574,664,1.28,.533,323),
              (122819,664,718,1.16,.539,328)],
 'corto':[(122631,340,414,1.28,.548,316),(122631,414,543,1.18,.54,335),
          (122631,225,275,1.37,.454,323),(122819,664,726,1.16,.539,328)]}
def editar(nombre,plan):
    d=P/nombre
    a=d/'assets'
    a.mkdir(exist_ok=True,parents=True)
    for f in ('cgb/cgb-horizontal-color.png','ciip/ciip-horizontal-color.png','cgb/cgb-horizontal-blanco.png','ciip/ciip-horizontal-cian-blanco.png'):
        shutil.copyfile(R/'marca/logos'/f,a/Path(f).name)
    for f in ['marca/software/python.svg','marca/software/tradingview.svg','marca/fuentes/Montserrat-Variable.ttf','videos/2026-11-07-meta-trading-v3/assets/gsap.min.js']:
        shutil.copyfile(R/f,a/Path(f).name)
    (d/'plan.json').write_text(json.dumps(plan,indent=1))
    partes=[]
    for i,(ident,start,end,zoom,centro,coronilla) in enumerate(plan):
        inp=src/f'VID_20261216_{ident}.mp4'
        width=round(2160/zoom/18)*18
        height=width//9*16
        x=round((2160*centro-width/2)/2)*2
        y=round((3840*(.198 if ident==122631 else .194)-coronilla*height/1920)/2)*2
        out=d/f'toma-{i}.mp4'
        partes.append(f"file '{out.name}'\n")
        if out.exists() and 'force' not in sys.argv:continue
        # Los móviles graban con frecuencia variable y metadatos de rotación.
        graph=f'fps=30:start_time=0,crop={width}:{height}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1,colorbalance=bs=.004:bm=.028:bh=.048:rh=-.010:rm=-.009,eq=brightness=.018:gamma=1.048:saturation=1.025:contrast=1.044,format=yuv420p'
        print(nombre,i,start,end,flush=True)
        sp.run(['ffmpeg','-v','error','-y','-threads','5','-ss',str(start/30),'-i',str(inp),'-vf',graph,'-filter_threads','4','-frames:v',str(end-start),'-an','-c:v','libx264','-preset','veryfast','-crf','13','-threads','5','-bf','0','-g','15','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-video_track_timescale','30000',str(out)],check=True)
    (d/'cortes.txt').write_text(''.join(partes))
    sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(d/'cortes.txt'),'-c','copy','-movflags','faststart',str(a/'toma.mp4')],check=True)
    sp.run(['ffmpeg','-v','error','-y','-i',str(a/'toma.mp4'),'-vf',f'fps={18/(sum(y-x for _,x,y,*_ in plan)/30)},scale=198:352,tile=6x3:padding=2','-frames:v','1','-q:v','2',str(P/'revision'/f'{nombre}-base.jpg')],check=True)
for k,v in plan.items():
    if not set(sys.argv).intersection(plan) or k in sys.argv: editar(k,v)
