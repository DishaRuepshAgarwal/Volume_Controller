# 🎚️ Volume Tracker using Hand Gestures

A Python-based computer vision project that allows users to control their system volume using hand gestures. The project uses a webcam to detect hand landmarks with MediaPipe and OpenCV, calculates the distance between the thumb and index finger, and adjusts the system volume accordingly using Pycaw.

---

## 📌 Features

- 🎥 Real-time hand tracking using a webcam
- ✋ Detects thumb and index finger positions
- 🔊 Controls Windows system volume with finger gestures
- 📊 Displays current volume level on the screen
- ⚡ Smooth and responsive volume adjustment

---

## 🛠️ Technologies Used

- Python 3.x
- OpenCV
- MediaPipe
- NumPy
- Pycaw
- Comtypes

---

## 📂 Project Structure

```
VolumeControl/
│── main.py
│── README.md
│── requirements.txt (optional)
│── venv/
```

---

## 📥 Installation

### 1. Clone or Download the Project

```bash
git clone <repository-url>
```

Or download the ZIP file and extract it.

---

### 2. Create a Virtual Environment

```bash
py -m venv venv
```

---

### 3. Activate the Virtual Environment

#### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

#### Windows Command Prompt

```cmd
venv\Scripts\activate.bat
```

---

### 4. Install Required Libraries

```bash
pip install opencv-python
pip install mediapipe==0.10.14
pip install numpy
pip install pycaw==20230407
pip install comtypes
```

---

## ▶️ Running the Project

Run the following command:

```bash
python main.py
```

The webcam will open automatically.

---

## 🎮 How It Works

1. The webcam captures live video.
2. MediaPipe detects the hand and identifies hand landmarks.
3. The distance between the thumb tip and index finger tip is calculated.
4. This distance is mapped to the system's volume range.
5. Pycaw updates the Windows master volume in real time.
6. A volume bar and percentage are displayed on the screen.

---

## 📷 Gesture Used

| Gesture | Action |
|----------|--------|
| Thumb and Index Finger Close Together | Decrease Volume |
| Thumb and Index Finger Far Apart | Increase Volume |

---

## 📋 Requirements

- Windows Operating System
- Python 3.10 or later
- Webcam

---

## 📦 Required Python Packages

```text
opencv-python
mediapipe==0.10.14
numpy
pycaw==20230407
comtypes
```

---

## 🚀 Future Improvements

- Add mute/unmute gesture.
- Display gesture recognition confidence.
- Add GUI with gesture instructions.
- Support brightness control.
- Support multiple hand gestures.
- Cross-platform compatibility.

---

## 👩‍💻 Author

**Disha Rupesh Agarwal**

MIT World Peace University (MIT-WPU)

---

## 📄 License

This project is created for educational and learning purposes.