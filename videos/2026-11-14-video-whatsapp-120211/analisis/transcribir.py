from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path.cwd() / 'herramientas'))
import voz
voz.cargar_env()
audio = Path(sys.argv[1])
palabras = voz.deepgram_stt(audio)
out = Path(sys.argv[2])
out.write_text(json.dumps(palabras, ensure_ascii=False, indent=2), encoding='utf-8')
(out.with_suffix('.txt')).write_text(' '.join(w['text'] for w in palabras), encoding='utf-8')
print(f'{len(palabras)} palabras; {palabras[0]["start"]:.2f}–{palabras[-1]["end"]:.2f} s')
print(' '.join(w['text'] for w in palabras))
