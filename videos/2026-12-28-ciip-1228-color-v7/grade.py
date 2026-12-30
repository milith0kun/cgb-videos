"""Tonos fríos en todo el video; pasillo (puerta) y cortina con un enfriado más fuerte."""
import subprocess, sys, glob
BASE = ("colortemperature=temperature=9000:mix=0.9:pl=1,huesaturation=saturation=-0.5:colors=r+y:strength=2,"
        "colorbalance=bs=0.13:bm=0.09:bh=0.05:rs=-0.07:rm=-0.05")
CALIDO = "between(t,18.63,26.63)+between(t,38.93,41)"
def filtro(calido):
    on = f":enable='{CALIDO}'" if calido is None else ""
    extra = f"huesaturation=saturation=-0.55:colors=r+y:strength=4{on},colorbalance=bs=0.14:bm=0.12:rm=-0.08:rh=-0.06{on}"
    return BASE + ("," + extra if calido is None or calido else "")
def ff(e, s, f, *o): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', e, '-vf', f, *o, s], check=True)
V5 = '../2026-12-28-ciip-1228-color-v5/assets/'
ff(V5 + 'fondo.mp4', 'assets/fondo.mp4', filtro(None) + ',format=yuv420p', '-an', '-c:v', 'libx264', '-preset', 'fast', '-crf', '15', '-g', '30',
   '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709')
for n, warm in enumerate((False, True, False, True)):
    ff(V5 + f'cortes/c{n}.jpg', f'assets/cortes/c{n}.jpg', filtro(warm), '-q:v', '2')
