import cv2
list = ['img1.png', 'img2.png', 'img3.png', 'img4.png', 'img5.png']

for i in list:
    img = cv2.imread('Tech_Stack/' +i)
    cv2.imshow('TechStack', cv2.resize(img,(850, 500)))
    cv2.waitKey(2000)
img = cv2.imread('Tech_Stack/img6.png')
cv2.imshow('TechStack', cv2.resize(img,(850,500)))
cv2.waitKey(0)

cv2.destroyAllWindows()