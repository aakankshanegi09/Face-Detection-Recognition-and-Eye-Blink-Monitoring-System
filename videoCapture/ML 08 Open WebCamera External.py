# 1. open internal/external camera
# 2. Frames Read

import cv2

camera = cv2.VideoCapture(1)   # open camera

while True:    # infinite loop
    _,img = camera.read()   # read frames (image, boolean value True/False)
    # print(ret)
    cv2.imshow('Live Video',img)  # Show image/Frame

    if cv2.waitKey(1) == 97:  # eacape key for exit
        break

camera.release()  # Close the Camera
cv2.destroyAllWindows()  # close windows