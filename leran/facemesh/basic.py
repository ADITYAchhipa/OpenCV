import mediapipe as mp
import cv2
import time

# wht static image mode =false

frame=cv2.VideoCapture(0)
mpFaceMesh=mp.solutions.face_mesh
FaceMesh=mpFaceMesh.FaceMesh(max_num_faces=5)
mpDraw=mp.solutions.drawing_utils
drawspec=mpDraw.DrawingSpec(thickness=1,circle_radius=1)
ptime=0
while True:
    success,img=frame.read()
    img =cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    results=FaceMesh.process(img)
    img =cv2.cvtColor(img,cv2.COLOR_RGB2BGR)
    # print(results.multi_face_landmarks)
    if results.multi_face_landmarks:
        for faceLms in results.multi_face_landmarks:
            for lm in faceLms.landmark:
                # print(id,lm)
                ih,iw,c=img.shape
                x=int(lm.x*iw)
                y=int(lm.y*ih)
                print(x,y)
            mpDraw.draw_landmarks(img, faceLms, mpFaceMesh.FACEMESH_TESSELATION,drawspec,drawspec)


    ctime=time.time()
    fps=int(1/(ctime-ptime))
    ptime=ctime
    cv2.putText(img,str(fps),(40,40),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),3)
    cv2.imshow("image",img)

    cv2.waitKey(1)