"""
Hand Gesture Virtual Mouse
=========================
Control your computer mouse with hand gestures using your webcam.

- Move the index finger  -> move the cursor
- Pinch thumb + index    -> left click
- Press "q" in the video window -> quit

Dependencies: opencv-python, mediapipe, numpy, pyautogui

Subscribe to TechWithAQK YouTube channel for more projects.
"""

import math
import cv2
import numpy as np
import mediapipe as mp
import pyautogui

# ---------------------------------------------------------------------------
# Tunable settings
# ---------------------------------------------------------------------------
CAM_WIDTH = 640
CAM_HEIGHT = 480
MAX_HANDS = 1
DETECTION_CONFIDENCE = 0.7
TRACKING_CONFIDENCE = 0.7
SMOOTHENING = 3          # higher = slower but smoother cursor movement
CLICK_THRESHOLD = 0.03   # pinch distance (normalized) below which a click fires
X_REGION = (0.1, 0.9)    # usable camera x-range mapped to the screen
Y_REGION = (0.1, 0.9)    # usable camera y-range mapped to the screen

# MediaPipe helpers
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    max_num_hands=MAX_HANDS,
    min_detection_confidence=DETECTION_CONFIDENCE,
    min_tracking_confidence=TRACKING_CONFIDENCE,
)

# Screen size and camera
screen_w, screen_h = pyautogui.size()
cap = cv2.VideoCapture(0)
cap.set(3, CAM_WIDTH)
cap.set(4, CAM_HEIGHT)

# Cursor smoothing state
prev_x, prev_y = 0, 0
curr_x, curr_y = 0, 0
clicked = False  # latch so one pinch = one click (no double click)


def main() -> None:
    global prev_x, prev_y, curr_x, curr_y, clicked

    while True:
        success, img = cap.read()
        if not success:
            break

        # Mirror the image so movement feels like looking into a mirror
        img = cv2.flip(img, 1)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(img_rgb)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Draw the hand skeleton on the frame
                mp_draw.draw_landmarks(
                    img, hand_landmarks, mp_hands.HAND_CONNECTIONS
                )

                # Landmark 8 = index fingertip, 4 = thumb tip
                index_tip = hand_landmarks.landmark[8]
                thumb_tip = hand_landmarks.landmark[4]

                # Map camera coordinates -> full screen coordinates
                target_x = np.interp(index_tip.x, X_REGION, [0, screen_w])
                target_y = np.interp(index_tip.y, Y_REGION, [0, screen_h])

                # Exponential smoothing to avoid jitter
                curr_x = prev_x + (target_x - prev_x) / SMOOTHENING
                curr_y = prev_y + (target_y - prev_y) / SMOOTHENING

                pyautogui.moveTo(curr_x, curr_y)
                prev_x, prev_y = curr_x, curr_y

                # Pinch detection: distance between index and thumb tips
                distance = math.dist(
                    (index_tip.x, index_tip.y),
                    (thumb_tip.x, thumb_tip.y),
                )

                if distance < CLICK_THRESHOLD:
                    if not clicked:
                        pyautogui.click()
                        clicked = True
                        # Green feedback circle on the fingertip
                        cx = int(index_tip.x * img.shape[1])
                        cy = int(index_tip.y * img.shape[0])
                        cv2.circle(img, (cx, cy), 15, (0, 255, 0), cv2.FILLED)
                else:
                    clicked = False

        cv2.imshow("Hand Mouse", img)

        # Press "q" to exit
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
