# virtual-hand-mouse
Air Gesture Mouse  - Control Your Cursor with Hand Movements

# Hand Gesture Virtual Mouse

Control your computer mouse with hand gestures using only your webcam. Built with Python, OpenCV, MediaPipe, NumPy and PyAutoGUI.

## How It Works

1. The webcam captures each frame and mirrors it horizontally like a mirror.
2. MediaPipe detects the hand and its 21 landmarks in real time.
3. The index fingertip (landmark 8) position is mapped from camera coordinates to the full screen, then smoothed to remove jitter.
4. PyAutoGUI moves the cursor to that position.
5. The distance between the index tip (8) and thumb tip (4) is measured. When they pinch together, the program performs a left click. A latch makes one pinch fire only one click.

## Install the Libraries

Run this in your terminal:

```bash
pip install opencv-python mediapipe numpy pyautogui
```

## Run the Program

The code works in any Python IDE or editor (VS Code, PyCharm, IDLE, etc.). Open `hand_mouse.py` and run it, or use the terminal:

```bash
python hand_mouse.py 
```

## Gestures

| Gesture | Action |
|---|---|
| Move the index finger | Move the mouse cursor |
| Pinch thumb + index finger together | Left click |
| Press `q` in the video window | Close the program |

## 📺 YouTube

**Subscribe to TechWithAQK YouTube channel** for more projects and tutorials.

