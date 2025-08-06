import cv2
# flow chart of face detection
list = ['img1.png', 'img2.png', 'img3.png', 'img4.png', 'img5.png','img6.png','img7.png', 'img8.png']

for i in list:
    img = cv2.imread('flowchart/' +i)
    cv2.imshow('flowchart', cv2.resize(img,(850, 500)))
    cv2.waitKey(2000)
img = cv2.imread('flowchart/img9.png')
cv2.imshow('flowchart', cv2.resize(img,(850,500)))
cv2.waitKey(0)
cv2.destroyAllWindows()


# flowchart of eye detection
list = ['img1.png', 'img2.png', 'img3.png', 'img4.png', 'img5.png','img6.png','img7.png', 'img8.png','img9.png', 'img10.png', 'img11.png','img12.png','img13.png']

for i in list:
    img = cv2.imread('flowcharteye/' +i)
    cv2.imshow('flowchart', cv2.resize(img,(850, 500)))
    cv2.waitKey(2000)
img = cv2.imread('flowcharteye/img14.png')
cv2.imshow('flowchart', cv2.resize(img,(850,500)))
cv2.waitKey(0)
cv2.destroyAllWindows()

