from tkinter import *
import os
from datetime import datetime;

root=Tk()
root.configure(background='#E8D5D0')

color_Title = '#5D0347'
color_IM_Labels = '#8E026C'
color_Buttons = '#0D47A1'
color_Exit = '#5D0347'
def function1():
    os.system("python mask.py")

def function2():
    root.destroy()

Button(root,text="Face detection with mask",font=("times new roman",12),bg=color_Buttons,fg='white',command=function1).grid(row=3, column=0, columnspan=2, sticky=W+E+N+S, padx=5, pady=5)

Button(root,text="Exit",font=('times new roman',15),bg=color_Exit,fg="white",command=function2).grid(row=13, columnspan=4, sticky=N+E+W+S, padx=5, pady=5)
root.mainloop()