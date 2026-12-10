import ctypes

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except:
    pass

import tkinter as tk
from tkinter import *
import main
import create
import login
import about
import transection


def show_open():
    open_frame.tkraise()
    
def show_create():
    create_frame.tkraise()

def show_login():
    login_frame.tkraise()

def show_about():
    about_frame.tkraise()

transection.initialize_transection()

root=Tk()
root.config(bg="#142D4E")
root.geometry("1000x700")
root.resizable(True,True)
root.title("NexNiro Bank")
icon=PhotoImage(file="bank_logo.png")
root.iconphoto(True,icon)
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)

open_frame = Frame(root,bg="#142D4E")
open_frame.grid(row=0,column=0,sticky=NSEW)

logo_image = PhotoImage(file="bank_logo.png")
logo_image=logo_image.subsample(15,15)
logo_lebel=Label(open_frame,text="  NexNiro Bank ",bg="#0272d4",fg="#f5f7fa",font=("Arial",30,"bold"),image=logo_image,compound=LEFT)
logo_lebel.grid(row=0,column=0,padx=30,pady=20,ipadx=15,ipady=10,sticky=NW)

aboutsection_frame=Frame(open_frame,background="#142D4E")
about_button=Button(aboutsection_frame,text="About & Contact",width=18,fg="#f5f7fa",bg="#0272d4",activebackground="#0abcf2",font=("Arial",10,"bold"),command=show_about)
about_button.grid(row=0,column=0,padx=5,pady=5)
aboutsection_frame.grid(row=0,column=1,padx=(5,5),pady=10,sticky=NE)

text_frame=Frame(open_frame,background="#142D4E")
headline_label = Label(text_frame,text="Banking Made Smarter",background="#142D4E",fg="#f5f7fa",font=("Georgia",50,"bold"))
headline_label.grid(row=0,column=0,padx=15,pady=(40,0),ipadx=15,ipady=10,sticky=NW)
tagline_label = Label(text_frame,text="Your Money, Your Control, Your Future.",background="#142D4E",fg="#f5f7fa",font=("Segoe UI",20))
tagline_label.grid(row=1,column=0,padx=15,pady=0,ipadx=15,ipady=10,sticky=NW)
subline_label = Label(text_frame,text="Experience a smarter, simpler and more convenient way to manage your money.",background="#142D4E",fg="#f5f7fa",font=("Segoe UI",15,"italic"))
subline_label.grid(row=2,column=0,padx=15,pady=0,ipadx=15,ipady=10,sticky=NW)
text_frame.grid(row=1,column=0,pady=30,padx=15,sticky=NW)

illustrate_image=PhotoImage(file="banking_photo.png")
illustrate_image=illustrate_image.subsample(12,12)
image_label = Label(open_frame,image=illustrate_image)
image_label.grid(row=1,column=1,rowspan=3,padx=15,pady=15,sticky=NSEW)

button_frame = Frame(open_frame,background="#142D4E")
create_button=Button(button_frame,text="Create Account",width=15,font=("Arial",15,"bold"),bg="#0272d4",fg="#f5f7fa",command=show_create,activebackground="#f5f7fa",activeforeground="#080807")
create_button.grid(row=0,column=0,padx=35,pady=10,sticky=W)
login_button=Button(button_frame,text="Login",width=10,font=("Arial",15,"bold"),fg="#f5f7fa",bg="#0272d4",command=show_login,activebackground="#f5f7fa",activeforeground="#080807")
login_button.grid(row=0,column=1,padx=15,pady=10,sticky=W)
button_frame.grid(row=4,column=0,padx=15,pady=30,sticky=W)

create_frame=create.start_create(root,main.save_info,show_open,show_login)
login_frame = login.start_login(root,show_open,open_frame)
about_frame= about.start_about(root,show_open)

show_open()

root.mainloop()



  





