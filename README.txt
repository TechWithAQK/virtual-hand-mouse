================================================================
 HAND GESTURE VIRTUAL MOUSE
 Control your computer mouse with hand gestures using your webcam
================================================================

Built with Python, OpenCV, MediaPipe, NumPy and PyAutoGUI.


----------------------------------------------------------------
 HOW IT WORKS
----------------------------------------------------------------
1. The webcam captures each frame and mirrors it horizontally.
2. MediaPipe detects the hand and its 21 landmarks in real time.
3. The index fingertip (landmark 8) is mapped from camera
   coordinates to the full screen, then smoothed to remove jitter.
4. PyAutoGUI moves the cursor to that position.
5. The distance between the index tip (8) and thumb tip (4) is
   measured. When they pinch together, the program left-clicks.
   A latch makes one pinch fire only one click.


----------------------------------------------------------------
 INSTALL THE LIBRARIES
----------------------------------------------------------------
Run this in your terminal:

   pip install opencv-python mediapipe numpy pyautogui


----------------------------------------------------------------
 RUN THE PROGRAM
----------------------------------------------------------------
The code works in any Python IDE or editor (VS Code, PyCharm,
IDLE, etc.). Open hand_mouse.py and run it, or use the terminal:

   python hand_mouse.py


----------------------------------------------------------------
 GESTURES
----------------------------------------------------------------
Move the index finger .......... move the mouse cursor
Pinch thumb + index together ... left click
Press "q" in the video window .. close the program


----------------------------------------------------------------
 YOUTUBE
----------------------------------------------------------------
Subscribe to TechWithAQK YouTube channel for more projects
and tutorials.
