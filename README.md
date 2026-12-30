# Python Camera Project — Hand Finger Counter & Addition

My first Python project! A real-time webcam computer vision app built with **OpenCV** and **MediaPipe** that detects up to two hands, counts the raised fingers on each hand, and adds them together live on screen.

## Live Demo

Try the browser-based webcam demo directly on GitHub Pages:

👉 **[Live Webcam Demo](https://sahara801.github.io/python-camera-project/)**

> **Note:** Allow camera access when prompted in your browser. All video processing runs locally on your device.

## Features

- **Real-time hand tracking** using MediaPipe `HandLandmarker` (`hand_landmarker.task`)
- **Two-hand finger counting** (supports 0–5 fingers per hand, including thumb detection)
- **Live addition display** — shows `a + b = sum` when two hands are visible, or `Show 2 hands` otherwise
- **Mirrored webcam view** with bounding boxes and per-hand finger counts
- **Browser demo** (`index.html`) powered by MediaPipe Tasks Vision JS so anyone can test it without installing Python

## Tech Stack

- **Python 3**
- **OpenCV** (`opencv-python`) — webcam capture and on-screen rendering
- **MediaPipe** (`mediapipe`) — 21-point hand landmark detection
- **HTML5 Canvas & MediaPipe JS** — for the GitHub Pages live web demo

## Project Structure

```text
python-camera-project/
├── camera.py              # Main Python webcam finger-counting & addition app
├── hand_landmarker.task   # MediaPipe HandLandmarker model file
├── requirements.txt       # Python dependencies
├── index.html             # Live browser demo (GitHub Pages)
├── .gitignore
└── README.md
```

## Getting Started (Run Locally)

1. **Clone the repository**
   ```bash
   git clone https://github.com/Sahara801/python-camera-project.git
   cd python-camera-project
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the script**
   ```bash
   python camera.py
   ```

4. **Quit**
   Press `q` in the camera window to exit.

## How It Works

1. Each webcam frame is flipped horizontally and converted from BGR to RGB for MediaPipe.
2. `HandLandmarker` detects up to 2 hands and returns 21 normalized 3D landmarks per hand.
3. `count_fingers(hand)` checks:
   - **Index, middle, ring, pinky:** fingertip landmark (`[8, 12, 16, 20]`) is higher (`y` is smaller) than the middle joint (`tip - 2`).
   - **Thumb:** distance from thumb tip (`4`) to pinky base (`17`) is greater than distance from thumb IP joint (`3`) to pinky base (`17`).
4. Detected hands are sorted left-to-right, boxed, labeled, and summed when two hands are in view.
