"""Dos montajes a 30 fps. Genera WAV estéreo, MP3 de control y reporte de sonoridad.
Ejecutar desde la raíz con .venv/Scripts/python.exe videos/2026-12-16-cuatro-tomas/sonido/mezclar.py
"""
from pathlib import Path
import sys, json, subprocess as sp, re
from functools import lru_cache
import numpy as np
from scipy.signal import butter, sosfiltfilt, lfilter
from scipy.ndimage import uniform_filter1d, maximum_filter1d
from scipy.io.wavfile import write

HERE=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(HERE.parents[2]/'kits/explicativos/musica'))
import biblioteca as kit
S=kit.SR
assert S==48000
EDL={
    'principal': [(122819,63,285),(122819,340,718)],
    'corto': [(122631,340,543),(122631,225,275),(122819,664,726)]
}

def db(x):
    return 10**(x/20)
def target(x,l):
    return x*db(l-kit.lufs(x))
def fade(x,a,b):
    y=x.copy()
    i,j=round(a*S),round(b*S)
    y[...,:i]*=np.sin(np.linspace(0,np.pi/2,i))**2
    y[...,-j:]*=np.cos(np.linspace(0,np.pi/2,j))**2
    return y
def peak_eq(x,f,q,g):
    a=db(g/2)
    w=2*np.pi*f/S
    alpha=np.sin(w)/(2*q)
    mid=-2*np.cos(w)
    return lfilter([1+alpha*a,mid,1-alpha*a],[1+alpha/a,mid,1-alpha/a],x)

