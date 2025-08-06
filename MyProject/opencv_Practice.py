# how to read, write and show images in openCv
import cv2
# to read image
img = cv2.imread('img/s4.jpg',-1)
print(img)

# to show image
cv2.imshow('imgage', img)

k = cv2.waitKey(0)

if k == 27:
   cv2.destroyAllWindows()
elif k == ord('s'):
     cv2.imwrite('lena_copy.png',img)
     cv2.destroyAllWindows()




# import cv2
# cap = cv2.VideoCapture(r'C:\Users\icsynr\Desktop\AI-ML.mp4')
# while(True):
#     ret, frame = cap.read()
#
#     # gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#     # cv2.imshow('frame', gray)
#     cv2.imshow('frame',frame)
#
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break
#
# cap.release()
# cv2.destroyAllWindows()