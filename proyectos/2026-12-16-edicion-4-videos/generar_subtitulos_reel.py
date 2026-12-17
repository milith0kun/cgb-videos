"""Genera compositions/subtitulos.html de la v3 con los tiempos reales (tiempo del video editado)."""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PROY = Path(__file__).resolve().parent
V = RAIZ / "videos" / "2026-12-16-reel-viral-ciip"
TRAMOS = [(0.85, 9.80), (11.20, 23.55)]


def nt(t):
    acum = 0.0
    for a, b in TRAMOS:
        if a <= t <= b:
            return round(acum + t - a, 3)
        acum += b - a
    return None


d = json.loads((PROY / "analisis" / "VID_20261216_122819.deepgram.json").read_text(encoding="utf-8"))
w = d["results"]["channels"][0]["alternatives"][0]["words"]
# Texto mostrado: el de la frase escrita; el audio no cambia. (Nombre oficial, cifras, signos.)
texto = ("Mientras tú deslizas la pantalla, otras personas como tú están aprendiendo a identificar "
         "oportunidades de inversión. ¿Qué estás esperando para comenzar? Aprende desde cero sobre bolsa de "
         "valores y trading con Python, TradingView, MetaTrader 5, Excel e inteligencia artificial. Por ser "
         "alumno de CIIP LATAM, tienes un 50 % de descuento, más beneficios especiales. ¡Matricúlate ya!").split()
# alinear: palabras de Deepgram -> palabras del texto (50 por 100 = "50 %"; ciplatan = "CIIP LATAM,")
tiempos, i = [], 0
while i < len(w):
    p = w[i]["word"]
    if p == "50" and w[i + 1]["word"] == "por":
        tiempos.append((w[i]["start"], w[i + 2]["end"]))
        i += 3
    elif p.startswith("ciplatan"):
        m = (w[i]["start"] + w[i]["end"]) / 2
        tiempos += [(w[i]["start"], m), (m, w[i]["end"])]
        i += 1
    else:
        tiempos.append((w[i]["start"], w[i]["end"]))
        i += 1
# El texto tiene "50 %" como 2 palabras: unir para alinear
texto2, k = [], 0
while k < len(texto):
    if texto[k] == "50" and texto[k + 1] == "%":
        texto2.append("50 %")
        k += 2
    else:
        texto2.append(texto[k])
        k += 1
assert len(texto2) == len(tiempos), (len(texto2), len(tiempos))
palabras = [{"text": t, "start": nt(a), "end": nt(b)} for t, (a, b) in zip(texto2, tiempos)]
palabras = [p for p in palabras if p["start"] is not None]

plantilla = (RAIZ / "proyectos" / "2026-12-16-edicion-4-videos" / "plantilla_subtitulos_reel.html").read_text(encoding="utf-8")
html = plantilla.replace("/* PALABRAS */", "var PALABRAS = " + json.dumps(palabras, ensure_ascii=False) + ";")
(V / "compositions" / "subtitulos.html").write_text(html, encoding="utf-8")
print(len(palabras), "palabras")