@lru_cache(None)
def voice(i):
    file=Path('C:/Users/User/Downloads')/f'VID_20261216_{i}.mp4'
    start=float(sp.check_output(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=start_time','-of','csv=p=0',file]))
    raw=sp.check_output(['ffmpeg','-v','error','-i',file,'-t','25','-vn','-af','pan=mono|c0=c0','-ar','48000','-f','f32le','-'])
    # Sólo L recibe señal en estos dos originales. Se sitúa esa señal al centro de la mezcla.
    x=np.pad(np.frombuffer(raw,'<f4').astype(float),(round(start*S),0))
    x=sosfiltfilt(butter(3,94,'highpass',fs=S,output='sos'),x)
    x=peak_eq(x,615,0.82,-2.8)
    x=peak_eq(x,3800,0.67,3.6)
    x=peak_eq(x,8950,0.67,2.7)
    # Expansión suave en pausas y nivelación sin alterar el tiempo.
    rms=np.sqrt(np.maximum(uniform_filter1d(x*x,round(.024*S)),1.e-13))
    envelope=maximum_filter1d(rms,round(.050*S))
    damp=np.interp(20*np.log10(envelope),[-55,-44,-38,-30],[-18,-10,-4,0])
    x*=db(uniform_filter1d(damp,round(.025*S)))
    rms=np.sqrt(np.maximum(uniform_filter1d(x*x,round(.18*S)),1.e-13))
    level=np.clip((20*np.log10(rms)+14)*-.54,-5,3.4)
    x*=db(uniform_filter1d(level,round(.065*S)))
    return x

def segment(i,a,b):
    x=voice(i)[a*1600:b*1600]
    return target(fade(x,.016,.062),-17.5)

def score(name,n):
    # Partitura original con instrumentos y transiciones del kit Viegas (kits/explicativos/LICENCIAS.md).
    music=np.zeros((2,n))
    fx=music.copy()
    def put(bus,t,x,g,p=0):
        i=round(t*S)
        j=min(n-i,len(x))
        if j<=0: return
        bus[:,i:i+j]+=x[:j]*g*np.sqrt(np.array([[1-p],[1+p]]))
    def accent(t,id,vol):
        x=kit.sfx_audio(id)
        put(fx,t,x,db(vol)/np.max(abs(x)))
    ismain=name=='principal'
    beat=7.4/14 if ismain else (203/30)/12
    # Progresión con resoluciones colocadas en los acentos del texto.
    chords=[(29,[57,60,64,67]), (33,[55,60,64,69]), (31,[55,59,62,69]), (36,[55,60,64,67])]
    bars=([(0,4,0),(4,4,1),(8,4,2),(12,2,3),(14,4,0),(18,4,1),(22,4,2),(26,4,0),(30,4,2),(34,2,3)] if ismain
          else [(0,4,0),(4,4,1),(8,4,2),(12,3,0),(15,2,3)])
    for idx,(start,count,k) in enumerate(bars):
        t=start*beat
        final=idx==len(bars)-1
        bass,notes=chords[k]
        for j,pitch in enumerate(notes):
            pan=[-.38,.35,-.63,.55][j]
            put(music,t+.012*j,kit.nota('pad_warm',pitch,(count-.35)*beat),.42,pan)
            put(music,t+.008*j,kit.nota('epiano',pitch,.30),.36,pan)
        for ts,pitch,vol,pan in [(0,2,.67,.27),(.75,3,.43,-.43),(1.5,1,.54,.33),(2.5,2,.58,-.3),(3.25,0,.36,.57)]:
            if ts>=count: continue
            put(music,t+ts*beat,kit.nota('synth_pluck',notes[pitch]+12,.17),vol,pan)
            put(music,t+(ts+.375)*beat,kit.nota('synth_pluck',notes[pitch]+12,.12),vol*.185,-pan)
        for j in range(count):
            t0=(start+j)*beat
            if j==0 or (j==2 and count==4):
                kick=kit.bateria('kick_house')
                put(music,t0,fade(kick,.001,.19),.56)
            elif j%2==1 and not final:
                put(music,t0+.008,kit.bateria('clap'),.36,-.08)
                put(music,t0+.012,kit.bateria('rim'),.24,.27)
            if final and j==1: continue
            if j%2==0 or count==4:
                put(music,t0+.095,kit.nota('bass_sub',bass,.50*beat),.44)
                put(music,t0+.098,kit.nota('bass_saw',bass+12,.43*beat),.18,-.07)
            if j%2 and count==4:
                put(music,t0+.505*beat,kit.nota('bass_sub',bass,.28*beat),.33)
            if (j==count-1 and count!=4) or final: continue
            put(music,t0+.5*beat,kit.bateria('hat'),.39,.36)
            put(music,t0+.52*beat,kit.bateria('shaker'),.50,-.38)
            if j%2: put(music,t0+.775*beat,kit.bateria('hat'),.17,-.48)
    accent(0,'swoosh-texto-1',-23)
    if ismain:
        accent(5.42,'swish-arriba',-25)
        accent(7.20,'whoosh-corto-2',-23)
        accent(14.98,'click-suave',-25)
    else:
        accent(6.60,'whoosh-corto-2',-23)
    accent(18.12 if ismain else 8.28,'swoosh-texto-2',-23)
    end=19.06 if ismain else 9.41
    for j,note in enumerate([72,79,84]):
        put(music,end+.081*j,kit.nota('vibes',note,.20),.48,(-.26,0,.26)[j])
    put(music,end,kit.bateria('kick_soft'),.57)
    put(music,end,kit.nota('bass_sub',36,.42),.48)
    music=peak_eq(music,2900,0.88,-1.7)
    music=target(music,-27.7)
    music*=db(np.interp(np.arange(n)/S,[0,.22,end-.1,end+.08,n/S],[2,0,0,4.4,4.4]))
    return fade(music,.004,.44)+fade(fx,.002,.25)

def mix(name):
    v=np.concatenate([segment(*s) for s in EDL[name]])
    bed=score(name,len(v))
    stereo=np.tile(v,(2,1))
    combined=stereo+bed
    master=kit.limita(target(combined,-14),-1.9)
    master=kit.limita(target(master,-14),-1.9)
    file=HERE/(name+'.wav')
    write(file,S,master.T.astype('<f4'))
    sp.run(['ffmpeg','-v','error','-y','-i',file,'-ar','24000','-ac','1','-b:a','72k',HERE/(name+'.mp3')],check=True)
    r=sp.run(['ffmpeg','-hide_banner','-i',file,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf8',errors='replace')
    stats=dict(samples=len(v),seconds=len(v)/S,voice_minus_music_dB=round(kit.lufs(stereo)-kit.lufs(bed),2),
               LUFS=float(re.findall(r'I:\s+([-\d.]+) LUFS',r.stderr)[-1]),dBTP=float(re.findall(r'Peak:\s+([-\d.]+) dBFS',r.stderr)[-1]))
    print(name,stats,flush=True)
    return stats

if __name__=='__main__':
    stats={name: mix(name) for name in EDL}
    (HERE/'niveles.json').write_text(json.dumps(stats,indent=2),encoding='utf8')
