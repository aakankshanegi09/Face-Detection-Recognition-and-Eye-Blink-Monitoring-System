import cv2
import os

list = ['img1.PNG', 'img2.PNG', 'img3.PNG', 'img4.PNG', 'img5.png', 'img6.png']
list1 = ['img7.PNG', 'img8.png']
for i in list:
    img = cv2.imread('Start_Images/' + i)
    cv2.imshow('Loading...', cv2.resize(img,(850, 500)))
    cv2.waitKey(1200)

for i in list1:
    img = cv2.imread('Start_Images/' + i)
    cv2.imshow('Loading...', cv2.resize(img, (850, 500)))  # cv2.resize(img,(900,677))
    cv2.waitKey(2000)

cv2.destroyAllWindows()
os.system("python My_Project_Interface.py")
