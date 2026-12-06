import tkinter as tk
from tkinter import *
from tkinter import messagebox
import json
import dashboard


filename = "database.json"



def read_data(acc_no,passs,root,open_frame,clear_entry):
    if(not acc_no or not passs):
        messagebox.showerror(message="Invalid Input. Please fill in all fields")
        return
    
    if len(acc_no)!=6:
        messagebox.showerror(message="Invalid Account Number. Account number must be 6 digit")
        return
    try:
        with open(filename,"r") as f:
            account_info=json.loads(f.read())
    except FileNotFoundError:
        messagebox.showerror(message="Error,\nDatabase not found")
        return
    except json.JSONDecodeError:
        messagebox.showerror(message="Database error.\nUnable to read data.\nDatabase maybe corrupted")
        return


    for ac_no in account_info:
        if ac_no==acc_no:
            if account_info[ac_no]["password"]==passs:
                clear_entry()
                messagebox.showinfo(message="Login Successful")
                dashboard.start_dashboard(root,ac_no,open_frame) 
            else:
                messagebox.showerror(message="Login Failed. Incorrect Password")                
            return
    messagebox.showerror(message="Login Failed. Account doesn't exists")

   
    

 

def start_login(root,show_open,open_frame):

    def back_open():
        clear_entry()
        show_open()

    def clear_entry():
        account_entry.delete(0,END)
        pass_entry.delete(0,END)

    login_frame = Frame(root)
    login_frame.grid(row=0,column=0,sticky=NSEW)
    login_frame.config(bg="#142D4E")

    login_frame.grid_columnconfigure(0, weight=1)
    login_frame.grid_rowconfigure(0, weight=1)

    login_container = Frame(login_frame,background="#033566",width=650,height=700)
    
    login_container.place(relx=0.5,rely=0.5,anchor="center")

    login_container.pack_propagate(False)

    logo_image2 = PhotoImage(file="bank_logo.png")
    logo_image2=logo_image2.subsample(20,20)
    logo_lebel=Label(login_container,text=" NexNiro Bank",font=("Arial",18,"bold"),image=logo_image2,bg="#0272d4",fg="#f5f7fa",compound=LEFT,anchor=W)
    logo_lebel.pack(padx=5,pady=(30,20),ipadx=5,ipady=1,side=TOP,fill=X)
    logo_lebel.image = logo_image2
    
    login_label = Label(login_container,text="LOGIN TO ACCOUNT",bg="#2563EB",fg="#F3F6FA",relief="raised",bd=8,font=("Arial",20,"bold"))
    login_label.pack(pady=(20,20),side="top",ipadx=75,ipady=15)

    enter_frame = Frame(login_container,bg="#033566",height=400)
    enter_frame.pack(pady=(20,0),fill=(X))
    enter_frame.pack_propagate(False)
    

    account_number=Label(enter_frame,text="Account Number ",font=("Arial",15,"bold"),fg="#F3F6FA",bg="#2563EB",relief="raised",bd=2)
    account_number.grid(row=0,column=0,pady=(40,10),padx=(40,10),ipadx=20,sticky=W)
    account_entry = Entry(enter_frame,width=30,font=("Arial",12))
    account_entry.grid(row=0,column=1,padx=20,pady=(40,10),sticky=W,ipady=2)

    password=Label(enter_frame,text="Password ",font=("Arial",15,"bold"),fg="#F3F6FA",bg="#2563EB",relief="raised",bd=2)
    password.grid(row=1,column=0,pady=(40,5),padx=(40,10),ipadx=50,sticky=W)
    pass_entry = Entry(enter_frame,width=30,font=("Arial",12),show="*")
    pass_entry.grid(row=1,column=1,padx=20,pady=(40,0),sticky=W,ipady=2)

    show_password=BooleanVar(value=False)
    def show_pass():
        if show_password.get()==True:
            pass_entry.config(show="")
        else:
            pass_entry.config(show="*")   

    show_pass_checkbutton=Checkbutton(enter_frame,bg="#033566",fg="#F3F6FA",activebackground="#033566",activeforeground="#F3F6FA",selectcolor="#0272d4",text="show password",variable=show_password,command=show_pass)
    show_pass_checkbutton.grid(row=2,column=1,sticky=E,pady=(5,20),padx=(5,30))

    login_button = Button(login_container,text="Log in",
                          font=("Arial",20,"bold"),width=8,height=1,
                          activebackground="#5c99fa",activeforeground="#F3F6FA",
                          relief="raised",bd=6,command=lambda:read_data(account_entry.get(),pass_entry.get(),root,open_frame,clear_entry))
    
    login_button.pack(pady=(90,10),padx=(0,65))
    back_button=Button(login_container,text="Back",width=5,font=("Arial",10,"bold"),command=back_open,activebackground="#5c99fa",activeforeground="#F3F6FA",relief="raised",bd=3)
    back_button.pack(padx=(0,65),pady=5)

    return login_frame

     