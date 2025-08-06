# 1. Import Library
import cv2
# from cv2 import *

# 2. Set Classifier
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# 3. Read the image
img = cv2.imread('s4.jpg')
cv2.imshow('img',img)
cv2.waitKey(0)


# 4. convert in Gray scale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Detect face co-orinates
faces = face_cascade.detectMultiScale(gray,1.29, 3)   # 1.29, 3

print(faces)

# # Draw rectangular Box
# for (x,y,w,h) in faces:
#     img = cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)
#
# print("Number of faces:",len(faces))
# cv2.imshow('img',img)
# cv2.waitKey(0)
#
#
# cv2.destroyAllWindows()