import warnings
warnings.filterwarnings("ignore", category=UserWarning, module='google.protobuf.symbol_database')

import cv2
import mediapipe as mp
import pyautogui
import ctypes
# Initialize webcam
cap = cv2.VideoCapture(0)

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()

# Counter to ensure the lock action is performed only once
counter = 0

while True:
    success, frame = cap.read()
    if not success:
        break
    
    # Convert the frame to RGB for processing
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)
    
    # Convert the frame back to BGR for displaying
    frame_bgr = cv2.cvtColor(frame_rgb, cv2.COLOR_RGB2BGR)
    
    if results.multi_hand_landmarks:
        print("Hand detected")
        if counter == 0:
            print("Locking system")
            break

    # Display the frame
    cv2.imshow("Hand Detection", frame_bgr)
    
    # Break the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the webcam and close all OpenCV windows

cap.release()
ctypes.windll.user32.LockWorkStation()
cv2.destroyAllWindows()
