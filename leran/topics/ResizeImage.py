import cv2
import numpy as np
import os

img=cv2.imread(r"C:\Users\\adich\Pictures\Screenshots\Screenshot (2240).png")
re_img=cv2.resize(img,(750,400))
h=np.hstack((re_img,re_img))
v=np.vstack((h,h))
cv2.imshow("image",v)
cv2.waitKey(2000)
cv2.destroyAllWindows()