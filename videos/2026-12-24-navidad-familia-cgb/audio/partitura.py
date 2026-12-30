"""Banda sonora: «We Wish You a Merry Christmas» (tradicional, dominio público), arreglo propio sintetizado, y efectos. -> audio/mezcla.wav"""
import subprocess, sys
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile

S, DUR = 48000, 26.25
N = round(S * DUR)
P = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(1818)
mus, sfx = np.zeros((N, 2)), np.zeros((N, 2))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
T = lambda d: np.arange(round(d * S)) / S


def mix(bus, at, x, amp, pan=0.):
    a = round(at * S); b = min(N, a + len(x))
    if b > a >= 0:
        q = np.pi * (1 + pan) / 4
        bus[a:b] += (x[:b - a] * amp)[:, None] * [np.cos(q), np.sin(q)]


def piano(at, m, dur, v, pan=0.):
    t = T(dur + 1.1); f = hz(m); x = np.zeros_like(t)
    for n in range(1, 13):
        fn = n * f * np.sqrt(1 + 3.2e-4 * n * n)
        if fn > 9000: break
        a = n ** -1.35 * np.exp(-(n - 1) * (.42 - .22 * v))
        d = (.75 + .28 * n) * (f / 262) ** .45
        for c in (-.35, .35):   # dos cuerdas apenas desafinadas
            x += .5 * a * np.sin(2 * np.pi * (fn + c * .5) * t + rng.uniform(0, .6)) * (.75 * np.exp(-d * 1.9 * t) + .25 * np.exp(-d * .5 * t))
    x += .02 * rng.normal(size=t.size) * np.exp(-170 * t)
    x *= np.minimum(1, t / .004) * np.exp(-6 * np.maximum(0, t - dur))
    mix(mus, at, x, .20 * v, pan)


def campana(bus, at, m, v, pan=0., largo=1.):
    t = T(1.9 * largo); f = hz(m)
    x = np.sin(2*np.pi*f*t) * np.exp(-3.2*t/largo) + .35*np.sin(2*np.pi*2.004*f*t)*np.exp(-5*t/largo) + .16*np.sin(2*np.pi*3.99*f*t)*np.exp(-11*t)
    x *= np.minimum(1, t / .003) * np.minimum(1, (t[-1] - t) / .05)
    mix(bus, at, x, .07 * v, pan)


def cuerdas(at, notas, dur, v):
    t = T(dur + .9)
    env = np.minimum(1, t / .7) ** 1.4 * np.exp(-3.5 * np.maximum(0, t - dur))
    for j, m in enumerate(notas):
        for c, pan in ((-.07, -.7), (.07, .7)):
            ph = 2*np.pi*hz(m + c)*t + .03*np.sin(2*np.pi*4.6*t + j) + rng.uniform(0, 6)
            x = sum(np.sin(k*ph) / k**1.9 for k in range(1, 6))
            mix(mus, at, x * env, .020 * v, pan)


def cascabel(at, v, pan):
    for _ in range(5):
        t = T(.2); f = rng.uniform(4200, 7600)
        x = (np.sin(2*np.pi*f*t) + .6*np.sin(2*np.pi*1.51*f*t)) * np.exp(-rng.uniform(24, 40)*t) * np.minimum(1, t/.001)
        mix(mus, at + rng.uniform(0, .025), x, .006*v, pan)


def ruido(bus, at, lo, hi, d, forma, v, pan=0.):
    t = T(d); x = signal.sosfilt(signal.butter(2, (lo, hi), 'bandpass', fs=S, output='sos'), rng.normal(size=t.size)); mix(bus, at, x*forma(t/d), v, pan)
def pop_(at, v, lo=900, hi=6000, dec=28): ruido(mus, at, lo, hi, .22, lambda u: np.exp(-dec*.22*u), v)
def bombo(at, v, bus=None):
    t = T(.35); mix(mus if bus is None else bus, at, np.sin(2*np.pi*(50*t + 1.6*(1-np.exp(-42*t)))) * np.exp(-11*t) * np.minimum(1, t/.002), v)
