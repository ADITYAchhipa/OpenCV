import mediapipe as mp
import cv2
import time




class poseDetector():
    def __init__(self, mode=False, smooth=True, detectionConfidence=0.5, trackingConfidence=0.5):
        self.mode = mode
        self.smooth = smooth
        self.detectionConfidence = detectionConfidence
        self.trackingConfidence = trackingConfidence

        self.mpPose = mp.solutions.pose
        self.pose = self.mpPose.Pose(static_image_mode=self.mode,
                                     smooth_landmarks=self.smooth,
                                     min_detection_confidence=self.detectionConfidence,
                                     min_tracking_confidence=self.trackingConfidence)
        # self.pose=self.mpPose.Pose(self.mode,self.smooth,self.trackingConfidence,self.detectionconfidence)
        self.mpDraw = mp.solutions.drawing_utils
        # self.mpdraw=mp.solutions.drawing_utils


    def findPose(self, img, draw=True):
        img = cv2.resize(img, (640, 480))
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.pose.process(imgRGB)
        if self.results.pose_landmarks:
            if draw:
                self.mpDraw.draw_landmarks(img, self.results.pose_landmarks, self.mpPose.POSE_CONNECTIONS)
        return img
    
    def findPosition(self,img,draw=True):
        lmList=[]
        if self.results.pose_landmarks:
        #  for poses in self.results.pose_landmarks:
            for id,lm in enumerate(self.results.pose_landmarks.landmark):
                    h,w,c=img.shape
                    x=int(lm.x*w)
                    y=int(lm.y*h)
                    lmList.append([id,x,y])
                    # print(id,x,y)
                    if draw:
                     cv2.circle(img,(x,y),10,(255,0,0),cv2.FILLED)
                    # print(id,lm)
        return lmList

def main():
    ctime=0
    ptime=0

    frame=cv2.VideoCapture(0)
    detector=poseDetector()
    while True:
        success,img =frame.read()
        img=detector.findPose(img,draw=False)
        lmlist=detector.findPosition(img,draw=False)

        if len(lmlist)!=0:
            # print(lmlist)
            cv2.circle(img,(lmlist[14][1],lmlist[14][2]),15,(0,0,255),cv2.FILLED)
        cv2.imshow("image",img)
        cv2.waitKey(1)
        ctime=time.time()
        fps=int(1/(ctime-ptime))
        cv2.putText(img,str(fps),(20,60),cv2.FONT_HERSHEY_SIMPLEX,2,(255,0,255),3)
        ptime=ctime



if __name__ == "__main__":
    main()