import mediapipe as mp
import cv2
import time
mpPose=mp.solutions.pose
pose=mpPose.Pose()

mpdraw=mp.solutions.drawing_utils

# frame=cv2.VideoCapture("C:\Epic Games\Free Fire MAX 2024-05-26 00-20-52.mp4")
frame=cv2.VideoCapture(0)
ctime=0
ptime=0

while True:

    
    success,img =frame.read()
    img=cv2.resize(img,(640,480))

    ctime=time.time()
    fps=int(1/(ctime-ptime))
    cv2.putText(img,str(fps),(20,60),cv2.FONT_HERSHEY_SIMPLEX,2,(255,0,255),3)
    ptime=ctime

    img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    results=pose.process(img)
    img=cv2.cvtColor(img,cv2.COLOR_RGB2BGR)

    # print(results.pose_landmarks)

    if results.pose_landmarks:

        # for poses in results.pose_landmarks:
        for id,lm in enumerate(results.pose_landmarks.landmark):
            h,w,c=img.shape
            x=int(lm.x*w)
            y=int(lm.y*h)
            print(id,x,y)
            cv2.circle(img,(x,y),10,(255,0,0),cv2.FILLED)
            # print(id,lm)
        mpdraw.draw_landmarks(img,results.pose_landmarks,mpPose.POSE_CONNECTIONS)
        print(results.pose_landmarks)


    cv2.imshow("image",img)
    cv2.waitKey(1)
    