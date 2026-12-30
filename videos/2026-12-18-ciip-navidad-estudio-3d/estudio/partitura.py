"""Partitura y efectos originales para el spot de Navidad de CIIP LATAM.

Ejecutar con Python, NumPy, SciPy y FFmpeg. No usa muestras ni servicios.
Todas las posiciones se miden desde el inicio del montaje de 30 segundos.
"""
from pathlib import Path
import json
import re
import subprocess

import numpy as np
from scipy import signal
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d, uniform_filter1d

S = 48000
N = 30 * S
TAU = np.pi * 2
DEST = Path(__file__).resolve().parents[1]/'assets'
rng = np.random.default_rng(151222)
music, dry, accents = (np.zeros((N, 2)) for _ in range(3))
clock = np.arange(N) / S


def hz(midi):
    return 440 * 2 ** ((midi - 69) / 12)


def time(seconds):
    return np.arange(round(seconds * S)) / S


def filtered(x, cutoff, mode='lowpass', order=2):
    return signal.sosfilt(signal.butter(order, cutoff, btype=mode, fs=S, output='sos'), x)


def noise(t, low, high):
    x = filtered(rng.normal(size=t.size), (low, high), 'bandpass')
    return x / np.std(x)


def fade(t, attack=.001, release=.015):
    return np.minimum(1, t / attack) * np.minimum(1, (t[-1] - t) / release)


def mix(at, x, amp, pan=0, bus=music):
    a = round(at * S)
    b = min(N, a + len(x))
    c = max(a, 0)
    if b <= c:
        return
    theta = np.pi * (1 + pan) / 4
    bus[c:b] += (x[c - a:b - a] * amp)[:, None] * [np.cos(theta), np.sin(theta)]


def bell(at, note, amp=1., pan=0, length=1.):
    # Cuerpo de celesta con armónicos metálicos que decaen antes que la nota.
    t = time(2.2 * length)
    p = TAU * hz(note) * t
    a = np.sin(p + .52 * np.exp(-23*t) * np.sin(2.004*p))
    x = a * np.exp(-3.65*t/length)
    x += .33 * np.sin(2.004*p) * np.exp(-5.6*t/length)
    x += .19 * np.sin(.998*p) * np.exp(-4.1*t/length)
    x += .112 * np.sin(3.991*p) * np.exp(-10*t/length)
    x += .075 * np.sin(5.412*p) * np.exp(-28*t/length)
    x += .038 * noise(t, 1200, 5500) * np.exp(-97*t)
    mix(at, x * fade(t, .0035), amp * .089 * (587 / hz(note))**.34, pan)


def velvet(at, notes, duration, volume):
    t = time(duration + .46)
    env = (1-np.exp(-9*t)) * np.exp(-9 * np.maximum(0,t-duration))
    env *= fade(t, .018, .13)
    env *= 1-.32*np.exp(-12*((t+at)%.5))
    for j, note in enumerate(notes):
        for offset, pan in ((-.065,-.67), (.065,.67)):
            phase = TAU*hz(note + offset)*t + rng.uniform(-np.pi, np.pi)
            phase += .024*np.sin(TAU*4.29*t + j/3)
            x = np.sin(phase) + .29*np.sin(phase*2) + .13*np.sin(phase*3) + .065*np.sin(phase*4)
            mix(at, x * env, .021 * volume, pan)


def pluck(at, note, amp=1., pan=0, length=1.):
    # Pizzicato esculpido con parciales de una cuerda ligeramente rígida.
    t = time(.58*length)
    x = np.zeros_like(t)
    p = TAU * (hz(note) * t + .026 * (1-np.exp(-60*t)))
    for i, v in enumerate([.98,.52,.28,.17,.055,.14,.078,.043],1):
        x += v * np.sin(p*i*(1+.000052*i*i)) * np.exp(-(10+2*i)*t/length)
    x += .052 * np.exp(-110*t)*noise(t, 620, 3500)
    mix(at, x*fade(t,.0028), .059*amp, pan)


