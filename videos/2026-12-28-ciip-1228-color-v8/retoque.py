CLAHE = cv2.createCLAHE(clipLimit=1.25, tileGridSize=(6, 8))

def retoca(f):
    ycc = cv2.cvtColor(f, cv2.COLOR_BGR2YCrCb)
    m = cv2.inRange(ycc, (55, 137, 82), (245, 178, 128))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    m = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)), (0, 0), 3).astype(np.float32)[..., None] / 255
    liso = cv2.bilateralFilter(f, 11, 34, 9).astype(np.float32)
    fino = f.astype(np.float32) - cv2.GaussianBlur(f, (0, 0), 1.0)
    piel = liso + 0.28 * fino                       # conserva poro: no queda de plástico
    piel = np.where(piel > 185, 185 + (piel - 185) * 0.6, piel)   # baja el brillo de la frente
    piel = piel * 0.985 + 4.0                       # piel apenas más luminosa
    # nitidez y contraste local en todo lo que no es piel
    lab = cv2.cvtColor(f, cv2.COLOR_BGR2LAB)
    lab[..., 0] = cv2.addWeighted(CLAHE.apply(lab[..., 0]), 0.45, lab[..., 0], 0.55, 0)
    base = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR).astype(np.float32)
    det = f.astype(np.float32) - cv2.GaussianBlur(f, (0, 0), 1.4)
    det = np.where(np.abs(det) < 2.0, 0, det)       # no realza el grano
    base += 0.55 * det
    return np.clip(base * (1 - 0.85 * m) + piel * 0.85 * m, 0, 255).astype(np.uint8)

