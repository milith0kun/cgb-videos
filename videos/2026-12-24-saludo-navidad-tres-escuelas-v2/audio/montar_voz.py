"""Genera la voz (Angélica, eleven_v3), la reparte por frases en los tiempos de las escenas y rehace la música atenuada.

    .venv/Scripts/python videos/<id>/audio/montar_voz.py generar 1   -> gasta ~200 caracteres de ElevenLabs
    .venv/Scripts/python videos/<id>/audio/montar_voz.py montar 1
"""
import json, os, subprocess, sys
from pathlib import Path
P = Path(__file__).resolve().parent.parent; R = P.parent.parent
sys.path.insert(0, str(R / 'herramientas')); os.environ['ELEVENLABS_MODEL'] = 'eleven_v3'
import voz as V
V.cargar_env()
accion, n = sys.argv[1], sys.argv[2]
mp3, js = P / f'audio/toma{n}.mp3', P / f'audio/toma{n}.json'
# (número de palabras, inicio de la escena, límite)
FRASES = [(2, .35, 1.95), (3, 2.05, 4.8), (10, 4.95, 7.95), (6, 8.0, 10.85), (9, 10.98, 14.3)]
if accion == 'generar':
    if mp3.exists(): sys.exit('Esa toma ya existe')
    js.write_text(json.dumps(V.motor_elevenlabs((P/'guion/voz.txt').read_text(encoding='utf-8'), 'twZzvyYIl5ntDHC1Vatv', mp3, V.cargar_pronunciacion()), ensure_ascii=False, indent=1), encoding='utf-8')
else:
    W = json.loads(js.read_text(encoding='utf-8')); assert len(W) == sum(f[0] for f in FRASES), len(W)
    i, filtros, trans = 0, [], []
    for k, (c, ini, lim) in enumerate(FRASES):
        ws = W[i:i+c]; ant = W[i-1]['end'] if i else 0; sig = W[i+c]['start'] if i+c < len(W) else ws[-1]['end'] + .4
        a = max(ws[0]['start'] - .06, (ant + ws[0]['start'])/2); b = min(ws[-1]['end'] + .22, (ws[-1]['end'] + sig)/2)
        v = max(1, (ws[-1]['end'] - ws[0]['start'])/(lim - ini)); d = b - a
        print(' '.join(w['text'] for w in ws), f'· {d:.2f} s · ritmo x{v:.2f}', '<-- MUY RAPIDO' if v > 1.12 else '')
        filtros.append(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d-.05:.3f}:d=0.05,atempo={v:.4f},adelay={round((ini-(ws[0]["start"]-a)/v)*1000)}:all=1[f{k}]')
        trans += [{'text': w['text'], 'start': round(ini+(w['start']-ws[0]['start'])/v, 3), 'end': round(ini+(w['end']-ws[0]['start'])/v, 3)} for w in ws]
        i += c
    fc = ';'.join(filtros) + ';' + ''.join(f'[f{k}]' for k in range(5)) + 'amix=5:normalize=0,highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-16:TP=-1.5,aresample=48000,apad=whole_dur=14.5[o]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(mp3),'-filter_complex',fc,'-map','[o]','-t','14.5','-b:a','256k',str(P/'assets/voz.mp3')], check=True)
    (P/'assets/transcript.json').write_text(json.dumps(trans, ensure_ascii=False, indent=1), encoding='utf-8')
    try: V.verificar_con_nova3(P/'assets/voz.mp3')
    except Exception as e: print('AVISO: Nova-3 no disponible:', type(e).__name__)
    subprocess.run([sys.executable, str(P/'audio/partitura.py'), str(P/'assets/voz.mp3')], check=True)
    import re; h = re.sub(r'(PALABRAS:INICIO \*/).*?(/\* PALABRAS:FIN)', lambda m: m[1] + json.dumps(trans, ensure_ascii=False) + m[2], (P/'index.html').read_text(encoding='utf-8'), flags=re.S)
    (P/'index.html').write_text(h.replace('<!-- VOZ -->', '<audio id="voz" class="clip" src="assets/voz.mp3" data-start="0" data-duration="14.5" data-track-index="3" data-volume="1"></audio>'), encoding='utf-8', newline='\n')
