import cv2
import mediapipe as mp
import poseDetector as PD

frame=cv2.VideoCapture(0)
detector=PD.
while True:
    SUCCESS,image=frame.read()
    cv2.imshow("IMAGE",image)
    cv2.waitKey(1)