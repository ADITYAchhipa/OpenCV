import mediapipe as mp
import time
import cv2

class HandTracking():
    def __init__(self,Static_image_mode=False,max_num_hands=2,min_detection_confidence=0.5,min_tracking_confidence=0.5):
        self.Static_image_mode=Static_image_mode
        self.max_num_hands=max_num_hands
        self.min_detection_confidence=min_detection_confidence
        self.min_tracking_confidence=min_tracking_confidence



        self.mpHands=mp.solutions.hands
        self.hands=self.mpHands.Hands(max_num_hands=2)
        self.mpdraw=mp.solutions.drawing_utils





    def HandTrack(self,frame,draw=True):
        frame=cv2.flip(frame,1)
        frame=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
        self.result=self.hands.process(frame)
        frame=cv2.cvtColor(frame,cv2.COLOR_RGB2BGR)

        # print(result.multi_hand_landmarks)
        if self.result.multi_hand_landmarks:
            for self.handLms in self.result.multi_hand_landmarks:  # handLms contains all the landmarks of a hand
                
                # use to draw the landmarks
                self.mpdraw.draw_landmarks(frame,self.handLms,self.mpHands.HAND_CONNECTIONS)
        return frame
    

    def LandmarksDetector(self,frame):
        landmarks=[]
        if self.result.multi_hand_landmarks:
            for self.handLms in self.result.multi_hand_landmarks:
                for id ,lm in enumerate(self.handLms.landmark):  # id is use to know which landmark and lm is the cordinate
                    h,w,c=frame.shape # height width and opacity of a image
                    cx=int(lm.x*w)
                    cy=int(lm.y*h)
                    landmarks.append([cx,cy])
                    # print(id,cx,cy)
                    # print(id,lm)
        return landmarks

        
                
   
def main():

    ctime=0
    ptime=0

    img = cv2.VideoCapture(0)
    tracker=HandTracking()
    while True:
        success,frame=img.read()
        frame=cv2.flip(frame,1)
        frame=tracker.HandTrack(frame)
        landmark=tracker.LandmarksDetector(frame)

        if len(landmark)!=0:
             print(landmark)
        ctime=time.time()
        cv2.putText(frame,str(int((1/(ctime-ptime)))),(20,30),cv2.FONT_HERSHEY_PLAIN,(2),(255,0,255),5)
        ptime=ctime


        cv2.imshow("image",frame)
        cv2.waitKey(1)


if __name__ =="__main__":
    main()