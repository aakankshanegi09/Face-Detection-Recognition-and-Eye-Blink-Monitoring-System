from tkinter import *
# from playsound import playsound
import os
from datetime import datetime;

root=Tk()
# root.iconbitmap('P2GO_desk.ico')
# Gray Colors #B3B4BE  , #E07229, #8C6F60, #BFAB8E, #8F9B9A
root.configure(background='#E8D5D0') #"white"

color_Title = '#5D0347'#0E6A70'
color_IM_Labels = '#8E026C' #'#F71B1B'
color_Buttons = '#0D47A1'  #'#A40C64'
color_Exit = '#5D0347'

def function1():
    os.system("python facedetect.py")

def function2():
    os.system("python Face_Detect_From_Multiple_Images.py")

def function3():
    os.system("python Detect_Faces_from_Webcam.py")

def function4():
    os.system("python Face_Detect_From_Video.py")


def function5():
    os.system("python Face_Detection_Single_Image_Count_Faces.py")


def function6():
    os.system("python Face_Detection_Multiple_Image_Count_Faces.py")

def function7():
    os.system("python Face_Detection_Webcam_Count_Faces.py")

def function8():
    os.system("python Face_Detection_Video_Count_Faces.py")

def function9():
    root.destroy()
root.title(" ")
# root.title("Age, Gender and Expression Detection")

Label(root, text=" FACE DETECTION ",font=("times new roman",22),fg="white",bg=color_Title,height=2).grid(row=0,rowspan=2,columnspan=4,sticky=N+E+W+S,padx=5,pady=5)

Label(root, text="Face Detection using Image, Video and Live Video",font=("times new roman",20),fg="white",bg=color_IM_Labels,height=2).grid(row=3,rowspan=2,columnspan=4,sticky=N+E+W+S,padx=5,pady=5)
Button(root,text="Face Detection Using Single Image",font=("times new roman",20),fg='white', bg=color_Buttons, command=function1).grid(row=5,column=0, columnspan=2,sticky=W+E+N+S,padx=5,pady=5)
Button(root,font=("times new roman",20),bg=color_Buttons,fg='white',text="Face Detection Using multiple Images",command=function2).grid(row=5,column=2, columnspan=2,sticky=W+E+N+S,padx=5,pady=5)
Button(root,text="Face Detection Using Webcam",font=("times new roman",20),bg=color_Buttons,fg='white',command=function3).grid(row=7,column=0, columnspan=2,sticky=W+E+N+S,padx=5,pady=5)
Button(root,text="Face Detection Using Video",font=("times new roman",20),bg=color_Buttons,fg='white',command=function4).grid(row=7,column=2, columnspan=2,sticky=W+E+N+S,padx=5,pady=5)

Label(root, text="Face Detection & Count Number Of Faces",font=("times new roman",20),fg="white",bg=color_IM_Labels,height=2).grid(row=8,rowspan = 1,columnspan=4,sticky=N+E+W+S,padx=5,pady=5)
Button(root,text="Face Detection Using Single Image & Count Faces",font=("times new roman",20),bg=color_Buttons,fg='white',command=function5).grid(row=9,column =0, columnspan=2,sticky=W+E+N+S,padx=5,pady=5)
Button(root,text="Face Detection Using Multiple Images & Count Faces",font=("times new roman",20),bg=color_Buttons,fg='white',command=function6).grid(row=9,column=2, columnspan=2,sticky=N+E+W+S,padx=5,pady=5)

Button(root,text="Face Detection Using Webcam & Count Faces",font=("times new roman",20),bg=color_Buttons,fg='white',command=function7).grid(row=10,column=0, columnspan=2,sticky=N+E+W+S,padx=5,pady=5)
Button(root,text="Face detection Using Video & Count Faces",font=("times new roman",20),bg=color_Buttons,fg='white',command=function8).grid(row=10,column=2, columnspan=2,sticky=N+E+W+S,padx=5,pady=5)

Button(root,text="Exit",font=('times new roman',20),bg=color_Exit,fg="white",command=function9).grid(row=11,columnspan=4,sticky=N+E+W+S,padx=5,pady=5)

root.mainloop()