import cv2

face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# capture frames from a camera
# cap = cv2.VideoCapture(r'C:\Users\Brij Pal\Videos\Computer Graphics\[2].mp4')
cap = cv2.VideoCapture(r'C:\Users\icsynr\Desktop\AI-ML\face_detection.mp4')
while 1:

	# reads frames from a camera
	ret, img = cap.read()

	# convert to gray scale of each frames
	gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
	# Detects faces of different sizes in the input image
	faces = face_cascade.detectMultiScale(gray, 1.3, 5)

	for (x,y,w,h) in faces:
		# To draw a rectangle in a face
		cv2.rectangle(img,(x,y),(x+w,y+h),(255,255,0),2)

		# font = cv2.FONT_HERSHEY_SIMPLEX
		# cv2.putText(img, "Face Counted :" + str(len(faces)), (100, 50), font, 1, (0, 255, 255), 2)

    # Display an image in a window
	cv2.imshow('img',img)

	# Wait for Esc key to stop
	if cv2.waitKey(1) == 27:
		break


# Close the window
cap.release()


# De-allocate any associated memory usage
cv2.destroyAllWindows()