"""Hand tracking con MediaPipe sobre la toma original. Guarda manos.json por fotograma (coordenadas de persona.webm)."""
import json
import cv2
import mediapipe as mp

E, W, H = 0.92, 1080, 1920          # persona.webm = toma original escalada 0,92 y apoyada abajo al centro
X0, Y0 = (W - W * E) / 2, H - H * E
cap = cv2.VideoCapture('assets/natural.mp4')
det = mp.solutions.hands.Hands(max_num_hands=2, model_complexity=1, min_detection_confidence=0.4, min_tracking_confidence=0.4)
salida = []
while True:
    ok, f = cap.read()
    if not ok:
        break
    r = det.process(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
    manos = []
    for m in r.multi_hand_landmarks or []:
        p = m.landmark
        pt = lambda i: [round(X0 + p[i].x * W * E), round(Y0 + p[i].y * H * E)]
        manos.append({'palma': pt(9), 'indice': pt(8)})
    salida.append(manos)
json.dump(salida, open('manos.json', 'w'))
print('fotogramas', len(salida), 'con manos', sum(bool(x) for x in salida))
