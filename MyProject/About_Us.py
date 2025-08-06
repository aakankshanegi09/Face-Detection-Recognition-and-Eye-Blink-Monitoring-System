import cv2
list = ['about0.png','about1.png','about2.png']

for i in list:
    img = cv2.imread('About_Us/' +i)
    cv2.imshow('AboutUs', cv2.resize(img,(850, 500)))
    cv2.waitKey(2000)
img = cv2.imread('About_Us/about4.png')
cv2.imshow('AboutUs', cv2.resize(img,(850,500)))
cv2.waitKey(0)

cv2.destroyAllWindows()