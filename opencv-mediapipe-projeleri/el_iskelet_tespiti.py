import cv2
import mediapipe as mp

mp_eller = mp.solutions.hands
mp_cizim = mp.solutions.drawing_utils

eller = mp_eller.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

kamera = cv2.VideoCapture(0)

while True:
    basarili, kare = kamera.read()
    if not basarili:
        print("Kamera acilmadi!")
        break

    kare = cv2.flip(kare, 1)
    rgb_kare = cv2.cvtColor(kare, cv2.COLOR_BGR2RGB)

    sonuclar = eller.process(rgb_kare)
    if sonuclar.multi_hand_landmarks:
        for el_noktalari in sonuclar.multi_hand_landmarks:
            mp_cizim.draw_landmarks(
                kare,
                el_noktalari,
                mp_eller.HAND_CONNECTIONS
            )

    cv2.imshow("Canli El Tespiti", kare)

    if cv2.waitKey(1) & 0xFF == ord("x"):
        break

kamera.release()
cv2.destroyAllWindows()
