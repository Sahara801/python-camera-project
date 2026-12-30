# Python Camera Project — Hand Finger Counter & Addition

My first Python project! A real-time webcam app built with **OpenCV** and **MediaPipe** that detects two hands, counts the raised fingers on each hand, and adds them together on screen.

## Live Demo

👉 **[Try the Live Webcam Demo](https://sahara801.github.io/python-camera-project/)**

*(Allow camera access in your browser to test it.)*

## Features

- Detects up to **2 hands** in real time using your webcam
- Counts raised fingers on each hand (0–5)
- Draws a green box and finger count above each hand
- Displays `a + b = sum` when two hands are shown, or `Show 2 hands` otherwise

## Tech Stack

- **Python** (`OpenCV`, `MediaPipe`)
- **HTML / JS** (`index.html` for the GitHub Pages live preview)

## Project Files

- `camera.py` — Main Python script
- `hand_landmarker.task` — MediaPipe hand landmark model
- `requirements.txt` — Required Python packages
- `index.html` — Simple browser demo for GitHub Pages

## How to Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/Sahara801/python-camera-project.git
   cd python-camera-project
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the project**
   ```bash
   python camera.py
   ```

4. **Quit**
   Press `q` on your keyboard to close the camera window.
