"""Quita eco de sala y ruido de una grabación de voz, en local y sin costo.

    .venv/Scripts/python -I herramientas/limpiar-voz.py entrada.mp4|wav salida.wav [--canal 0] [--rt 0.5] [--fuerza 1.0] [--piso .12] [--pausa 15] [--caida 60]

1) repara saturación; 2) WPE: resta la reverberación predecible a partir de los ~250 ms anteriores;
3) supresión de la cola tardía + ruido de fondo por espectro; 4) expansor suave en las pausas.
La salida conserva duración y sincronía. No comprime: comprimir vuelve a subir la cola de la sala.
Si las palabras suenan recortadas: --fuerza .5 --piso .32 --pausa 4 --caida 260 --suelta .35 (ajuste de la canasta académica v4).
"""
import argparse, os, subprocess
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")   # matrices pequeñas: varios hilos lo hacen 20 veces más lento
import numpy as np
from scipy.signal import stft, istft
from scipy.ndimage import gaussian_filter1d, minimum_filter1d, uniform_filter
from scipy.io import wavfile
SR, N, H = 48000, 2048, 512


def leer(f, canal):
    b = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-af', f'pan=mono|c0=c{canal},aresample={SR},adeclip,highpass=f=75', '-f', 'f32le', '-'])
    return np.frombuffer(b, np.float32).astype(np.float64)


def wpe(Y, retardo=3, taps=22, vueltas=3):
    """Y: frecuencia × tiempo. Predicción lineal ponderada por la varianza de la voz limpia."""
    F, T = Y.shape; X = Y.copy()
    for f in range(F):
        y = Y[f]; A = np.zeros((taps, T), complex)
        for k in range(taps): A[k, retardo + k:] = y[:T - retardo - k]
        x = y
        for _ in range(vueltas):
            p = np.convolve(np.abs(x) ** 2, np.ones(3) / 3, 'same'); w = 1 / np.maximum(p, p.max() * 1e-6 + 1e-14)
            R = (A * w) @ A.conj().T; r = (A * w) @ y.conj()
            g = np.linalg.solve(R + np.eye(taps) * (np.trace(R).real / taps * 1e-4 + 1e-14), r); x = y - g.conj() @ A
        X[f] = x
    return X


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('e'); ap.add_argument('s'); ap.add_argument('--canal', type=int, default=0)
    ap.add_argument('--rt', type=float, default=.5); ap.add_argument('--fuerza', type=float, default=1.0)
    ap.add_argument('--piso', type=float, default=.12, help='ganancia mínima por banda; .3-.4 conserva los finales de palabra')
    ap.add_argument('--pausa', type=float, default=15, help='dB máximos que baja el expansor; 0 lo quita'); ap.add_argument('--suelta', type=float, default=0, help='segundos en que la ganancia puede caer 60 dB; .3 suena natural'); ap.add_argument('--caida', type=float, default=60, help='ms de caída del expansor'); o = ap.parse_args()
    x = leer(o.e, o.canal); n = len(x)
    fr, _, Y = stft(x, SR, nperseg=N, noverlap=N - H, window='hann')
    X = wpe(Y); P = np.abs(X) ** 2; Ps = uniform_filter(P, (3, 3)); dt = H / SR
    # cola tardía: energía pasada que decae con el RT de la sala (más corta en agudos)
    rt = o.rt * np.interp(fr, [0, 500, 2000, 6000, 24000], [1.1, 1.05, .9, .7, .5])[:, None]
    cola = np.zeros_like(P); d = np.exp(-13.8 * dt / rt); acum = np.zeros((len(fr), 1)); ret = 4
    for t in range(ret, P.shape[1]):
        acum = d * acum + (1 - d) * P[:, t - ret:t - ret + 1]; cola[:, t:t + 1] = acum * np.exp(-13.8 * ret * dt / rt) / (1 - d) * .22
    suave = gaussian_filter1d(P, 4, axis=1); ruido = np.percentile(suave, 4, axis=1, keepdims=True) * 1.6
    ruido = gaussian_filter1d(ruido, 3, axis=0)
    G = np.zeros_like(P); prev = np.ones(len(fr)); inter = cola * o.fuerza + ruido * 1.5
    for t in range(P.shape[1]):   # Wiener con SNR a priori dirigido por decisión: evita el ruido musical
        post = P[:, t] / np.maximum(inter[:, t], 1e-14); pri = .90 * prev + .10 * np.maximum(post - 1, 0) if t else np.maximum(post - 1, 0)
        pri = np.maximum(pri, .35 * np.maximum(Ps[:, t] / np.maximum(inter[:, t], 1e-14) - 1, 0)); g = pri / (1 + pri); G[:, t] = g; prev = g * g * post
    G = np.maximum(gaussian_filter1d(gaussian_filter1d(G, 1.2, axis=0), .7, axis=1), o.piso)
    if o.suelta:   # la ganancia no cae más rápido que un apagado natural: evita palabras cortadas
        k = 10 ** (-60 * dt / o.suelta / 20)
        for t in range(1, G.shape[1]): G[:, t] = np.maximum(G[:, t], G[:, t - 1] * k)
    _, y = istft(X * G, SR, nperseg=N, noverlap=N - H, window='hann'); y = np.r_[y, np.zeros(max(0, n - len(y)))][:n]
    # expansor: por debajo de −24 dB respecto de la voz baja 1,8:1, hasta −15 dB; ataque rápido, caída de 60 ms
    e = np.sqrt(gaussian_filter1d(y * y, SR * .006)); ref = np.percentile(e, 90); db = 20 * np.log10(np.maximum(e / ref, 1e-5))
    gan = np.maximum(np.minimum(0, (db + 26) * .7), -o.pausa); paso = SR // 1000; q = gan[::paso].copy(); c = np.exp(-1 / o.caida)
    for i in range(1, len(q)): q[i] = max(q[i], q[i - 1] * c + q[i] * (1 - c))
    y *= 10 ** (np.interp(np.arange(n), np.arange(len(q)) * paso, gaussian_filter1d(q, 3)) / 20)
    wavfile.write(o.s, SR, (y / max(1, np.abs(y).max() * 1.02)).astype(np.float32)); print(round(n / SR, 3), 's')


main()
