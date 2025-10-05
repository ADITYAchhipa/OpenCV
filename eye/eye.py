import cv2
import mediapipe as mp

img=cv2.VideoCapture(0)    
while True:
    success,frame=img.read()
    
    cv2.imshow("image",frame)
    
    cv2.waitKey(1)