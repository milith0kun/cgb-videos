"""Comprueba y empaqueta dos MP4 con la mezcla maestra de 48 kHz."""
import sys,json,subprocess as sp,re,os
from pathlib import Path
from PIL import Image
import numpy as np
from scipy.signal import correlate,correlation_lags
P=Path(__file__).resolve().parent
RV=P/'revision'
OUT=P.parents[1]/'entregas'/P.name
settings={'principal':('01-CIIP-Bolsa-y-trading-20s',600,[0,25,57,102,124,168,225,275,293,316,353,391,417,456,487,520,569,599]),
          'corto':('02-CIIP-Trading-desde-cero-10s5',315,[0,13,29,52,72,84,98,124,139,162,186,202,216,234,254,272,290,314])}
def info(file):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration,size:stream=codec_type,codec_name,width,height,avg_frame_rate,duration,sample_rate,nb_frames,pix_fmt,channels,start_time','-of','json',file]))
def pcm(file):
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',file,'-vn','-ac','1','-ar','16000','-f','f32le','-']),np.float32)
def preparar(n):
    filename,fcount,times=settings[n]
    folder=P/n
    vid=folder/'renders'/f'{n}-final.mp4'
    if len(sys.argv)>2:vid=P/sys.argv[2]
    dst=OUT/f'{filename}.mp4'
    wav=P/'sonido'/f'{n}.wav'
    if not dst.exists():
        # Reemplazar el audio AAC recodificado por una sola codificación de la mezcla original.
        sp.run(['ffmpeg','-v','error','-n','-i',vid,'-i',wav,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-ar','48000','-b:a','256k','-movflags','+faststart','-metadata','title=Bolsa de valores y trading · CIIP LATAM','-metadata','artist=CGB Academy','-metadata:s:a:0','language=spa',dst],check=True)
    meta=info(dst)
    video,sound=meta['streams']
    assert video['width']==1080 and video['height']==1920 and video['avg_frame_rate']=='30/1'
    assert int(video['nb_frames'])==fcount and sound['channels']==2 and int(sound['sample_rate'])==48000,meta
    assert abs(float(sound['duration'])-fcount/30)<.04,meta
    print(json.dumps(meta),flush=True)
    a=pcm(dst)
    b=pcm(wav)
    corr=correlate(a,b,mode='full',method='fft')
    offset=correlation_lags(len(a),len(b))[np.argmax(corr)]
    meta['audio_lag_seconds']=offset/16000
    assert abs(offset)<160
    keyframes=set(times)
    labels=['apertura','oferta' if n=='principal' else 'herramientas','cierre']
    special=dict(zip([0,484 if n=='principal' else 187,fcount-1],labels))
    keyframes.update(special)
    keyframes.add(384 if n=='principal' else 189)
    p=sp.Popen(['ffmpeg','-hide_banner','-loglevel','error','-xerror','-i',dst,'-an','-vf','scale=270:480:flags=bicubic','-pix_fmt','rgb24','-f','rawvideo','pipe:1'],stdout=sp.PIPE)
    sheet=Image.new('RGB',(6*226,3*400),'#092a60')
    prev=None
    delta=[]
    first=Image.new('RGB',(8*163,3*290),'#092a60')
    minstd=200
    for index in range(fcount):
        raw=p.stdout.read(270*480*3)
        assert len(raw)==270*480*3
        frame=Image.frombytes('RGB',(270,480),raw)
        if index in times:
            j=times.index(index)
            sheet.paste(frame.resize((224,398)),(226*(j%6),400*(j//6)))
        if index<48 and index%2==0:
            j=index//2
            first.paste(frame.resize((162,288)),(163*(j%8),290*(j//8)))
        roi=np.array(frame.crop((80,76,190,185)).convert('L'),dtype=float)
        minstd=min(minstd,float(roi.std()))
        if prev is not None:delta.append(float(abs(roi-prev).mean()))
        prev=roi
    assert p.wait()==0
    sheet.save(RV/f'{n}-final.jpg',quality=94)
    first.save(RV/f'{n}-inicio.jpg',quality=90)
    meta['decodificados']=fcount
    meta['sin_variacion_de_rostro']= [i+1 for i,z in enumerate(delta) if z<.22 and not ((279<=i<=421) if n=='principal' else (75<=i<=208))]
    meta['variacion_minima']=minstd
    for i,key in list(special.items())+[(384 if n=='principal' else 189,'lista')]:
        sp.run(['ffmpeg','-v','error','-y','-ss',str(i/30),'-i',dst,'-frames:v','1','-q:v','1',RV/f'{n}-{key}.jpg'],check=True)
    r=sp.run(['ffmpeg','-hide_banner','-i',dst,'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf8',errors='replace',check=True)
    meta['lufs']=float(re.findall(r'I:\s+([-\d.]+) LUFS',r.stderr)[-1])
    meta['peak_dbtp']=float(re.findall(r'Peak:\s+([-\d.]+) dBFS',r.stderr)[-1])
    meta['primer_plano_con_audio']=round(len(a)/16000,3)
    print({k:v for k,v in meta.items() if k not in ('streams','format')})
    (RV/f'{n}-control.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False),encoding='utf8')
    sp.run(['ffmpeg','-y','-v','error','-i',dst,'-vn','-ac','1','-ar','24000','-b:a','64k',RV/f'{n}-final.mp3'],check=True)
if __name__=='__main__':
    preparar(sys.argv[1])
