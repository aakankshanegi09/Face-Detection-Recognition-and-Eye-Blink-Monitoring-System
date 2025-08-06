import cv2
# a = cv2.imread('s1.jpg')
# # print(a)
# cv2.imshow("Mywindows",a)
# cv2.waitKey(2000)
#
# b = cv2.imread("s2.jpg")
# cv2.imshow("Mywindow",b)
# cv2.waitKey(2000)
# cv2.destroyAllWindows()

# to change the filename and extension--------------------------
# a = cv2.imread("s4.jpg")
# print(a)
# cv2.imshow("mywindow", a)
# cv2.waitKey(0)
# cv2.imwrite("Students.png", a)
# cv2.destroyAllWindows()

# to crop images---------------------------------------
# load the image
# img = cv2.imread("s2.jpg")
#
# # display the original image
# cv2.imshow("Original Image", img)
# cv2.waitKey(0)
#
# # correct the cropping coordinates
# # cropped = img[y:y+h, x:x+w]
# cropped = img[138:187, 126:330]
# # cropped = img[110:116, 1000:691]
#
# # # display the cropped image
# cv2.imshow("cropped =", cropped)
# cv2.waitKey(0)
#
# # close all open cv windows
# cv2.destroyAllWindows()

# read multiple files-----------------------
import cv2
images = ['s1.jpg', 's2.jpg', 's3.jpg', 's4.jpg']
for i in images:
    img = cv2.imread(i)
    cv2.imshow("load image", img)
    cv2.waitKey(0)
cv2.destroyAllWindows()


