# import linrary
import cv2
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

images = ['img1.jpg', 'img2.jpg','s2.jpg', 's3.jpg', 's4.jpg','s5.jpg','s6.jpg']
for i in images:
    img = cv2.imread("img/" + i)

    cv2.imshow('img', img)
    cv2.waitKey(0)

    # gray = cv2.cvtColor(img, cv2.COLOR_BGR@GRAY)

    faces = face_cascade.detectMultiScale(img, 1.29, 3)

    for (x, y, w, h) in faces:
        img = cv2.rectangle(img, (x,y), (x+w, y+h),(0,255,0),2)
        # img = cv2.circle(img, (x + int(w/2), y + int(h/2.4)),int(2*w/3.2), (0,255,0), 2)
    cv2.imshow('img', img)
    cv2.waitKey(0)

    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(img, "Face Counted :" + str(len(faces)),(100, 50), font, 1, (0, 255, 255),2)
    cv2.imshow('img', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

