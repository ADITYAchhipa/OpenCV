import mediapipe as mp
import cv2
import math
import HabdTrackinModule as hm
import time
import ctypes
import numpy as np
from ctypes import cast,POINTER 
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

device=AudioUtilities.GetSpeakers()
interface=device.Activate(
IAudioEndpointVolume._iid_,CLSCTX_ALL,None)
volume=cast(interface,POINTER(IAudioEndpointVolume))
volumeRange=volume.GetVolumeRange()
minvol=volumeRange[0]
maxvol=volumeRange[1]

frame=cv2.VideoCapture(0)
detector=hm.HandTracking(min_detection_confidence=0.1,min_tracking_confidence=0.1)
ptime=0
# len=0
while True:
    success,img = frame.read()
    img=detector.HandTrack(img)
    landmarks=detector.LandmarksDetector(img)
   
    if len(landmarks)!=0:
        # print(landmarks)
        cv2.circle(img,(landmarks[4][0],landmarks[4][1]),10,(255,0,255),cv2.FILLED)
        cv2.circle(img,(landmarks[8][0],landmarks[8][1]),10,(255,0,255),cv2.FILLED)
        cv2.line(img,(landmarks[8][0],landmarks[8][1]),(landmarks[4][0],landmarks[4][1]),(255,0,255),10)
        length=int(math.hypot((landmarks[8][0]-landmarks[8][1]),(landmarks[4][0]-landmarks[4][1])))
        # RANGE 130 250
        # if length<=130:
        # set_volume(50)
        # print("Current Volume:", get_volume())
        # set_volume(0.5)  # Set volume to 50%
        # print("New Volume:", gets_volume())

       

        # volume.GetMute()
        volume.GetMasterVolumeLevel()
        # print(volume.GetVolumeRange())
        # volume.SetMasterVolumeLevel(.0,None)
        
        # print(length)

        vol=np.interp(length,[50,200],[minvol,maxvol])
        volBar=np.interp(length,[50,200],[400,150])
        # print(vol)
        volume.SetMasterVolumeLevel(vol,None)

        cv2.rectangle(img,(50,150),(85,400),(0,255,0),3)
        cv2.rectangle(img,(50,int(volBar)),(85,400),(0,255,0),cv2.FILLED)



    ctime=time.time()
    fps=1/(ctime-ptime)
    ptime=ctime

    cv2.putText(img,str(int(fps)),(20,40),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),3)
    cv2.imshow("image",img)
    cv2.waitKey(1)