def bass(at, note, seconds, volume):
    t = time(seconds+.075)
    phase = TAU * (hz(note)*t + .026*(1-np.exp(-28*t)))
    env = (.8 + .2*np.exp(-7*t)) * np.exp(-42*np.maximum(0,t-seconds))
    env *= fade(t,.009,.03) * (1-.8*np.exp(-21*((at+t) % .5)))
    x = np.sin(phase) + .41*np.sin(2*phase) + .18*np.sin(3*phase) + .07*np.sin(4*phase)
    mix(at, np.tanh(x*1.2)*env, .214*volume, bus=dry)


def kick(at, weight):
    t = time(.42)
    p = TAU * (54*t + 1.54*(1-np.exp(-68*t)) + .21*(1-np.exp(-365*t)))
    x = np.tanh(1.72*np.sin(p)) * np.exp(-10*t)
    x += .082*noise(t,800,5000)*np.exp(-190*t)
    mix(at, x*fade(t,.0006,.048), .50*weight, bus=dry)


def clap(at, volume):
    t = time(.24)
    for n, p in enumerate([-.42,.42]):
        x = noise(t, 830, 5900)
        env = sum(np.exp(-np.maximum(0, t-s)*200)*(t>=s) for s in [0, .009, .017])
        env += .54 * np.exp(-np.maximum(0,t-.025)*22) * (t>=.025)
        x = filtered(x*env, 6400)
        x += .25*np.sin(TAU*(177*t+.37*(1-np.exp(-44*t))))*np.exp(-24*t)
        mix(at-.017+n*.003, x*fade(t), .078*volume, p, dry)
        mix(at-.017+n*.003, x*fade(t), .021*volume, p)


def shaker(at, amp, pan, length):
    t = time(.2 * length)
    x = noise(t, 6100, 13200) * np.exp(-38*t/length) * fade(t,.004)
    mix(at, x, .029*amp, pan, dry)


def sleigh(at, amp, pan):
    # Cada cascabel golpea el interior de una cápsula con otra afinación.
    for k in range(6):
        t = time(.21)
        f = rng.uniform(2820, 4970)
        p = TAU * f * t
        x = np.sin(p) + .49*np.sin(p*1.52) + .31*np.sin(p*1.97)
        x += .9*noise(t, 3350, 12100) * np.exp(-32*t)
        env = np.exp(-rng.uniform(22,42)*t) * fade(t,.0008)
        mix(at + rng.uniform(0,.032), x*env, .0147*amp, pan + rng.uniform(-.16,.16))


# 120 bpm. Los compases de dos tiempos hacen coincidir los acentos con los cortes.
D  = (38, [54,57,62,64,69])
A  = (33, [52,57,61,64,71])
Bm = (35, [54,57,59,62,66])
G  = (31, [50,54,59,62,69])
F  = (42, [52,54,57,61,66])
Em = (40, [55,59,62,66,71])
As = (33, [52,55,57,62,64])
Df = (42, [50,57,62,64,69])

chords = [
    (0,D,2), (2,A,2), (4,Bm,2), (6,G,2),
    (8,Df,2), (10,G,2), (12,As,1), (13,Bm,2), (15,F,2), (17,G,1),
    (18,D,2), (20,Em,2), (22,A,1), (23,G,2), (25,Df,2), (27,Em,1),
    (28,As,.5), (28.5,A,.5), (29,D,1)
]
for at, (low, notes), n in chords:
    velvet(at, notes[:-1], n, 1.24 if at in [0,8,23,29] else .93)
    if at in [0,29]:
        bass(at,low,n*.88,.90)
    else:
        for pos, note, dur, v in [(0,low,.43,1),(.625,low,.26,.87),(1,low,.32,.95),
                                  (1.37,low+12,.14,.58),(1.625,low,.27,.86)]:
            if pos < n:
                bass(at+pos,note,dur,v)
    positions = [(0,1.2),(.756,.75),(1,.94),(1.514,.71)]
    if 13 <= at < 18:
        positions = [(.25,.95), (.757,.79), (1.25,.92), (1.63,.65)]
    for pos, v in positions:
        if pos >= n or (at in [0,29] and pos>0):
            continue
        for j,note in enumerate(notes[:4]):
            pluck(at+pos+j*.008, note, v, -.51+j*.29, 1.35 if pos==0 else .84)

