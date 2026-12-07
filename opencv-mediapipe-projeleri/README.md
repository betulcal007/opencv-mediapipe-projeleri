# OpenCV ve MediaPipe ile Gerçek Zamanlı Görüntü İşleme Uygulamaları

Python, OpenCV ve MediaPipe kütüphanelerini kullanarak geliştirdiğim gerçek zamanlı el tespiti, jest tanıma ve temassız fare kontrolü uygulamaları.

## İçerik

1. **`sanal_fare.py` (Sanal Fare Kontrolü)**
   - İşaret parmağı koordinatlarını bilgisayar ekranı çözünürlüğüne (`pyautogui`) oranlayarak imleci temassız hareket ettirir.
   - İmleç titremesini azaltmak için yumuşatma (smoothing) algoritması uygular.
   - İşaret ve orta parmak uçları arasındaki Öklid mesafesini ölçerek parmaklar birbirine yaklaştığında sol tıklama gerçekleştirir.

2. **`tas_kagit_makas_jest.py` (El Jestleri ile Taş-Kağıt-Makas Tanıma)**
   - Kamera görüntüsünden el iskelet noktalarını (21 landmark) çıkarır ve açık parmak sayısını analiz eder.
   - Parmak eklem konumlarına göre gerçek zamanlı olarak **Taş**, **Kağıt** ve **Makas** hareketlerini sınıflandırıp ekrana yazdırır.

3. **`el_iskelet_tespiti.py` (Canlı El İskelet Noktaları Tespiti)**
   - Kamera akışı üzerinde iki ele kadar gerçek zamanlı el tespiti yapar ve 21 temel eklem noktasını (landmark) bağlantılarıyla birlikte görselleştirir.

## Kurulum ve Çalıştırma

Gerekli kütüphaneleri yükleyin:
```bash
pip install -r requirements.txt
```

İstediğiniz uygulamayı çalıştırın (Kamerayı kapatmak için `x` tuşuna basın):
```bash
python sanal_fare.py
```

---

# Real-Time Computer Vision Applications with OpenCV & MediaPipe

Real-time hand tracking, gesture recognition, and touchless virtual mouse applications built using Python, OpenCV, and MediaPipe.

## Contents

1. **`sanal_fare.py` (Touchless Virtual Mouse)**
   - Maps index finger coordinates to screen resolution (`pyautogui`) to control the cursor without physical contact.
   - Applies coordinate smoothing to eliminate cursor jitter.
   - Calculates the Euclidean distance between the index and middle fingertips to trigger a left-click when pinched together.

2. **`tas_kagit_makas_jest.py` (Rock-Paper-Scissors Gesture Recognition)**
   - Extracts 21 hand landmarks from the webcam feed and counts extended fingers.
   - Classifies **Rock**, **Paper**, and **Scissors** hand gestures in real time based on joint positions.

3. **`el_iskelet_tespiti.py` (Live Hand Landmark Detection)**
   - Detects up to two hands simultaneously from a live video stream and renders all 21 skeletal landmarks and connections.

## Installation & Usage

Install the required dependencies:
```bash
pip install -r requirements.txt
```

Run any script (Press `x` to exit the camera window):
```bash
python sanal_fare.py
```
