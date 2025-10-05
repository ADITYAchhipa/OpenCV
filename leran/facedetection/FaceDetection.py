import mediapipe as mp
import cv2

frame=cv2.VideoCapture(0)
mpDraw=mp.solutions.drawing_utils
mpface=mp.solutions.face_detection
face=mpface.FaceDetection()

while True:
    success,img = frame.read()
    img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    result=face.process(img)
    img=cv2.cvtColor(img,cv2.COLOR_RGB2BGR)

    if result.detections:
        for id,detection in enumerate(result.detections):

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
            cv2.rectangle(img,bbox,(255,0,255),2)

            cv2.putText(img,f"{int(detection.score[0]*100)}%",(bbox[0],bbox[1]-20),cv2.FONT_HERSHEY_COMPLEX,1,(255,0,0),2)


            
        # mpDraw.draw_laxndmarks(img,result.detections,(255,0,0),5,cv2.FILLED)

    cv2.imshow("image",img)
    cv2.waitKey(1)
