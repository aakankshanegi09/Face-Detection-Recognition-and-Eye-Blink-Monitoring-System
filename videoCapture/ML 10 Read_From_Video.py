# import cv2
# # 1 Open Video
# Video = cv2.VideoCapture(r'C:\Users\icsynr\Desktop\AI-ML\college.mp4')
# # 2 A loop to Read each frames
# while True:
# #     3 read frames (ret (T/F), frame = image)
#     ret, frames = Video.read()
# #     4 True/False
# #     5 show frames
#     print(ret)
#     if ret == True:
#         cv2.imshow("Show Video",  frames)
#     else:
#         break
#
# #     6 Exit point from loop
#     if cv2.waitKey(1) == 27:
#         break
# #
# # 7 close camera
# Video.release()
# # 8 close all windows
# cv2.destroyAllWindows()

import cv2

# Load the pre-trained face detection model
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Initialize the webcam
cap = cv2.VideoCapture(0)

while True:
    # Capture frame-by-frame
    ret, frame = cap.read()

    # Convert the frame to grayscale for face detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces in the frame
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    # Display the number of faces detected
    print(f'Number of faces: {len(faces)}')

    # Draw rectangles around the detected faces
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

    # Display the resulting frame
    cv2.imshow('Face Detection', frame)

    # Break the loop when 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the webcam and close all windows
cap.release()
cv2.destroyAllWindows()