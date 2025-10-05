import mediapipe as mp
import cv2
import time

# wht static image mode =false
class FaceMesh():
    def __init__(self,StaticMode=False,maxFaces=2,minDetectionConfidence=0.5,minTrackingConfidence=0.5):
        self.StaticMode=StaticMode
        self.maxFaces=maxFaces
        self.minDetectionConfidence=minDetectionConfidence
        self.minDetectionConfidence=minDetectionConfidence



        
        
        
        
        self.mpFaceMesh=mp.solutions.face_mesh
        self.FaceMesh=self.mpFaceMesh.FaceMesh(max_num_faces=5)
        self.mpDraw=mp.solutions.drawing_utils
        self.drawspec=self.mpDraw.DrawingSpec(thickness=1,circle_radius=1)
   
   
    def FindFaceMesh(self,img,draw=True):
        img =cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
        self.results=self.FaceMesh.process(img)
        img =cv2.cvtColor(img,cv2.COLOR_RGB2BGR)
        # print(results.multi_face_landmarks)
        faces=[]
        if self.results.multi_face_landmarks:
            
            for faceLms in self.results.multi_face_landmarks:
                if draw:
                    self.mpDraw.draw_landmarks(img, faceLms, self.mpFaceMesh.FACEMESH_TESSELATION,self.drawspec,self.drawspec)
                
                face=[]
                for id,lm in enumerate(faceLms.landmark):
                    # print(id,lm)
                    ih,iw,c=img.shape
                    x=int(lm.x*iw)
                    y=int(lm.y*ih)
                    face.append([x,y])
                    # print(x,y)
                faces.append(face)
        return img,faces

   
   

def main():
    ptime=0
    frame=cv2.VideoCapture(0)
    detector=FaceMesh()
    while True:

        success,img=frame.read()
        img,faces = detector.FindFaceMesh(img)
        if len(faces)!=0:
            print(faces)
        ctime=time.time()
        fps=int(1/(ctime-ptime))
        ptime=ctime
        cv2.putText(img,str(fps),(40,40),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),3)
        cv2.imshow("image",img)

        cv2.waitKey(1)





if __name__ =="__main__":
    main()
