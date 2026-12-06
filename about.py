import tkinter as tk
from tkinter import *
from tkinter import messagebox


def start_about(root,show_open):

    def back_open():
          show_open()


    about_frame = Frame(root)
    about_frame.grid(row=0,column=0,sticky=NSEW)
    about_frame.config(bg="#142D4E")

    for i in range(4):
         about_frame.grid_columnconfigure(i, weight=1)
    
  

    logo_image2 = PhotoImage(file="bank_logo.png")
    logo_image2=logo_image2.subsample(20,20)
    logo_lebel=Label(about_frame,text=" NexNiro Bank",font=("Arial",18,"bold"),image=logo_image2,bg="#0272d4",fg="#f5f7fa",compound=LEFT,anchor=W)
    logo_lebel.grid(row=0,column=0,columnspan=4,padx=5,pady=(5),ipadx=5,ipady=1,sticky=EW)
    logo_lebel.image = logo_image2

    about_section = Frame(about_frame,bg="#142D4E")
    about_label = Label(about_section,text="    About Us    ",bg="#2563EB",fg="#F3F6FA",relief="raised",bd=6,font=("Arial",20,"bold"),anchor=W)
    about_label.grid(row=0,column=0,columnspan=2,pady=(15,20),padx=15,sticky=NW)
    about1 = Label(about_section,text="NexNiro Bank is a modern and user-friendly banking management system designed to make everyday banking operations easier and more\nconvenient. Our goal is to provide users with a smooth banking experience through a simple and organized interface.",bg="#142D4E",fg="#F3F6FA",font=("Segoe UI",15),anchor=W,justify=LEFT)
    about1.grid(row=1,column=0,columnspan=4,pady=(5,5),padx=15,sticky=NW)
    about2 = Label(about_section,text="Our system allows users to create accounts, securely log in, check balances, deposit and withdraw money,transfer funds, and view transaction\nhistory.We aim to make basic banking activities simple and accessible through technology.",bg="#142D4E",fg="#F3F6FA",font=("Segoe UI",15),anchor=W,justify=LEFT)
    about2.grid(row=2,column=0,columnspan=4,pady=(5,20),padx=15,sticky=NW)
    about_section.grid(row=1,column=0,columnspan=4,pady=20,padx=15,sticky=EW)

    dev_section = Frame(about_frame,bg="#142D4E")
    dev_label = Label(dev_section,text=" Devoloper Information ",bg="#2563EB",fg="#F3F6FA",relief="raised",bd=6,font=("Arial",20,"bold"),anchor=W)
    dev_label.grid(row=0,column=0,columnspan=2,pady=10,padx=15,sticky=NW)
    dev1 = Label(dev_section,text="Nirob Hasan ",bg="#142D4E",fg="#F3F6FA",font=("Segoe UI",18,"bold"),anchor=W,justify=LEFT)
    dev1.grid(row=1,column=0,pady=(5,5),padx=15,sticky=NW)
    dev2 = Label(dev_section,text="CSE Student|NITER",bg="#142D4E",fg="#F3F6FA",font=("Segoe UI",14),anchor=W,justify=LEFT)
    dev2.grid(row=2,column=0,pady=(5,5),padx=15,sticky=NW)
    dev3 = Label(dev_section,text="Developer of NexNiro Bank",bg="#142D4E",fg="#F3F6FA",font=("Segoe UI",10),anchor=W,justify=LEFT)
    dev3.grid(row=3,column=0,pady=(5,5),padx=15,sticky=NW)
    dev_section.grid(row=2,column=0,pady=20,padx=15,sticky=EW)

    contact_section = Frame(about_frame,bg="#142D4E")
    contact_label = Label(contact_section,text="    Contact Us    ",bg="#2563EB",fg="#F3F6FA",relief="raised",bd=6,font=("Arial",20,"bold"),anchor=W)
    contact_label.grid(row=0,column=0,columnspan=2,pady=10,padx=15,sticky=NW)
    contact1 = Label(contact_section,text="Phone    01995240270",bg="#142D4E",fg="#F3F6FA",font=("Segoe UI",15),anchor=W,justify=LEFT)
    contact1.grid(row=1,column=0,pady=(5,5),padx=15,sticky=NW)
    contact2 = Label(contact_section,text="Email    nhnirobhasan48@gmail.com",bg="#142D4E",fg="#F3F6FA",font=("Segoe UI",15),anchor=W,justify=LEFT)
    contact2.grid(row=2,column=0,pady=(5,5),padx=15,sticky=NW)
    contact3 = Label(contact_section,text="Linkdin   info",bg="#142D4E",fg="#F3F6FA",font=("Segoe UI",15),anchor=W,justify=LEFT)
    contact3.grid(row=3,column=0,pady=(5,5),padx=15,sticky=NW)
    contact_section.grid(row=2,column=3,pady=(20,10),padx=(50,10),sticky=EW)

    back_button=Button(about_frame,bg="#0272d4",fg="#f5f7fa",text="Back to Home",font=("Arial",18),width=15,command=back_open)
    back_button.grid(row=3,column=1,padx=(30,20),pady=15,sticky=E)

    return about_frame

     