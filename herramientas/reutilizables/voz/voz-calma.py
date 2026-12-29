"""v3: parte de la voz ya montada de la v2, añade respiros en la puntuación y baja el ritmo de forma uniforme (rubberband, mismo tono)."""
import json, subprocess
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d
A = Path(__file__).parent / 'assets'; SR = 48000; TEMPO = .92; COLA = 1.9
# segundos finales de silencio tras la palabra i
PAUSAS = {11: .6, 16: .28, 24: .7, 31: .32, 36: .26, 39: .62, 43: .24, 44: .22, 46: .3, 48: .65, 53: .42, 57: .3, 61: .36, 66: .65, 68: .28, 81: .65, 90: .3, 94: 1.1, 97: .34}
_, x = wavfile.read(A / 'voz/v2-montada.wav'); x = x / 32768; P = json.loads((A / 'voz/v2.transcript.json').read_text(encoding='utf-8'))
e = uniform_filter1d(np.abs(x), int(.012 * SR)); bajo = e < .03 * np.percentile(e, 98)
sal, mapa, pos, corr = [], [], 0, 0.
for i, g in PAUSAS.items():
    g *= TEMPO; a, b = int((P[i]['end'] - .08) * SR), int((P[i + 1]['start'] + .12) * SR); z = np.flatnonzero(np.diff(np.concatenate([[0], bajo[a:b], [0]])))
    r = max(zip(z[::2], z[1::2]), key=lambda q: q[1] - q[0], default=(0, 0)); s, f = a + r[0], a + r[1]; hay = (f - s) / SR
    if hay < .018: print('SIN HUECO', P[i]['text']); continue
    print(P[i]['text'], '%.2f->%.2f' % (hay, g), end=' · ')
    if g <= hay: continue
    c = (s + f) // 2; y = x[pos:c].copy(); n = min(int(.006 * SR), (f - s) // 2); y[-n:] *= np.linspace(1, 0, n)
    if pos: y[:n0] *= np.linspace(0, 1, n0)
    n0 = n; h = int(g * SR) - (f - s); mapa.append((pos / SR, corr)); sal += [y, np.zeros(h)]; corr += h / SR; pos = c
y = x[pos:].copy(); y[:n0] *= np.linspace(0, 1, n0); mapa.append((pos / SR, corr)); z = np.concatenate(sal + [y]); wavfile.write(A / 'voz/_p.wav', SR, (z * 32767).astype(np.int16))
# «estudia en GEOMINA LATAM» va más despacio para que la marca se entienda; empieza y termina en silencio
T2 = .88; largo = len(z) / SR; m0 = lambda t: t + [c for p, c in mapa if t >= p - .045][-1]
c1, c2 = m0(P[91]['start']) - .1, m0(P[95]['start']) - .35; tramos = [(0, c1, TEMPO), (c1, c2, T2), (c2, largo, TEMPO)]; q = []; ini = []; ac = 0
for a, b, tm in tramos:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(A / 'voz/_p.wav'), '-af', f'atrim={a}:{b},asetpts=PTS-STARTPTS,rubberband=tempo={tm}:formant=preserved:pitchq=quality', '-ar', str(SR), '-ac', '1', '-c:a', 'pcm_s16le', str(A / 'voz/_t.wav')], check=True)
    y = wavfile.read(A / 'voz/_t.wav')[1] / 32768; n = int((b - a) / tm * SR); y = np.pad(y[:n], (0, max(0, n - len(y)))); k = int(.006 * SR); print('borde %.4f %.4f' % (np.abs(y[:k]).max(), np.abs(y[-k:]).max())); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); q.append(y); ini.append(ac); ac += (b - a) / tm
q = np.concatenate(q); wavfile.write(A / 'voz-montada.wav', SR, (np.clip(q, -1, 1) * 32767).astype(np.int16)); [(A / f'voz/{f}').unlink() for f in ('_p.wav', '_t.wav')]
def m(t):
    t = m0(t); k = 2 if t >= c2 else 1 if t >= c1 else 0; return ini[k] + (t - tramos[k][0]) / tramos[k][2]
W = [[w['text'], round(m(w['start']), 3), round(m(w['end']), 3)] for w in P]
W[12][1] = W[13][1] - .22  # la «Y» suena tras la pausa
for k in range(100): W[k][2] = min(W[k][2], W[k + 1][1])
en = np.sqrt(np.maximum(uniform_filter1d(q ** 2, int(.045 * SR)), 0)); en = np.clip(en / np.percentile(en[en > .01], 88), 0, 1); en[en < .12] = 0
D = round((W[-1][2] + COLA) * 30) / 30; B = [round(float(en[min(len(en) - 1, int(k * SR / 60))]), 2) for k in range(int(len(q) / SR * 60))]
(A / 'tiempos.js').write_text(f'export const D={D:.3f},W={json.dumps(W, ensure_ascii=False)},BOCA={json.dumps(B)};\n', encoding='utf-8')
(A / 'transcript.json').write_text(json.dumps([{'id': f'w{i}', 'text': a, 'start': b, 'end': c} for i, (a, b, c) in enumerate(W)], ensure_ascii=False, indent=1), encoding='utf-8')
h = Path(__file__).parent / 'index.html'; import re; h.write_text(re.sub(r'data-duration="[\d.]+"', f'data-duration="{D:.3f}"', h.read_text(encoding='utf-8')), encoding='utf-8')
print('D %.3f' % D); print(' '.join(f'{i}:{w[0]}@{w[1]:.2f}' for i, w in enumerate(W)))
