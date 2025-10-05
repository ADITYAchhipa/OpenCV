import cv2

img=cv2.imread(r"C:\Users\\adich\Pictures\Screenshots\Screenshot (2240).png")
img=cv2.resize(img,(1000,600))
cv2.putText(img,str("My name is aditya"),(25,25),cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,255),3)

# for inverting the text
# cv2.putText(img,str("My name is aditya"),(25,25),cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,255),3,cv2.LINE_8,True)
cv2.imshow("image",img)
cv2.waitKey(0)