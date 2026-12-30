"""Voz original limpia + efectos sintetizados + música baja -> assets/mezcla.wav."""
import json, subprocess, sys, wave, os
import numpy as np
SR = 48000
ev = json.load(open('eventos.json')); N = int(ev['dur'] * SR); rng = np.random.default_rng(12)
os.makedirs('assets/tmp', exist_ok=True)
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def leer(r):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', r, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()
ff('-i', 'assets/presentador.mp4', '-vn', '-t', '38.6', '-af', 'highpass=f=80,afftdn=nr=10:nf=-42,equalizer=f=3200:t=q:w=1:g=2,deesser=i=0.25,afade=t=out:st=38.3:d=0.3,loudnorm=I=-15:TP=-2:LRA=8', '-ar', str(SR), '-ac', '2', 'assets/tmp/voz.wav')
ff_m = subprocess.run([sys.executable, '../../kits/explicativos/musica/biblioteca.py', 'pista', 'tech-2', str(ev['dur']), 'assets/tmp/musica.wav'], check=True)
def env(n, a, c):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / c)
def banda(n, lo, hi):
    f = np.fft.rfftfreq(n, 1 / SR); y = np.fft.irfft(np.fft.rfft(rng.standard_normal(n)) * ((f > lo) & (f < hi)), n)
    return y / (np.abs(y).max() + 1e-9)
def tono(f): return np.sin(2 * np.pi * np.cumsum(f) / SR)
def boom():
    n = int(1.6 * SR); t = np.arange(n) / SR
    return .9 * tono(38 + 70 * np.exp(-t / .09)) * env(n, .004, .45) + .45 * banda(n, 30, 900) * env(n, .002, .22)
def whoosh(d=.45):
    n = int(d * SR); p = np.linspace(0, 1, n)
    return (banda(n, 250, 1400) * (1 - p) + banda(n, 1200, 6000) * p) * np.sin(np.pi * p) ** 2.2
def pop():
    n = int(.3 * SR); t = np.arange(n) / SR; return tono(420 + 900 * np.minimum(1, t / .05)) * env(n, .002, .05)
def tick():
    n = int(.08 * SR); return banda(n, 2500, 9000) * env(n, .001, .012)
def riser(d=1.0):
    n = int(d * SR); p = np.linspace(0, 1, n); return (.55 * banda(n, 800, 9000) + .25 * tono(180 + 900 * p ** 2)) * p ** 2.5 * np.minimum(1, (1 - p) * 40)
def metal():
    n = int(1.8 * SR); t = np.arange(n) / SR
    y = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in [(523, 1, .6), (1244, .7, .45), (2093, .45, .3), (3322, .25, .2)])
    return y / np.abs(y).max()
def scratch():
    n = int(.5 * SR); p = np.linspace(0, 1, n)
    return (.7 * tono(900 - 700 * np.abs(np.sin(p * 9))) + .5 * banda(n, 600, 3500) * np.abs(np.sin(p * 9))) * (1 - p) ** .5
def brillos(d=.75, n_notas=14):
    n = int(d * SR); y = np.zeros(n)
    notas = [2093, 2349, 2637, 3136, 3520, 4186, 4699, 5274, 6272]
    for k in range(n_notas):
        i = int((k / n_notas * .5 + rng.random() * .05) * SR); m = n - i; t = np.arange(m) / SR
        f = notas[min(len(notas) - 1, int(k / n_notas * len(notas) + rng.integers(0, 2)))]
        y[i:] += (np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * f * 2.76 * t)) * env(m, .002, .09 + .1 * rng.random()) * (.5 + .5 * rng.random())
    y *= np.minimum(1, (n - np.arange(n)) / (.05 * SR))
    return y / np.abs(y).max()
def campana(f=1568.0):
    n = int(1.3 * SR); t = np.arange(n) / SR
    y = sum(g * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d) for r, g, d in [(1, 1, .42), (2.0, .35, .28), (2.76, .5, .2), (5.4, .22, .08)])
    y *= np.minimum(1, t / .002) * np.minimum(1, (t[-1] - t) / .1)
    return y / np.abs(y).max()
fx = np.zeros((N, 2), np.float32)
def pon(t, x, g, pan=0.):
    i = max(0, int(t * SR)); x = x[:N - i]
    fx[i:i + len(x), 0] += x * g * min(1, 1 - pan); fx[i:i + len(x), 1] += x * g * min(1, 1 + pan)
for i, c in enumerate(ev['cortes']):
    pon(c - .22, whoosh(), .1, .5 if i % 2 else -.5); pon(c - .14, brillos(), .2, -.3 if i % 2 else .3)
for t in ev['palabras']: pon(t + .02, brillos(.35, 4), .075)
for i, t in enumerate(ev['iconos']): pon(t + .03, campana((1568.0, 1760.0)[i % 2]), .2, (-.4, .4)[i % 2])
pon(17.4, riser(1.05), .2); pon(18.46, boom(), .55); pon(18.5, metal(), .22)
pon(.02, boom(), .22); pon(30.0, metal(), .13); pon(30.0, boom(), .2); pon(32.36, scratch(), .2); pon(35.3, pop(), .2); pon(38.6, boom(), .3); pon(38.65, metal(), .16)
v = leer('assets/tmp/voz.wav'); voz = np.zeros((N, 2), np.float32); voz[:len(v[:N])] = v[:N]
m = leer('assets/tmp/musica.wav'); mus = np.zeros((N, 2), np.float32); mus[:len(m[:N])] = m[:N]
T = np.arange(N) / SR
g = np.interp(T, [0, 32.3, 32.45, 35.2, 35.5, 38.4, 38.8, 40.5, 41.3], [.11, .11, 0, 0, .1, .1, .3, .3, 0])
x = voz + fx * .8 + mus * g[:, None]
x = np.tanh(x) * .96
with wave.open('assets/mezcla.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
print('mezcla.wav listo')
