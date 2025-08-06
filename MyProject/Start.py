#Import all the necessary libraries
from tkinter import *
from PIL import ImageTk, Image
import os

#Define the tkinter instance
# win= Toplevel()
win = Tk()
win.title("Start Page")
#Define the size of the tkinter frame
win.geometry("830x500")
win.geometry('%dx%d+%d+%d' % (830, 500, 90, 10))
img =Image.open('Start_Images/bg.png')
bg = ImageTk.PhotoImage(img)
label = Label(win, image=bg)
label.pack()
# label.place(x = 0,y = 0)
#Define the working of the button

#========Load Start page=================
def my_command():
   # text.config(text= "You have clicked Me...")
   win.destroy()
   os.system("python loading.py")

#Import the image using PhotoImage function
click_btn= PhotoImage(file='start.png')

#Let us create a label for button event
img_label= Label(image=click_btn)

#Let us create a dummy button and pass the image
btnUsingImg= Button(win, image=click_btn,command = my_command, borderwidth=0) #,highlightthickness=0, padx=0, pady=0
btnUsingImg.pack(pady=30)
btnUsingImg.place(x=365, y=365)

# text = Label(win, text= "demooooo")
# text.pack(pady=30)
# text.place(x=70,y=70)

win.mainloop()