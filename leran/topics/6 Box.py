import cv2

img=cv2.imread(r"C:\Users\\adich\Pictures\Screenshots\Screenshot (2240).png")
img=cv2.resize(img,(1000,500))
cv2.line(img,(400,55),(470,55),(255,0,0),3)
cv2.line(img,(400,55),(400,120),(255,0,0),3)
cv2.line(img,(400,120),(470,120),(255,0,0),3)
cv2.line(img,(470,55),(470,120),(255,0,0),3)
cv2.imshow("image",img)
cv2.waitKey(0)