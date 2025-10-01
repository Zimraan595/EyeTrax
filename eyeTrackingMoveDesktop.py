import time

import keyboard
from eyetrax import GazeEstimator, run_9_point_calibration
import cv2
import pyautogui

pyautogui.FAILSAFE = False

# Create estimator and calibrate
estimator = GazeEstimator()
run_9_point_calibration(estimator)

# Save model
estimator.save_model("gaze_model.pkl")

# Load model
estimator = GazeEstimator()
estimator.load_model("gaze_model.pkl")

cap = cv2.VideoCapture(0)

startTime = time.time()
trackEyes = True

while True:
    if keyboard.is_pressed("1+2+9+0"):
        trackEyes = True
    elif keyboard.is_pressed("1+2+9"):
        trackEyes = False

    if trackEyes:
        # Extract features from frame
        ret, frame = cap.read()
        features, blink = estimator.extract_features(frame)

        # Predict screen coordinates
        if features is not None and not blink:
            x, y = estimator.predict([features])[0]
            print(f"Gaze: ({x:.0f}, {y:.0f})")
            # pyautogui.moveTo(x, y)
            if time.time() - startTime > 1:
                startTime = time.time()
                if x < 1920 * 1/4:
                    pyautogui.hotkey('ctrl', 'win', 'left')
                elif x > 1920 * 3/4:
                    pyautogui.hotkey('ctrl', 'win', 'right')
