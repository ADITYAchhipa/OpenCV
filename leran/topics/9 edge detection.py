import cv2

img=cv2.imread(r"C:\Users\\adich\Pictures\Screenshots\Screenshot (2240).png",1)
img=cv2.resize(img,(1000,700))
img=cv2.Canny(img,400,400) # with increasing in the values detailing decreases
cv2.imshow("image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
