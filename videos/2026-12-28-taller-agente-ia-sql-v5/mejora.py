"""Mejora una captura: mediana de fotogramas, ampliación 3x, desenfoque inverso y contraste."""
import subprocess, sys
import numpy as np, cv2

def capturar(video, ini, fin, n=40):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ini), "-to", str(fin), "-i", video,
                          "-vf", "crop=1080:608:0:656", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         capture_output=True, check=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, 608, 1080, 3)
    idx = np.linspace(0, len(f) - 1, min(n, len(f))).astype(int)
    return np.median(f[idx], axis=0).astype(np.float32)

def mejorar(img, k=3, sigma=1.6, it=18):
    g = cv2.resize(img, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4)
    g = np.clip(g, 1, 255)
    y = cv2.cvtColor(g.astype(np.uint8), cv2.COLOR_BGR2YCrCb).astype(np.float32)
    o = y[:, :, 0] + 1; e = o.copy()
    for _ in range(it):  # Richardson-Lucy sobre la luminancia
        e *= cv2.GaussianBlur(o / (cv2.GaussianBlur(e, (0, 0), sigma) + 1e-3), (0, 0), sigma)
    # sin halos: limitar a los extremos locales
    mn = cv2.erode(o, np.ones((7, 7))); mx = cv2.dilate(o, np.ones((7, 7)))
    y[:, :, 0] = np.clip(np.clip(e, mn - 8, mx + 8) - 1, 0, 255)
    return cv2.cvtColor(y.astype(np.uint8), cv2.COLOR_YCrCb2BGR)


def contraste(img):
    """Estira niveles: fondo más limpio y texto más marcado."""
    lo, hi = np.percentile(img, (3, 99.3))
    return np.clip((img.astype(np.float32) - lo * 0.7) * (255 / (hi - lo * 0.7)), 0, 255).astype(np.uint8)


if __name__ == "__main__":
    from pathlib import Path
    d = Path.home() / "Downloads"
    a = str(d / "Verifica la respuesta de la IA en SQL Server.mp4")
    b = str(d / "Pregúntale a un agente cuántas ventas hay.mp4")
    sal = Path(__file__).parent / "assets"
    for nombre, v, ini, fin in (("pregunta", b, 17.0, 20.8), ("respuesta", b, 44.0, 50.0), ("consulta", a, 22.3, 24.3),
                                ("editor", a, 37.6, 38.5), ("resultado", a, 43.0, 45.5)):
        ok, data = cv2.imencode(".png", contraste(mejorar(capturar(v, ini, fin))))
        (sal / f"{nombre}.png").write_bytes(data.tobytes())
