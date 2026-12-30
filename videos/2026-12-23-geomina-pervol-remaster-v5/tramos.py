"""Divide el movimiento de cada mano (izq/der de pantalla) en gestos sostenidos y cambios."""
import json
import numpy as np
M = json.load(open('manos.json'))
def crudo(t): return t - (2.2 if t < 24.65 else 2.1 if t < 34.25 else 2.033)
T = np.arange(2.2, 50.3, 1 / 30)
for lado in ('izq', 'der'):
    P = []
    for t in T:
        m = [h['palma'] for h in M[min(int(crudo(t) * 30), len(M) - 1)] if (h['palma'][0] < 540) == (lado == 'izq')]
        P.append(m[0] if m else [np.nan, np.nan])
    P = np.array(P, float)
    ini, ancla, hueco, out = None, None, 0, []
    for i, p in enumerate(P):
        if np.isnan(p[0]):
            hueco += 1
            if ini is not None and hueco > 6:
                out.append((ini, i - hueco, ancla)); ini = None
            continue
        if ini is None:
            ini, ancla = i, p.copy()
        elif np.hypot(*(p - ancla)) > 130:
            out.append((ini, i - 1, ancla)); ini, ancla = i, p.copy()
        else:
            ancla = ancla * .9 + p * .1
        hueco = 0
    if ini is not None:
        out.append((ini, len(T) - 1, ancla))
    print(lado.upper(), '  '.join(f'{T[a]:.2f}-{T[b]:.2f}({c[0]:.0f},{c[1]:.0f})' for a, b, c in out if T[b] - T[a] >= .3))
