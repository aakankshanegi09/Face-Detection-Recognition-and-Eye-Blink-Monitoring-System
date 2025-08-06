from tkinter import *
from PIL import ImageTk, Image
import os

# Define the tkinter instance
root = Tk()
root.configure(background='#E8D5D0')

color_Title = '#5D0347'
color_IM_Labels = '#8E026C'
color_Buttons = '#0D47A1'
color_Exit = '#5D0347'

root.title("Home Page")

# Define the size of the tkinter frame
root.geometry("1500x844")
root.geometry('%dx%d+%d+%d' % (1500, 844, 5, 0))

img = Image.open('img/s1.jpg')
bg = ImageTk.PhotoImage(img)
label = Label(root, image=bg)
label.pack()

# ... (rest of your code)

# Load the image and create the label
img = Image.open('img/s1.jpg')
bg = ImageTk.PhotoImage(img)
label = Label(root, image=bg)

# Place the image label using grid
label.grid(row=0, columnspan=4, sticky=N+E+W+S, padx=5, pady=5)

# ... (rest of your widgets using grid)

root.mainloop()
# Define the working of the button
# ============= Load home page ===============
def function1():
    root.destroy()
    os.system("python Face_Detection_Single_Image_Count_Faces.py")

def function2():
    root.destroy()
    os.system("python Face_Detection_Multiple_Image_Count_Faces.py")

def function3():
    root.destroy()
    os.system("python Face_Detection_Webcam_Count_Faces.py")

def function4():
    root.destroy()
    os.system("python Face_Detection_Video_Count_Faces.py")

def function5():
    root.destroy()
    os.system("python createDatabase.py")

def function6():
    root.destroy()
    os.system("python capture_Record.py")

def function7():
    root.destroy()
    os.system("python training.py")

def function8():
    root.destroy()
    os.system("python recognition.py")

def function9():
    root.destroy()
    os.system("python Detect_Eyes_from_Single_Image.py")
def function10():
    root.destroy()
    os.system("python Detect_Eyes_from_Images.py")

def function11():
    root.destroy()
    os.system("python Detect_Eyes_From_webcam.py")

def function12():
    root.destroy()
    os.system("python Detect_Eye_From_Videos.py")

def function13():
    root.destroy()
    os.system("python About_Us.py")

def function14():
    root.destroy()
    os.system("python Technology_Stack.py")

def function15():
    root.destroy()
    os.system("python Flowchart.py")

def function16():
    root.destroy()
    os.system(r"C:\Users\icsynr\Desktop\AI-ML\MyProject\Project_Synopsis.pdf")

def function17():
    root.destroy()

Label(root, text=" FACE DETECTION, RECOGNITION AND EYE BLINK MONITORING SYSTEM ",font=("times new roman",18),fg="white",bg=color_Title,height=2).grid(row=0,rowspan=2,columnspan=4,sticky=N+E+W+S,padx=5,pady=5)

Label(root, text="Face Detection ",font=("times new roman",14),fg="white",bg=color_IM_Labels,height=1).grid(row=2, columnspan=4, sticky=N+E+W+S, padx=5, pady=5)

Button(root,text="Using Single Image & Count Faces",font=("times new roman",12),bg=color_Buttons,fg='white',command=function1).grid(row=3, column=0, columnspan=2, sticky=W+E+N+S, padx=5, pady=5)
Button(root,text="Using Multiple Images & Count Faces",font=("times new roman",12),bg=color_Buttons,fg='white',command=function2).grid(row=3, column=2, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)
Button(root,text="Webcam & Count Faces",font=("times new roman",12),bg=color_Buttons,fg='white',command=function3).grid(row=4, column=0, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)
Button(root,text="Using Video & Count Faces",font=("times new roman",12),bg=color_Buttons,fg='white',command=function4).grid(row=4, column=2, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)

Label(root, text="Face Recognition ",font=("times new roman",14),fg="white",bg=color_IM_Labels,height=1).grid(row=5, columnspan=4, sticky=N+E+W+S, padx=5, pady=5)

Button(root,text="Create/Reset Database",font=("times new roman",12),bg=color_Buttons,fg='white',command=function5).grid(row=6, column=0, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)
Button(root,text="Capture Record",font=("times new roman",12),bg=color_Buttons,fg='white',command=function6).grid(row=6, column=0, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)
Button(root,text="Train Model",font=("times new roman",12),bg=color_Buttons,fg='white',command=function7).grid(row=7, column=0, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)
Button(root,text="Recognize Face",font=("times new roman",12),bg=color_Buttons,fg='white',command=function8).grid(row=7, column=2, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)

Label(root, text="EYE DETECTION AND EYE BLINK MONITORING SYSTEM",font=("times new roman",14),fg="white",bg=color_IM_Labels,height=1).grid(row=8, columnspan=4, sticky=N+E+W+S, padx=5, pady=5)

Button(root,text="Using Single Image",font=("times new roman",12),bg=color_Buttons,fg='white',command=function9).grid(row=9, column=0, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)
Button(root,text="Using Multiple Images",font=("times new roman",12),bg=color_Buttons,fg='white',command=function10).grid(row=9, column=2, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)
Button(root,text="Using Webcam",font=("times new roman",12),bg=color_Buttons,fg='white',command=function11).grid(row=10, column=0, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)
Button(root,text="Using Video",font=("times new roman",12),bg=color_Buttons,fg='white',command=function12).grid(row=10, column=2, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)

Button(root,text="About Us",font=("times new roman",12),bg=color_Buttons,fg='white',command=function13).grid(row=11, column=0, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)
Button(root,text="Technology Stack",font=("times new roman",12),bg=color_Buttons,fg='white',command=function14).grid(row=11, column=2, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)
Button(root,text="Flowchart",font=("times new roman",12),bg=color_Buttons,fg='white',command=function15).grid(row=12, column=0, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)
Button(root,text="Generate pdf",font=("times new roman",12),bg=color_Buttons,fg='white',command=function16).grid(row=12, column=2, columnspan=2, sticky=N+E+W+S, padx=5, pady=5)

Button(root,text="Exit",font=('times new roman',15),bg=color_Exit,fg="white",command=function17).grid(row=13, columnspan=4, sticky=N+E+W+S, padx=5, pady=5)

root.mainloop()