import cv2
import mediapipe as mp
import numpy as np
import pyautogui

# Fare hareketlerinin ani ekran kosesi hatalarina dusmesini engeller
pyautogui.FAILSAFE = False

# Bilgisayar ekraninin cozunurlugunu aliyoruz
ekran_genislik, ekran_yukseklik = pyautogui.size()

mp_hands = mp.solutions.hands
mp_draws = mp.solutions.drawing_utils

# Tek el ile kontrol daha stabil oldugu icin max_num_hands=1 yapildi
hand = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

kamera = cv2.VideoCapture(0)

# Imlec hareketini yumusatmak (titremeyi azaltmak) icin degiskenler
onceki_x, onceki_y = 0, 0
yumusatma = 5

while True:
    basarili, kare = kamera.read()
    if not basarili:
        print("Kamera baslatilamadi.")
        break

    kare = cv2.flip(kare, 1)
    kamera_h, kamera_w, _ = kare.shape
    rgb_kare = cv2.cvtColor(kare, cv2.COLOR_BGR2RGB)

    results = hand.process(rgb_kare)

    if results.multi_hand_landmarks:
        for hands_landmarks in results.multi_hand_landmarks:
            mp_draws.draw_landmarks(kare, hands_landmarks, mp_hands.HAND_CONNECTIONS)

            # Nokta 8: Isaret parmagi ucu | Nokta 12: Orta parmak ucu
            noktalar = hands_landmarks.landmark

            # Koordinatlari kamera cozunurlugune (piksele) donusturme
            isaret_x = int(noktalar[8].x * kamera_w)
            isaret_y = int(noktalar[8].y * kamera_h)

            orta_x = int(noktalar[12].x * kamera_w)
            orta_y = int(noktalar[12].y * kamera_h)

            # Kamera koordinatlarini bilgisayar ekrani cozunurlugune oranlama
            fare_x = np.interp(isaret_x, (0, kamera_w), (0, ekran_genislik))
            fare_y = np.interp(isaret_y, (0, kamera_h), (0, ekran_yukseklik))

            # Titremeyi onlemek icin yumusatma formulu
            gecerli_x = onceki_x + (fare_x - onceki_x) / yumusatma
            gecerli_y = onceki_y + (fare_y - onceki_y) / yumusatma

            # 1. Fareyi hareket ettir
            pyautogui.moveTo(gecerli_x, gecerli_y)
            onceki_x, onceki_y = gecerli_x, gecerli_y

            # 2. Tiklama algilama: Isaret ve orta parmak ucu arasindaki mesafeyi olc
            mesafe = np.hypot(orta_x - isaret_x, orta_y - isaret_y)

            # Parmaklar birbirine degdiginde (mesafe esikten kucuk oldugunda) tikla
            if mesafe < 40:
                cv2.circle(kare, (isaret_x, isaret_y), 15, (0, 255, 0), cv2.FILLED)
                pyautogui.click()
                pyautogui.sleep(0.2)  # Tek dokunusta arka arkaya coklu tiklamayi onlemek icin

    cv2.imshow("Sanal Fare", kare)

    if cv2.waitKey(1) & 0xFF == ord("x"):
        break

kamera.release()
cv2.destroyAllWindows()
print("Uygulama kapatildi.")
