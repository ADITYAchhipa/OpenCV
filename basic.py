import cv2
import mediapipe as mp
import time
import numpy as np
mp_drawing = mp.solutions.drawing_utils
mp_pose=mp.solutions.pose



cap = cv2.VideoCapture(0)
counter=0
state="down"
with mp_pose.Pose(min_detection_confidence=0.5,min_tracking_confidence=0.5) as pose:

  
  while True:
   success, frame=cap.read()
   

   # recolor image to RGB
   image=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
   image.flags.writeable=False
   
   # make detection

   results= pose.process(image)

   # recolor back to BGR
   image.flags.writeable=True
   image=cv2.cvtColor(image,cv2.COLOR_RGB2BGR)

 
   # extract landmarks

   try:
    # print("hii")
    landmarks=results.pose_landmarks.landmark

   


    # get cordinates
    shoulder=[landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].x,landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].y]
    elbow=[landmarks[mp_pose.PoseLandmark.RIGHT_ELBOW.value].x,landmarks[mp_pose.PoseLandmark.RIGHT_ELBOW.value].y]
    wrist=[landmarks[mp_pose.PoseLandmark.RIGHT_WRIST.value].x,landmarks[mp_pose.PoseLandmark.RIGHT_WRIST.value].y]


    # print(landmarks[mp_pose.PoseLandmark.Left_shoulder.value].x)
    
    # a =[landmarks[mp_pose.PoseLandmarks.Left_shoulder.value].x,landmarks[mp_pose.poseLandmarks.Left_Shoulder.value].y]
    # b=[landmarks[mp_pose.PoseLandmarks.Left_elbow.value].x,landmarks[mp_pose.poseLandmarks.Left_elbow.value].y]
    # c=[landmarks[mp_pose.PoseLandmarks.Left_wrist.value].x,landmarks[mp_pose.poseLandmarks.Left_wrist.value].y]
    # calculate Angle

    a=np.array(shoulder)
    b=np.array(elbow)
    c=np.array(wrist)

    radians=np.arctan2(c[1]-b[1],c[0]-b[0])-np.arctan2(a[1]-b[1],a[0]-b[0])
    angle=np.abs(radians*180.0/np.pi)

    if angle>180.0:
     angle=360-angle

   

    # angle=calculateAngle(shoulder,elbow,wrist)

    # visualize angle

    cv2.putText(image,str(angle),tuple(np.multiply(elbow,[640,480]).astype(int)),
                cv2.FONT_HERSHEY_SIMPLEX,2,(0,0,0),2,cv2.LINE_AA)
    
   # curl counter logic
   
    if angle>160:
     state="down"
    #  print("lord\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\nlord")
    if angle<40 and state=="down":
     counter+=1; 
     state="up"
    #  print("lage\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\nlage")

    


   
   except:
    #  print("not found")
     pass
   

   #render curl counter
   # setup status box
   cv2.rectangle(image,(0,0),(225,73),(245,117,16),-1)

   #rep data
   cv2.putText(image,"REP",(15,12),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,0,0),1,cv2.LINE_AA)
   cv2.putText(image,str(counter),(10,60),cv2.FONT_HERSHEY_SIMPLEX,2,(255,255,255),1,cv2.LINE_AA)

   # stage data
   cv2.putText(image,"REP",(65,12),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,0,0),1,cv2.LINE_AA)
   cv2.putText(image,str(state),(60,60),cv2.FONT_HERSHEY_SIMPLEX,2,(255,255,255),1,cv2.LINE_AA)






   # render detection

   mp_drawing.draw_landmarks(image,results.pose_landmarks,mp_pose.POSE_CONNECTIONS,
                             mp_drawing.DrawingSpec(color=(245,117,66),thickness=2,circle_radius=2),
                             mp_drawing.DrawingSpec(color=(245,66,320),thickness=2,circle_radius=2))
   

   
   cv2.imshow("image",image)
   if cv2.waitKey(10)  &0xFF ==ord("q"):
    break

cap.release
cv2.destroyAllWindows
  