for beat in range(58):
    at = beat*.5
    accent = 1 if at in (0,2,4,8,13,18,23,27) else .88
    if at not in [1,3.5,7.5,8.5,12.5,17.5,22.5,23.5,28.5]:
        kick(at, accent)
    if beat%2==1 and at not in [.5,3.5,7.5,8.5,12.5,17.5,22.5,23.5,28.5]:
        clap(at, .96 if at < 13 or at >=18 else .83)
    if at not in [3.5,7.5,12.5,17.5,22.5,28.5]:
        if at>=1.5 and at not in (8,23):
            shaker(at+.247,.96, .30, 1.22 if beat%2 else .8)
            shaker(at+.384,.48,-.32, .52)
        if at < 13 or at>=18:
            sleigh(at+.012, .93 if beat%2==0 else .69, -.47)
            if beat%2==0:
                sleigh(at+.254, .54, .46)
        else:
            shaker(at,.6,-.28,.68)

# Motivo D–A–B–F# y respuestas, con huecos para la narración.
melody = [
    (0,74,1.12),(.37,81,.85),(.76,83,.71),(1.5,78,.98),(1.75,81,.8),
    (2,76,.92),(2.75,73,.65),(3,76,.68),(3.25,81,.79),
    (4,74,1.),(4.75,78,.63),(5,81,.71),(5.75,78,.65),
    (6,79,.82),(6.5,78,.6),(6.75,76,.57),(7,74,.88),
    (8,81,.86),(8.75,78,.71),(9,76,.67),(9.5,74,.83),
    (10,71,.92),(10.37,74,.79),(10.75,78,.75),(11.5,79,.88),(11.75,83,.67),
    (12,81,.92),(12.5,76,.74),
    (13,74,.82),(14,78,.65),(14.75,81,.61),(15,76,.78),(16.5,73,.72),
    (17,71,.81),(17.25,74,.65),(17.5,79,.79),
    (18,74,1.1),(18.37,81,.83),(18.75,83,.76),(19.5,78,.89),(19.75,81,.75),
    (20,79,.98),(20.76,78,.72),(21,76,.86),(21.75,71,.71),(22,73,.77),(22.37,76,.62),
    (23,79,1.),(23.75,78,.77),(24,76,.77),(24.5,74,.76),
    (25,81,.92),(25.75,78,.76),(26,74,.83),(26.5,78,.81),
    (27,79,.86),(27.37,83,.75),(27.75,86,.83),(28,81,.95),(28.5,73,.68),
    (29,74,1.05),(29.045,81,.73),(29.09,86,.66),
]
for i,(at,note,amp) in enumerate(melody):
    bell(at,note,amp, .18*np.sin(i*2.4), 1.4 if at>=29 else 1.)

# Arpegio digital de la laptop y ascenso de la llamada a la acción.
for at, (_, notes), d in chords:
    if not (13<=at<18 or 25<=at<28):
        continue
    for j in range(round(d*8)):
        idx = [1,2,3,4,3,2,3,2][j%8]
        pluck(at + j*.125, notes[idx]+12, (.53 if j%2 else .77), .55*np.sin(j*1.1), .81)


def sweep(at, duration, amp, direction, octave):
    t = time(duration)
    u = t/duration
    env = np.sin(np.pi*u)**2.75
    x = noise(t,230,970)*.48 + noise(t,1000,4200)*.26 + noise(t,4850,9400)*.10
    x += np.sin(TAU*octave*(145*t+109*t*t/duration))*.12
    x *= env
    for side in [-1,1]:
        mix(at - .63*duration, x*np.sqrt(.5+.44*side*(2*u-1)*direction), amp, side*.96, accents)


def boom(at, amp):
    t = time(.84)
    x = np.sin(TAU*(46*t+1.59*(1-np.exp(-31*t))))*np.exp(-5*t)
    x += .38*noise(t,80,248)*np.exp(-9*t)
    mix(at, x*fade(t,.007,.1), amp, bus=accents)


