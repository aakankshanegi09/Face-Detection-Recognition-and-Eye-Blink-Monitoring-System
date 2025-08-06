import cv2

face_classifier = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

def face_extractor(img):

    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    faces = face_classifier.detectMultiScale(gray,1.3,5)

    if faces is():
        return None

    for(x,y,w,h) in faces:
        cropped_face = img[y:y+h, x:x+w]
    return cropped_face

cap = cv2.VideoCapture(0)
count = 0
while True:
    ret, frame = cap.read()
    if face_extractor(frame) is not None:
        count+=1
        crop1 = face_extractor(frame)
        # face = cv2.resize(crop1,(120,120))
        # face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

        file_name_path = 'DataSet/user'+str(count)+'.jpg'     #  Dataset/user1.jpg
        # file_name_path1 = 'DataSet/frame'+str(count)+'.jpg'
        # print(file_name_path)
        # print(file_name_path1)

        cv2.imwrite(file_name_path,crop1)
        # cv2.imwrite(file_name_path1,frame)

        cv2.putText(crop1,str(count),(50,50),cv2.FONT_HERSHEY_COMPLEX,.6,(0,255,0),2)
        cv2.imshow('Face Cropper',crop1)
    else:
        print("Face not Found")
        pass

    if cv2.waitKey(1)==27 or count==30:
        break
    # font = cv2.FONT_HERSHEY_SIMPLEX
    # cv2.putText(cap, "Face Counted :" + str(len()), (100, 50), font, 1, (0, 255, 255), 2)
    # cv2.imshow('img', cap)
    # cv2.waitKey(0)

cap.release()

cv2.destroyAllWindows()
print('Collecting Samples Completed!!!')