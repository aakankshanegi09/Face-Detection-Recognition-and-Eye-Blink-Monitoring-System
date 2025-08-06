# import module from tkinter for UI
from tkinter import *
import os
from datetime import datetime;

# creating instance of TK

root = Tk()

root.configure(background="white")


# root.geometry("300x300")
def function1():
    os.system("python facedetect.py")

def function2():
    os.system("python Face_Detect_From_Multiple_Images.py")

def function3():
    os.system("python Detect_Faces_from_Webcam.py")

def function4():
    os.system("python Face_Detect_From_Video.py")

def function5():
    os.system("python Face_Detection_Single_Image_Count_Faces.py ")

def function6():
    os.system("python Face_Detection_Multiple_Image_Count_Faces.py ")

def function7():
    os.system("python Face_Detection_Webcam_Count_Faces.py")

def function8():
    os.system("python Face_Detection_Video_Count_Faces.py")

def function9():
    root.destroy()



# setting title for the window
root.title("AUTOMATIC FACE RECOGNITION SYSTEM USING Database")

# creating a text label
Label(root, text="AUTOMATIC FACE RECOGNITION SYSTEM", font=("times new roman", 20), fg="white", bg="maroon",
      height=2).grid(row=0, rowspan=2, columnspan=2, sticky=N + E + W + S, padx=5, pady=5)

# creating first button
Button(root, text="Face Detection with Single Image", font=("times new roman", 20), bg="#001F49", fg='white',
       command=function1).grid(row=2, columnspan=2, sticky=W + E + N + S, padx=5, pady=5)

# creating Second button
Button(root, text="Face Detection with Multiple Images", font=("times new roman", 20), bg="#001F49", fg='white',
       command=function2).grid(row=4, columnspan=2, sticky=W + E + N + S, padx=5, pady=5)

# creating Third button
Button(root, text="Face Detection with Webcam", font=("times new roman", 20), bg="#001F49", fg='white', command=function3).grid(
    row=6, columnspan=3, sticky=N + E + W + S, padx=5, pady=5)

# creating Fourth button
Button(root, text="Face Detection with Video", font=('times new roman', 20), bg="#001F49", fg="white",
       command=function4).grid(row=8, columnspan=2, sticky=N + E + W + S, padx=5, pady=5)

# creating fifth button
Button(root, text="Face Detection with single Image & Count Faces", font=('times new roman', 20), bg="#001F49", fg="white",
       command=function5).grid(row=10, columnspan=2, sticky=N + E + W + S, padx=5, pady=5)

# creating sixth button
Button(root, text="Face Detection with Multiple Image & Count Faces", font=('times new roman', 20), bg="#001F49", fg="white",
       command=function6).grid(row=12, columnspan=2, sticky=N + E + W + S, padx=5, pady=5)

# creating seventh button
Button(root, text="Face Detection with Webcam & Count Faces", font=('times new roman', 20), bg="#001F49", fg="white",
       command=function7).grid(row=14, columnspan=2, sticky=N + E + W + S, padx=5, pady=5)

# creating eight button
Button(root, text="Face Detection with video & Count Faces", font=('times new roman', 20), bg="#001F49", fg="white",
       command=function8).grid(row=16, columnspan=2, sticky=N + E + W + S, padx=5, pady=5)

# creating ninth button
Button(root, text="Exit", font=('times new roman', 20), bg="maroon", fg="white", command=function9).grid(row=18,
                                                                                                         columnspan=2,sticky=N + E + W + S,
                                                                                                         padx=5, pady=5)
root.mainloop()
