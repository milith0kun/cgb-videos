"""Voz de Angélica (eleven_v3) repartida por escenas, mezcla con la música atenuada y MP4 v2.
    .venv/Scripts/python videos/2026-12-24-navidad-familia-cgb/audio/voz.py          (genera una sola vez: ~270 caracteres)
Si la toma ya existe no vuelve a gastar. No sobrescribe un v2 existente."""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy import signal
P=Path(__file__).resolve().parent.parent; R=P.parent.parent; S=48000; DUR=26.25
sys.path.insert(0,str(R/'herramientas')); sys.stdout.reconfigure(encoding='utf-8'); import voz as V
V.cargar_env(); os.environ['ELEVENLABS_MODEL']='eleven_v3'
mp3,js=P/'audio/toma1.mp3',P/'audio/toma1.json'
# palabras, inicio, límite (tiempos de las escenas en 3d/film.js)
FR=[(4,.1,1.75),(4,1.85,3.45),(4,3.75,6.7),(4,7.15,9.4),(5,9.8,12.0),(6,12.42,14.65),(4,15.1,17.35),(2,17.72,19.15),(2,19.35,20.55),(5,20.65,24.2)]
def main():
    if not mp3.exists(): js.write_text(json.dumps(V.motor_elevenlabs((P/'guion/voz.txt').read_text(encoding='utf-8'),'twZzvyYIl5ntDHC1Vatv',mp3,V.cargar_pronunciacion()),ensure_ascii=False,indent=1),encoding='utf-8')
    W=json.loads(js.read_text(encoding='utf-8')); assert len(W)==sum(f[0] for f in FR),(len(W),[w['text'] for w in W])
    voz=np.zeros(round(S*DUR)); i=0; tr=[]
    for c,ini,lim in FR:
        w=W[i:i+c]; ant=W[i-1]['end'] if i else 0; sig=W[i+c]['start'] if i+c<len(W) else w[-1]['end']+.4
        a=max(w[0]['start']-.06,(ant+w[0]['start'])/2); b=min(w[-1]['end']+.22,(w[-1]['end']+sig)/2); v=max(1,(w[-1]['end']-w[0]['start'])/(lim-ini))
        print(' '.join(x['text'] for x in w),f'{w[-1]["end"]-w[0]["start"]:.2f}s x{v:.2f}','<-- MUY RAPIDO' if v>1.12 else '')
        d=(b-a)/v; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(mp3),'-af',f'atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,atempo={v:.4f},afade=t=in:d=0.02,afade=t=out:st={max(0,d-.05):.3f}:d=0.05','-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4')
        o=max(0,round((ini-(w[0]['start']-a)/v)*S)); x=x[:len(voz)-o]; voz[o:o+len(x)]+=x
        tr+=[{'text':q['text'],'start':round(ini+(q['start']-w[0]['start'])/v,3),'end':round(ini+(q['end']-w[0]['start'])/v,3)} for q in w]; i+=c
    voz=signal.sosfilt(signal.butter(2,75,'highpass',fs=S,output='sos'),voz); e=np.sqrt(signal.fftconvolve(voz**2,np.ones(4800)/4800,'same').clip(0)); act=(e>.15*e.max()).astype(float)
    voz*=.16/np.sqrt((voz[act>0]**2).mean()); voz=np.tanh(voz*1.1)/1.1
    h=signal.windows.hann(round(.4*S)); du=signal.fftconvolve(np.minimum(1,signal.fftconvolve(act,np.ones(round(.25*S)),'same')),h/h.sum(),'same').clip(0,1)
    m=wavfile.read(P/'audio/mezcla.wav')[1]/32768*(1-.68*du)[:,None]; r=lambda x:20*np.log10(np.sqrt((x[act>0]**2).mean())); print(f'voz {r(voz):.1f} dB · música bajo la voz {r(m):.1f} dB')
    y=m*.8+voz[:,None]; y*=min(1,.89/np.abs(y).max()); wavfile.write(P/'audio/mezcla-voz.wav',S,(y*32767).astype('<i2')); (P/'audio/transcript.json').write_text(json.dumps(tr,ensure_ascii=False,indent=1),encoding='utf-8')
    sal=P/'renders/2026-12-24-navidad-familia-cgb-v2-voz.mp4'
    if sal.exists(): sys.exit('Ya existe el v2')
    subprocess.run(['ffmpeg','-v','error','-n','-i',str(P/'renders/2026-12-24-navidad-familia-cgb.mp4'),'-i',str(P/'audio/mezcla-voz.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',str(sal)],check=True)
    subprocess.run([sys.executable,str(R/'herramientas/master.py'),str(sal)],check=True)
    try: V.verificar_con_nova3(mp3)
    except Exception as x: print('Nova-3 no disponible:',type(x).__name__)
main()
