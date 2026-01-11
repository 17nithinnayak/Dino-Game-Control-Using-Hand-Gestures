# 🦖 DinoGestures: AI Hand-Gesture Game Controller

**Play the Chrome Dino Game without touching your keyboard!** This project uses Computer Vision and Deep Learning (**YOLOv8**) to detect hand gestures in real-time and map them to game actions.

---

## 🚀 Features
- **Real-Time Detection:** Uses YOLOv8 Nano for high-speed inference on CPU.
- **Contactless Control:** Jump with an **Open Palm** and Duck with a **Fist**.
- **Low Latency:** Optimized to react instantly to gestures.
- **Python Powered:** Built with Ultralytics, OpenCV, and PyAutoGUI.

---

## 🛠️ Tech Stack
- **Model:** YOLOv8n (Nano)
- **Training:** Transfer Learning on Custom Dataset (Rock-Paper-Scissors)
- **Libraries:** `ultralytics`, `opencv-python`, `pyautogui`
- **Language:** Python 3.9+

---

## 📂 Project Structure
```text
DinoGestures/
│
├── main.py            # The script that runs the camera & game logic
├── best.pt            # The trained AI model (weights)
├── requirements.txt   # List of dependencies
├── MLevent.ipynb      # Notebook which contains the training code 
└── README.md          # Project documentation
```

## How to run
-- Clone and fork
-- Create a venv
-- Install the requirements
-- Run ```python main.py```
