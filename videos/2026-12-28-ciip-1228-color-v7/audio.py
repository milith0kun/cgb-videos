"""Mezcla de la v5 con 1,1 s de pausa en 13,45 s y un trombón irónico sintetizado -> assets/mezcla.wav."""
import subprocess, wave
import numpy as np
SR, PE, PA = 48000, 13.45, 1.1
v = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','../2026-12-28-ciip-1228-color-v5/renders/ciip-1228-color-v5-final.mp4',
    '-vn','-f','f32le','-ac','2','-ar',str(SR),'-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
c = int(PE*SR); r = int(.02*SR)
a, b = v[:c].copy(), v[c:].copy()
a[-r:] *= np.linspace(1, 0, r)[:, None]; b[:r] *= np.linspace(0, 1, r)[:, None]
x = np.concatenate([a, np.zeros((int(PA*SR), 2), np.float32), b])
def nota(f0, f1, d, vib=0.0):
    t = np.arange(int(d*SR))/SR; k = t/d
    f = f0 + (f1-f0)*k + vib*np.sin(2*np.pi*5.5*t)*k
    fase = 2*np.pi*np.cumsum(f)/SR
    brillo = np.minimum(1, t/.07)*(1-.45*k)                # la sordina abre: "wah"
    y = sum(np.sin(h*fase)/h * np.exp(-(h-1)*(1-brillo)*.55) for h in range(1, 11))
    return y*np.minimum(1, t/.025)*np.minimum(1, (d-t)/.05)
ton = np.concatenate([nota(233, 228, .2), nota(220, 215, .2), nota(208, 203, .2), nota(196, 165, .58, 7)])
ton *= .26/np.abs(ton).max()
i = int(13.36*SR); x[i:i+len(ton)] += ton[:, None]
x = np.clip(x, -.97, .97)
with wave.open('assets/mezcla.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes())
print(len(x)/SR, 's')
