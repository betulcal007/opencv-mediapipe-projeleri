import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands
mp_draws = mp.solutions.drawing_utils

hand = mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7)
kamera = cv2.VideoCapture(0)

# Isaret, orta, yuzuk ve serce parmak ucu noktalari
parmak_uclari = [8, 12, 16, 20]

while True:
    basarili, kare = kamera.read()
    if not basarili:
        print("Kamera baslatilamadi.")
        break

    kare = cv2.flip(kare, 1)
    rgb_kare = cv2.cvtColor(kare, cv2.COLOR_BGR2RGB)
    results = hand.process(rgb_kare)

    if results.multi_hand_landmarks:
        for hands_landmarks in results.multi_hand_landmarks:
            lm = hands_landmarks.landmark
            parmak_sayaci = 0

            for parmakUcu_id in parmak_uclari:
                alt_eklem_id = parmakUcu_id - 2
                if lm[parmakUcu_id].y < lm[alt_eklem_id].y:
                    parmak_sayaci += 1

            jest = "Tanimsiz"
            renk = (200, 200, 200)

            if parmak_sayaci == 0:
                jest = "Tas (Yumruk)"
                renk = (0, 0, 255)
            elif parmak_sayaci == 2 and lm[8].y < lm[6].y and lm[12].y < lm[10].y:
                jest = "Makas"
                renk = (255, 165, 0)
            elif parmak_sayaci == 4:
                jest = "Kagit"
                renk = (0, 255, 0)

            cv2.putText(kare, f"JEST: {jest}", (20, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.8, renk, 2)
            mp_draws.draw_landmarks(kare, hands_landmarks, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Tas-Kagit-Makas Jest Tanima", kare)

    if cv2.waitKey(1) & 0xFF == ord("x"):
        break

kamera.release()
cv2.destroyAllWindows()
print("Uygulama kapatildi.")
