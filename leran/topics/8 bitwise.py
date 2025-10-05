import cv2
import numpy as np
img1=cv2.imread(r"C:\Users\\adich\Pictures\Screenshots\Screenshot (2240).png",1)  # colored image
img2=cv2.imread(r"C:\Users\\adich\Pictures\Screenshots\Screenshot (2240).png",1)
# success,img2=img2.read()
img1=cv2.resize(img1,(500,500))
img2=cv2.resize(img2,(500,500))
img=cv2.bitwise_and(img1,img2) # give white color only at the position at which both images white color is present
img=cv2.bitwise_or(img1,img2) # give white color only at the position at which both images white color is present in any one
img=cv2.bitwise_xor(img1,img2) # give white color only at the position at which both images white color is present in any one
img=cv2.bitwise_not(img1) # give white color only at the position at which both images white color is present in any one

img=np.hstack((img1,img2,img))
cv2.imshow("image",img)
cv2.waitKey(0)