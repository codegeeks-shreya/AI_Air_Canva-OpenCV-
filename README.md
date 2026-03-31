# 🎨 AI Air Canvas

A gesture-controlled virtual drawing application built using **OpenCV** and **MediaPipe**, allowing users to draw in the air using hand movements.

---

## 🚀 Features

* ✋ Hand gesture recognition using MediaPipe
* 🎨 Draw in air using index finger
* 🖌️ Multiple color selection (Blue, Green, Red)
* 🧽 Eraser tool
* 🛑 Stop mode to prevent unwanted drawing
* 📺 Real-time webcam interaction
* 🧠 Smart gesture detection (Draw / Select / Stop)

---

## 🧠 How It Works

The application tracks hand landmarks using MediaPipe and interprets gestures:

| Gesture                  | Action       |
| ------------------------ | ------------ |
| ☝️ Index Finger Up       | Draw         |
| ✌️ Index + Middle Finger | Select Color |
| ✊ Closed Hand            | Stop Drawing |

---

## 🛠️ Tech Stack

* Python 🐍
* OpenCV 🎥
* MediaPipe 🤖
* NumPy 🔢

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/AI-Air-Canvas.git
cd AI-Air-Canvas
```

### 2. Create virtual environment (recommended)

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python air_canvas.py
```

---

## 🎮 Controls

* ☝️ **Index Finger** → Draw
* ✌️ **Index + Middle Finger** → Select Color
* ✊ **Closed Hand** → Stop
* ⌨️ Press **C** → Clear canvas
* ⌨️ Press **Q** → Quit

---

## 🎨 UI Elements

* Top bar → Color selection
* White border → Selected color
* Mode display → Current action (Draw / Select / Stop)
* Tool display → Brush or Eraser

---

## 📸 Demo



---

## 🔥 Future Improvements

* 💾 Save drawing as image
* ↩️ Undo feature
* ✌️ Pinch gesture drawing
* 🎨 More colors & brush sizes
* 🖥️ Better UI with icons

---

## 🙌 Acknowledgements

* MediaPipe by Google
* OpenCV community
---

## 📌 Author

**Shreya Singh**

---

