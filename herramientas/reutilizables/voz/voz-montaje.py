"""Voz de Kate: recorta silencios largos (conserva los dramáticos), acelera un poco -> assets/voz-montada.wav y assets/tiempos.js"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d
AQ = Path(__file__).parent / 'assets'; SR = 48000; TEMPO = 1.09; COLA = 3.2
CFG = json.loads((Path(__file__).parent / 'pausas.json').read_text(encoding='utf-8'))  # {"palabra_indice": pausa después}
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(AQ / 'voz/kate-corregida.wav'), '-ac', '1', '-ar', str(SR), '-af', f'highpass=f=75', str(AQ / 'voz/_k.wav')], check=True)
_, x = wavfile.read(AQ / 'voz/_k.wav'); x = x / 32768; P = json.loads((AQ / 'voz/kate.json').read_text(encoding='utf-8'))
e = np.sqrt(np.maximum(uniform_filter1d(x ** 2, int(.02 * SR)), 0)); on = e > .012 * np.max(e) * 1.6
i = np.flatnonzero(on); saltos = np.flatnonzero(np.diff(i) > .2 * SR)
tr = []; a = max(0, i[0] - int(.03 * SR))
for s in saltos: tr.append((a, i[s] + int(.05 * SR))); a = i[s + 1] - int(.03 * SR)
tr.append((a, min(len(x), i[-1] + int(.12 * SR))))
sal, mapa, pos = [], [], .08 * SR; sal.append(np.zeros(int(pos)))
for n, (a, b) in enumerate(tr):
    y = x[a:b].copy(); f = int(.006 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); mapa.append((a / SR, b / SR, pos / SR)); sal.append(y); pos += len(y)
    if n < len(tr) - 1:
        k = max([j for j, w in enumerate(P) if w['start'] < b / SR] or [0]); fin = P[k]['text'][-1] in '.?!:'
        g = CFG.get(str(k), .2 if fin else .1) * TEMPO; g = int(min(g, max(.1, 9)) * SR); sal.append(np.zeros(g)); pos += g
wavfile.write(AQ / 'voz/_j.wav', SR, (np.concatenate(sal) * 32767).astype(np.int16))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(AQ / 'voz/_j.wav'), '-af', f'atempo={TEMPO}', '-ar', str(SR), str(AQ / 'voz-montada.wav')], check=True)
def m(t):
    for a, b, p in mapa:
        if t < a: return p / TEMPO
        if t <= b: return (p + t - a) / TEMPO
    return (mapa[-1][2] + mapa[-1][1] - mapa[-1][0]) / TEMPO
W = [[w['text'], round(m(w['start']), 2), round(m(w['end']), 2)] for w in P]
_, z = wavfile.read(AQ / 'voz-montada.wav'); z = z / 32768; en = np.sqrt(np.maximum(uniform_filter1d(z ** 2, int(.05 * SR)), 0)); en = np.clip(en / np.percentile(en[en > .01], 88), 0, 1); en[en < .12] = 0
B = [round(float(en[min(len(en) - 1, int(k * SR / 60))]), 2) for k in range(int(len(z) / SR * 60))]; D = round((len(z) / SR + COLA) * 30) / 30
(AQ / 'tiempos.js').write_text(f'export const D={D:.3f},W={json.dumps(W, ensure_ascii=False)},BOCA={json.dumps(B)};\n', encoding='utf-8')
for f in ('_k.wav', '_j.wav'): (AQ / 'voz' / f).unlink()
print('D', round(D, 2)); print(' '.join(f'{i}:{w[0]}@{w[1]}' for i, w in enumerate(W)))
