"""Segunda versión con voz Aura-2 y comprobación Nova-3; conserva la primera."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'herramientas'))
import voz

BASE = Path(__file__).resolve().parent
OUT = ROOT / 'entregas/2026-11-08-intros-cierres-con-voz'
ASSETS = BASE / 'locuciones'
OUT.mkdir(exist_ok=True)
ASSETS.mkdir(exist_ok=True)
voz.cargar_env()


def run(args):
    subprocess.run([str(a) for a in args], check=True)


def duration(path):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries',
        'format=duration', '-of', 'default=nw=1:nk=1', str(path)]))


report = []
for cfg in json.loads((BASE / 'config.json').read_text(encoding='utf-8')):
    ident = cfg['id']
    for kind in ['intro', 'cierre']:
        key = ident + '-' + kind
        text = cfg['nombre'] + '.' if kind == 'intro' else cfg['line'] + ' Conoce nuestros programas.'
        spoken = voz.preparar(text, voz.cargar_pronunciacion())[0]
        spoken = spoken.replace('BIOMEDIC LEARNING', 'Biomédic Lérning')
        spoken = spoken.replace('Geomina', 'Jeomína')
        wav = ASSETS / (key + '.wav')
        transcript = ASSETS / (key + '.nova.json')
        (ASSETS / (key + '.txt')).write_text(text + '\n', encoding='utf-8')
        if not wav.exists():
            voz.deepgram_tts(spoken, 'aura-2-celeste-es', wav)
        if not transcript.exists():
            transcript.write_text(json.dumps(voz.deepgram_stt(wav), ensure_ascii=False, indent=2), encoding='utf-8')
        words = json.loads(transcript.read_text(encoding='utf-8'))
        print(key, ':', ' '.join(w['text'] for w in words), flush=True)
        source = ROOT / 'entregas/2026-11-08-intros-cierres' / (key + '.mp4')
        length = duration(source)
        start = {'ciip': 1.0, 'geomina': 0.45, 'biomedic': 2.65}[ident] if kind == 'intro' else 0.45
        # Quitar únicamente silencio exterior para no acelerar pausas internas.
        begin = max(0, words[0]['start'] - 0.05)
        end = min(duration(wav), words[-1]['end'] + 0.13)
        speed = max(1.0, (end - begin) / (length - start - 0.25))
        if speed > 1.18:
            raise RuntimeError(f'{key}: la voz necesita más espacio ({speed:.2f}); revisar montaje')
        mixed = OUT / (key + '-mezcla.mp4')
        filt = (f'[0:a]volume=0.18[m];[1:a]atrim=start={begin}:end={end},'
                f'asetpts=PTS-STARTPTS,atempo={speed:.6f},'
                f'adelay={round(start*1000)}:all=1,apad[v];'
                '[m][v]amix=inputs=2:duration=first:normalize=0[a]')
        run(['ffmpeg','-v','error','-y','-i',source,'-i',wav,'-filter_complex',filt,
             '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','256k',mixed])
        final = OUT / (key + '.mp4')
        run([sys.executable, ROOT / 'herramientas/master.py', mixed, final])
        # Es un intermedio de esta ejecución, nunca una entrega previa del usuario.
        mixed.unlink()
        report.append(dict(id=ident,tipo=kind,texto=text,hablado=spoken,voz='aura-2-celeste-es',
                           inicio=start,velocidad=speed,duracion=duration(final),nova=words))
    run(['ffmpeg','-v','error','-y','-i',OUT/(ident+'-intro.mp4'),'-i',OUT/(ident+'-cierre.mp4'),
         '-filter_complex','[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]',
         '-map','[v]','-map','[a]','-c:v','libx264','-crf','18','-preset','fast',
         '-c:a','aac','-b:a','256k','-movflags','+faststart',OUT/(ident+'-entrada-y-cierre.mp4')])
(OUT / 'revision-voz.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
