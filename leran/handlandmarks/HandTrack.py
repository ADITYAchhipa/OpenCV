import mediapipe as mp
import time
import cv2

img = cv2.VideoCapture(0)

mpHands=mp.solutions.hands
hands=mpHands.Hands(max_num_hands=2)

# format of input in hands function
# Hands( Static_image_mode=False,max_num_hands=2,min_detection_confidence=0.5,min_tracking_confidence=0.5)

mpdraw=mp.solutions.drawing_utils


ctime=0
ptime=0

while True:
    success,frame=img.read()
    frame=cv2.flip(frame,1)
    frame=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    result=hands.process(frame)
    frame=cv2.cvtColor(frame,cv2.COLOR_RGB2BGR)

    # print(result.multi_hand_landmarks)
    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:  # handLms contains all the landmarks of a hand
            
            for id , lm in enumerate(handLms.landmark):  # id is use to know which landmark and lm is the cordinate
                h,w,c=frame.shape # height width and opacity of a image

                cx=int(lm.x*w)
                cy=int(lm.y*h)

                print(id,cx,cy)


                # print(id,lm)
            # use to draw the landmarks
            mpdraw.draw_landmarks(frame,handLms,mpHands.HAND_CONNECTIONS)

    ctime=time.time()

    cv2.putText(frame,str(int((1/(ctime-ptime)))),(20,30),cv2.FONT_HERSHEY_PLAIN,(2),(255,0,255),5)

    ptime=ctime


    cv2.imshow("image",frame)
    cv2.waitKey(1)