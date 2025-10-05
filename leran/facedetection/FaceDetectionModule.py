import mediapipe as mp
import cv2


class FaceDetector():
    def __init__(self,mindetectionconfidence=0.5):
        self.mindetectionconfidence=mindetectionconfidence

        self.mpDraw=mp.solutions.drawing_utils
        self.mpface=mp.solutions.face_detection
        self.face=self.mpface.FaceDetection(self.mindetectionconfidence)

    
    def findfaces(self,img,draw=True):



        img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
        self.result=self.face.process(img)
        img=cv2.cvtColor(img,cv2.COLOR_RGB2BGR)

        bboxes=[]

        if self.result.detections:
            for id,detection in enumerate(self.result.detections):

                # mpDraw.draw_detection(img,detection)  => use this to draw bounding box directly         
                
                
                # print(id,detection.location_data.relative_bounding_box)
                bboxClass=detection.location_data.relative_bounding_box
                # print(bboxClass)
                
                
                ih,iw,c=img.shape

                # bboxX=bboxClass.xmin*iw
                # bboxy=bboxClass.ymin*ih

                #  draw a bounding box
                bbox=int(bboxClass.xmin * iw),int(bboxClass.ymin * ih),\
                    int(bboxClass.width *iw),int(bboxClass.height*ih)
                bboxes.append([bbox,detection.score])
                if draw:
                    # cv2.rectangle(img,bbox,(255,0,255),2)  # normall box
                    img=self.designBox(img,bbox)
                    cv2.putText(img,f"{int(detection.score[0]*100)}%",(bbox[0],bbox[1]-20),cv2.FONT_HERSHEY_COMPLEX,1,(255,0,0),2)

        return img,bboxes          
        # mpDraw.draw_laxndmarks(img,result.detections,(255,0,0),5,cv2.FILLED)
    def designBox(self,img,bbox):
        x,y,w,h=bbox
        cv2.rectangle(img,bbox,(255,0,255),1)
        cv2.line(img,(x,y),(int(x+x/9),y),(255,0,255),3)
        cv2.line(img,(x,y),(x,int(y+x/9)),(255,0,255),3)

        cv2.line(img,(x+w,y),(int(x+w-x/9),y),(255,0,255),3)
        cv2.line(img,(x+w,y),(x+w,int(y+x/9)),(255,0,255),3)

        cv2.line(img,(x,y+h),(int(x+x/9),y+h),(255,0,255),3)
        cv2.line(img,(x,y+h),(x,int(y+h-x/9)),(255,0,255),3)

        cv2.line(img,(x+h,y+h),(int(x+w-x/9),y+h),(255,0,255),3)
        cv2.line(img,(x+h,y+h),(x+w,int(y+h-x/9)),(255,0,255),3)
        
        return img  


def main():
    frame=cv2.VideoCapture(0)
    detector=FaceDetector()
    while True:
        success,img = frame.read()
        img,bboxes=detector.findfaces(img)
        cv2.imshow("image",img)
        cv2.waitKey(1)






if __name__=="__main__":
    main()