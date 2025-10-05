import cv2
import numpy as np
img1=cv2.imread(r"C:\Users\\adich\Pictures\Screenshots\Screenshot (2240).png",1)  # colored image
img2=cv2.imread(r"C:\Users\\adich\Pictures\Screenshots\Screenshot (2240).png",-1)
img3=cv2.imread(r"C:\Users\\adich\Pictures\Screenshots\Screenshot (2240).png",0)  # black and white

# print (img1.shape)  # it shows height width and pixels
# print (img2.shape)
# print (img3.shape)
img1=cv2.resize(img1,(500,400))
img2=cv2.resize(img2,(500,400))
img3=cv2.resize(img3,(500,400))

# img=np.hstack((img1,img2,img3))
cv2.imshow("image1",img1)
cv2.imshow("image2",img2)
cv2.imshow("image3",img3)

cv2.waitKey(0)
cv2.destroyAllWindows()