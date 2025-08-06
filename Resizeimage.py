import cv2

# img = cv2.imread(r'C:\Users\Brij Pal\Desktop\New\Many_Faces.png')
img = cv2.imread('img/teacher.jpg')
# print(img)
cv2.imshow('ORIGIONAL IMAGE', img)
cv2.waitKey(0)
# print(img.shape)

# print(img)

# h = img.shape[0]
# w = img.shape[1]
# c = img.shape[2]

h, w, c = img.shape
print(h, w)

# resize = cv2.resize(img, (300,300))
# cv2.imshow('Resize IMAGE', resize)
# cv2.waitKey(0)

# resize = cv2.resize(img, (3*w//4,3*h//4))
resize = cv2.resize(img, (int(3*w/4),int(3*h/4)))
#
cv2.imshow('Resized IMAGE', resize)
cv2.waitKey(0)

print(img.shape)
x,y = 10,10
h,w,z = img.shape
print(h,w)
x1,y1 = x+int(w/2), y+int(h/2)
print(x1,y1)

cropped = img[150:350, 380:600]
cropped = img[y:y+h,x:x+w]
cropped = img[y:y1,x:x1]

cv2.imshow("Cropped", cropped)
cv2.waitKey(0)

cv2.destroyAllWindows()