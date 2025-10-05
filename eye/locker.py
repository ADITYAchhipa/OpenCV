import cv2
import mediapipe as mp
img =cv2.VideoCapture(0)
import pyautogui
hands=mp.solutions.hands.Hands()
counter=0
# hands=mphands.
while True:

    success,frame=img.read()
    cv2.imshow("image",frame)
        
    frame=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    results=hands.process(frame)
    frame=cv2.cvtColor(frame,cv2.COLOR_RGB2BGR)

    if results.multi_hand_landmarks and counter==0:
        pyautogui.keyDown("win")
        # pyautogui.keyDown("l")
        # pyautogui.keyUp("win")/
        # pyautogui.keyUp("l")
        counter+=1


    cv2.waitKey(1)