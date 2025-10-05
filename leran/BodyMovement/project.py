import cv2
import mediapipe as mp
import poseDetector as pd
import numpy as np

frame=cv2.VideoCapture(0)
detector=pd.poseDetector()
mpPose=mp.solutions.pose
mpdraw=mp.solutions.drawing_utils
start=0
stage="down"
counter=0
while True:
    success,image=frame.read()
    image=detector.findPose(image,False)
    landmarks=detector.findPosition(image,False)
    cv2.circle(image,(landmarks[12][1],landmarks[12][2]),15,(225,255,255),4)
    cv2.circle(image,(landmarks[12][1],landmarks[12][2]),10,(0,0,255),cv2.FILLED)
    # print(landmarks[0][1],landmarks[0][2])
    
    cv2.circle(image,(landmarks[14][1],landmarks[14][2]),15,(225,255,255),4)
    cv2.circle(image,(landmarks[14][1],landmarks[14][2]),10,(0,0,255),cv2.FILLED)
    
    cv2.circle(image,(landmarks[16][1],landmarks[16][2]),15,(225,255,255),4)
    cv2.circle(image,(landmarks[16][1],landmarks[16][2]),10,(0,0,255),cv2.FILLED)

    cv2.line(image,(landmarks[12][1],landmarks[12][2]),(landmarks[14][1],landmarks[14][2]),(255,255,255),3)
    cv2.line(image,(landmarks[16][1],landmarks[16][2]),(landmarks[14][1],landmarks[14][2]),(255,255,255),3)
    a=landmarks[12]
    b=landmarks[14]
    c=landmarks[16]

    radians=np.arctan2(c[2]-b[2],c[1]-b[1])-np.arctan2(a[2]-b[2],a[1]-b[1])
    angle=np.abs(radians*180.0/np.pi)


    cv2.putText(image,str(int(angle)),(40,40),cv2.FONT_HERSHEY_SIMPLEX, 1,(0,0,255),3)
    cv2.putText(image,str(int(counter)),(160,40),cv2.FONT_HERSHEY_SIMPLEX, 1,(0,0,255),3)


    if angle>160 and stage=="down":
        stage="up"
    if angle<40 and stage=="up":
        stage="down"
        counter+=1


    
    cv2.imshow("image",image)
    cv2.waitKey(1)