def metal(at, m, d, v, pan):   # vientos suaves para el estribillo
    t = T(d+.15); e = np.minimum(1, t/.03)*np.exp(-14*np.maximum(0, t-d)); ph = 2*np.pi*hz(m)*t + .02*np.sin(2*np.pi*5.2*t)
    mix(mus, at, sum(np.sin(k*ph)/k**1.35 for k in range(1, 8))*e, .05*v, pan)
q = 7/24; BAR = 3*q
D,E,Fs,G,A,B,C,D2 = 74,76,78,79,81,83,84,86
MA = [(-1,D,1),(0,G,1),(1,G,.5),(1.5,A,.5),(2,G,.5),(2.5,Fs,.5),(3,E,1),(4,E,1),(5,E,1),(6,A,1),(7,A,.5),(7.5,B,.5),(8,A,.5),(8.5,G,.5),(9,Fs,1),(10,D,1),(11,D,1),
      (12,B,1),(13,B,.5),(13.5,C,.5),(14,B,.5),(14.5,A,.5),(15,G,1),(16,E,1),(17,D,.5),(17.5,D,.5),(18,E,1),(19,A,1),(20,Fs,1),(21,G,2)]
MB = [(-1,D,1),(0,G,1),(1,G,1),(2,G,1),(3,Fs,2),(5,Fs,1),(6,G,1),(7,Fs,1),(8,E,1),(9,D,2),(11,A,1),(12,B,1),(13,A,1),(14,G,1),(15,D2,1),(16,D,1),(17,D,.5),(17.5,D,.5),(18,E,1),(19,A,1),(20,Fs,1),(21,G,2)]
g_,c_,a7,d_,b7,em = (43,[62,67,71]),(48,[64,67,72]),(45,[61,64,67]),(50,[62,66,69]),(47,[63,66,69]),(40,[64,67,71])
AA = [g_,c_,a7,d_,b7,em,(c_,d_),g_]; AB = [g_,d_,a7,d_,g_,d_,(c_,d_),g_]
def seccion(t0, mel, aco, tono, viento, lleno):
    for p, m, d in mel:
        at = t0 + p*q; m += tono
        piano(at, m, d*q*.85, .85, .08); campana(mus, at, m+12, .95, .3)
        if viento: metal(at, m-12, d*q*.88, .8, -.25); metal(at, m-12+(0 if d<1 else -5), d*q*.88, .3, .3)
    for i, ac in enumerate(aco):
        for j in range(3):
            b, tr = ac[min(1, j//2)] if isinstance(ac[0], tuple) else ac
            x = t0 + (i*3+j)*q
            if j == 0 or isinstance(ac[0], tuple) and j == 2: piano(x, b-12+tono, q*1.4, .8, -.2); bombo(x, .3 if j == 0 else .16)
            if j: [piano(x, m+tono, q*.45, .32, -.25) for m in tr]; pop_(x, .075 if lleno else .045)
            for z, v in ((0, 1.8), (.5, 1.1)): cascabel(x+z*q, v, .35 if z else -.35)
        cuerdas(t0+i*BAR, [m+tono for m in (ac[0] if isinstance(ac[0], tuple) else ac)[1]], BAR*.85, .9 if lleno else .6)
# intro (0–3,5 s): pizzicatos curiosos que suben hasta la magia
for i, m in enumerate([67,None,71,74,None,71, 67,None,71,76,74,None]):
    if m and i < 11: piano(.02+i*q, m, .1, .55, (-1)**i*.3); campana(mus, .02+i*q, m+12, .5)
    if i % 3 == 0: piano(.02+i*q, 43, .15, .6); bombo(.02+i*q, .16)
    if i % 3: cascabel(.02+i*q, 1.2, .2)
cuerdas(1.75, [62,66,69,72], 1.5, 1.3)
seccion(3.5, MA, AA, 0, 1, 1); seccion(10.5, MB, AB, 0, 0, 0); seccion(17.5, MA, AA, 2, 1, 1)
for i, m in enumerate([45,57,69,73,76,81,85,88]): piano(24.5+.025*i, m, 1.5, .6, -.4+.1*i); campana(mus, 24.5+.04*i, m+12, .7, .3)
cuerdas(24.5, [57,61,64,69], 1.2, 1.4); bombo(24.5, .35); [cascabel(24.5+i*.06, 1.6, (-1)**i*.4) for i in range(8)]
# efectos
def brillo(at, notas, v, paso=.05):
    for i, m in enumerate(notas): campana(sfx, at+i*paso, m, v*(1-.05*i), -.6+1.2*i/len(notas), .6)
    ruido(sfx, at, 7000, 14000, .7, lambda u: np.sin(np.pi*u)**2, .03*v)
silbo = lambda at, d, v: ruido(sfx, at, 500, 5200, d, lambda u: np.sin(np.pi*u**1.4)**2, v)
def cañon(at, v): ruido(sfx, at, 250, 5000, .3, lambda u: np.exp(-9*u), .3*v); ruido(sfx, at+.05, 5000, 13000, 1.1, lambda u: np.exp(-4*u), .05*v); bombo(at, .5*v, sfx)
cañon(.5, .7)
ruido(sfx, 1.8, 2500, 12000, 1.3, lambda u: u**2.2, .16)
brillo(1.95, [79,83,86,91], .5); brillo(2.85, [79,81,83,86,88,91,93,95,98,103], 1.1, .045); cañon(3.3, .8); silbo(2.9, .7, .28)
for a in (6.78, 9.4, 12.03, 14.66): silbo(a-.03, .5, .34)
for a, tn in ((7.42,0),(10.05,2),(12.68,4),(15.3,0)): brillo(a, [79+tn,83+tn,86+tn,91+tn], .6)
for i in range(14): ruido(sfx, 6.95+i*.08, 180, 1400, .06, lambda u: np.exp(-5*u), .16*(1-i/16), -.5+i*.04)          # vagoneta
for i in range(2):
    for z, v in ((0, .5), (.17, .33)): bombo(12.25+(i+.0)*BAR+z, v, sfx)                                                # latido
for i in range(34):
    u = i/34; ruido(sfx, 15.3+2.15*u, 150, 1200, .07, lambda x: np.exp(-5*x), .05+.24*u*u, (-1)**i*.2)               # caja que tiembla
ruido(sfx, 15.5, 1500, 9000, 2.0, lambda u: u**3, .2)
cañon(17.5, 1.5); ruido(sfx, 17.5, 3500, 14000, 2.2, lambda u: np.exp(-4.5*u), .16); brillo(17.55, [81,85,88,93,97,100,105], 1.0)
for a in (18.12, 18.24, 18.36): bombo(a, .42, sfx); ruido(sfx, a, 300, 2500, .12, lambda u: np.exp(-7*u), .1)
cañon(19.6, .8); brillo(19.3, [81,85,88,93], .7); brillo(21.0, [81,85,88,93,97], .8)
for a, m in ((21.9,88),(22.1,93),(22.3,97)): campana(sfx, a, m, 1.2)
def sala(x, g):
    t = T(1.1); out = np.zeros_like(x)
    for c in (0, 1):
        ir = rng.normal(size=t.size)*np.exp(-6*t); ir /= np.sqrt((ir**2).sum())
        out[:, c] = signal.sosfilt(signal.butter(2, (250, 6500), 'bandpass', fs=S, output='sos'), signal.fftconvolve(x[:, c], ir)[:N])
    return x + g*out
mus, sfx = sala(mus, .22), sala(sfx, .3)
rms = lambda x: np.sqrt((x**2).mean())
mus *= .13/rms(mus); sfx *= .5/np.abs(sfx).max(); out = mus + sfx
tt = np.arange(N)/S; out *= np.minimum(1, tt/.01)[:, None]*np.minimum(1, (DUR-tt)/.6)[:, None]
out = np.tanh(out*1.15); out *= .85/np.abs(out).max()
wavfile.write(P/'audio/mezcla.wav', S, (out*32767).astype('<i2')); print('mezcla', DUR, [round(20*np.log10(rms(out[int(a*S):int(a*S)+S])),1) for a in range(0, 26, 2)])