for k, at in enumerate([4,8,13,18,23]):
    sweep(at,.67 if at in [8,23] else .49, .109, (-1)**k, 1+.22*k)
    boom(at,.158)
    t = time(1.1)
    mix(at,noise(t,3800,12300)*np.exp(-5*t)*fade(t,.004),.025, .27, accents)

for k,(at,notes) in enumerate([(1.35,[74,78,81,86]),(4.25,[71,74,78,81]),(8.30,[74,78,81,86,90]),
                              (13.22,[71,74,78,83]),(18.30,[69,74,78,81,86]),(26.8,[71,74,79,83])]):
    sweep(at, .27, .084 if k in (0,5) else .032, (-1)**k, 2.3)
    # Chasquido de tapa, rebote hueco, papel y cascada de destellos.
    t = time(.34)
    x = np.sin(TAU*(174*t-2*(1-np.exp(-61*t)))) * np.exp(-23*t)
    x += .32*noise(t,480,2500) * np.exp(-93*t)
    mix(at, x*fade(t), .215, bus=accents)
    if k==0:
        boom(at, .24)
    for i in range(9):
        t=time(.10)
        x=noise(t,1600,8310) * np.exp(-61*t)
        mix(at+rng.uniform(-.043,.13),x*fade(t,.001),.024,rng.uniform(-.75,.75),accents)
    for i,midi in enumerate(notes):
        bell(at+.041+i*.053, midi+12, 1.02 if k==0 else .78, (-1)**k*(-.58+i*.28), .67)
    sleigh(at+.07,1.42,.12)

kick(29,.95)
boom(29,.18)
sleigh(29,1.44,.15)

# Cámara estéreo corta de reflexiones densas y dos repeticiones a tempo.
reverb = np.zeros_like(music)
for side in range(2):
    t = time(1.38)
    ir = rng.normal(size=len(t))*np.exp(-4.4*t) * fade(t,.045,.13)
    ir[t<.018] = 0
    ir /= np.sqrt(np.sum(ir**2))
    src = music[:,side]*.82 + music[:,1-side]*.18 + accents[:,side]*.21
    reverb[:,side] = filtered(signal.fftconvolve(src,ir)[:N], (310,6600),'bandpass')
    for delay, weight in [(.375,.092),(.75,.039)]:
        d = round(S*delay)
        reverb[d:,side] += music[:-d,1-side]*weight/.22

result = music + dry + accents + .22*reverb
result = np.column_stack([filtered(result[:,ch],37,'highpass') for ch in range(2)])
result *= np.minimum(1, (30-clock)/.31)[:,None]
result = 1.27*np.tanh(result/1.27)


def stats(x):
    cmd = ['ffmpeg', '-nostdin','-hide_banner','-f','f32le','-ar',str(S),'-ac','2',
           '-i','pipe:0','-filter:a','loudnorm=I=-15:TP=-1.5:LRA=8:print_format=json',
           '-f','null','-']
    report = subprocess.run(cmd, input=x.astype('<f4').tobytes(), capture_output=True, check=True)
    return json.loads(re.findall(r'\{[^}]+\}', report.stderr.decode('utf8',errors='replace'))[-1])


def finish(x):
    # Limitador enlazado para que los efectos de impacto no desvíen el estéreo.
    for _ in range(3):
        measurement = stats(x)
        x *= 10 ** ((-15 - float(measurement['input_i']))/20)
        peak = maximum_filter1d(np.max(np.abs(x), axis=1),size=1450)
        gain = uniform_filter1d(np.minimum(1,.82/np.maximum(1e-5,peak)),size=960)
        x *= gain[:,None]
    x += (rng.random(x.shape)-rng.random(x.shape))/32768
    pcm = np.round(x*32768).astype('<i2')
    measured = stats(pcm / 32768.)
    print(measured)
    assert abs(float(measured['input_i'])+15) < .15
    assert float(measured['input_tp']) < -1
    assert len(pcm)==1440000 and np.max(np.abs(x))<.95
    wavfile.write(DEST/'musica.wav', S, pcm)


if __name__ == '__main__':
    finish(result)

