"""Voz gratuita de Edge (Dalia, México) por frases -> audio/tomaedge.mp3 + .json, con el mismo formato que montar_voz.py."""
import asyncio, json, subprocess, sys
from pathlib import Path
import edge_tts
A = Path(__file__).resolve().parent
F = [("¡Esta Navidad!", "+0%", "+14Hz"), ("celebramos tus logros,", "+0%", "+10Hz"), ("tus sueños, y cada paso que diste hacia tu futuro.", "+4%", "+8Hz"),
     ("¡Gracias por crecer junto a nosotros!", "+0%", "+10Hz"), ("¡Feliz Navidad, de toda nuestra familia a la tuya!", "+4%", "+14Hz")]
async def una(k, t, v, p):
    c = edge_tts.Communicate(t, "es-MX-DaliaNeural", rate=v, pitch=p, boundary="WordBoundary"); w = []; f = A / f'_e{k}.mp3'
    with f.open('wb') as o:
        async for x in c.stream():
            if x['type'] == 'audio': o.write(x['data'])
            elif x['type'] == 'WordBoundary': w.append({'text': x['text'], 'start': x['offset']/1e7, 'end': (x['offset']+x['duration'])/1e7})
    return f, w
async def todas(): return await asyncio.gather(*[una(k, *f) for k, f in enumerate(F)])
R = asyncio.run(todas()); W, t0 = [], 0.
for (f, w), (t, *_ ) in zip(R, F):
    d = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(f)], capture_output=True, text=True).stdout)
    toks = t.split(); assert len(toks) == len(w), (toks, w)
    W += [{'text': a, 'start': round(b['start']+t0, 3), 'end': round(b['end']+t0, 3)} for a, b in zip(toks, w)]; t0 += d; print(t, f'{w[-1]["end"]-w[0]["start"]:.2f} s')
subprocess.run(['ffmpeg','-v','error','-y',*sum([['-i', str(f)] for f, _ in R], []),'-filter_complex',''.join(f'[{k}:a]' for k in range(5))+'concat=n=5:v=0:a=1','-b:a','192k',str(A/'tomaedge.mp3')], check=True)
for f, _ in R: f.unlink()
(A/'tomaedge.json').write_text(json.dumps(W, ensure_ascii=False, indent=1), encoding='utf-8')
