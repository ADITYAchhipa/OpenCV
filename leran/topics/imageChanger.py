import os
import cv2
import numpy as np

listdir=os.listdir(r"C:\Users\adich\Documents\ml\images")
# print(listdir)
for name in listdir:
    path="C:\\Users\\adich\\Documents\\ml\\images\\"+name
    img=cv2.imread(path)
    img=cv2.resize(img,(1000,500))
    cv2.imshow("image",img)
    # print(path)
    cv2.waitKey(0)
cv2.destroyAllWindows()

# cv2.imshow("image",img)