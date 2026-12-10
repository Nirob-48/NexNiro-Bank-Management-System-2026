
import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import transection



def start_create(root,save_info,show_open,show_login):

    create_account_frame=Frame(root)
    create_account_frame.config(bg="#142D4E")
    create_account_frame.grid(row=0,column=0,sticky=NSEW)
  

    def back_open():
         clear_entry()
         show_open()

    def clear_entry():
          name_entry.delete(0,END)
          age_entry.delete(0,END)
          phone_entry.delete(0,END)
          email_entry.delete(0,END)
          deposit_entry.delete(0,END)
          pass_entry.delete(0,END)
          cpass_entry.delete(0,END)
          profession_combobox.set("")
          accounttype_combobox.set("")
          gender_value.set("Male")    

    def create_account():       
    
        name = name_entry.get()
        age = age_entry.get()
        phone = phone_entry.get()
        email = email_entry.get()
        profession = profession_combobox.get()
        gender = gender_value.get()
        balance = deposit_entry.get()
        account_type = accounttype_combobox.get()
        password = pass_entry.get()
        confirm_password = cpass_entry.get()
        
        account_type_depsit={
             "Savings Account":500,
             "Current Account":1000,
             "Student Account":100,
             "Fixed Deposit Account":10000
        }

        
        if(not name or not age or not phone or not email
            or not profession or not gender or not balance 
            or not account_type or not password  or not confirm_password):
                 
                messagebox.showerror(title="Error!!",message="You didnt fill all the field. Please fill in all required fields.")
                return

        if not name.replace(" ","").isalpha(): #is alpha cant support spaces
             messagebox.showerror(title="Invalid Name",message="Name must contain albhabets only. Please fix it")
             return  

        try:
             age=int(age)
        except ValueError:
             messagebox.showerror(title="Invalid input",message="Age must be a whole number. Please fix it")
             return 
        
        if(age<18):
             messagebox.showerror(title="Invalid age",message="You must be atleast 18 for Creating a Bank account")
             return
        if len(phone) != 11 or not phone.startswith("01") or not phone.isdigit():
            messagebox.showerror(title="Invalid phone number",message="Enter a valid phone number.")
            return
        if "@" not in email or "." not in email:
            messagebox.showerror(title="Invalid email",message="Enter a valid email address.")
            return
        try:
             balance=float(balance)
        except ValueError:
             messagebox.showerror(title="Invalid input",message="Balance must be a numeric number. Please fix it")
             return
        if(balance<0):
            messagebox.showerror(title="Invalid balance",message="Balance can't be negative")
            return
        
        minimum_balance=float(account_type_depsit[account_type])

        if(balance<minimum_balance):
             messagebox.showerror(title="Unacceptable Balance",message=f"Minimum Initial Deposit for {account_type} is {minimum_balance} $")
             return
        if len(password)<8 or len(password)>12:
             messagebox.showerror(title="Unacceptable password",message="Password must be within 8 to 12 characters")
             return
        if not password==confirm_password:
            messagebox.showerror(title="Invalid password",message="Password doesn't match")
            return
            
             
        acc_no = save_info(name,age,phone,email,profession,gender,balance,account_type,password)      
            
        messagebox.showinfo(message=f"All accounts saved successfully!.\nYour Account Number is {acc_no}")  
        clear_entry()  
        show_login()
    

    for i in range(7):
        create_account_frame.grid_columnconfigure(i,weight=1)

    logo_image2 = PhotoImage(file="bank_logo.png")
    logo_image2=logo_image2.subsample(20,20)
    logo_lebel=Label(create_account_frame,text=" NexNiro Bank",font=("Arial",18,"bold"),image=logo_image2,bg="#0272d4",fg="#f5f7fa",compound=LEFT,anchor=W)
    logo_lebel.grid(row=0,column=0,columnspan=7,padx=5,pady=(5,10),ipadx=5,ipady=1,sticky=EW)
    logo_lebel.image = logo_image2

    lebel=Label(create_account_frame,text="CREATE ACCOUNT",font=("Arial",20,"bold"),fg="#F3F6FA",bg="#2563EB",padx=20,pady=10,relief="raised",bd=10)
    lebel.grid(row=1,column=0,columnspan=7,pady=(10,10),sticky=(E,W),padx=15)

    personal_info=Label(create_account_frame,text="Personal Information",font=("Arial",15,"bold"),fg="#F3F6FA",bg="#1e7ee6",relief="raised",bd=6)
    personal_info.grid(row=2,column=0,sticky=W,padx=50,pady=(20,10))

    name_lebel=Label(create_account_frame,text="Full Name ",font=("Arial",12),fg="#F3F6FA",bg="#0554a8",height=1)
    name_lebel.grid(row=3,column=0,padx=50,pady=10,sticky=(E,W))
    name_entry=Entry(create_account_frame,width=40)
    #name_entry.insert(0,"Nirob Hasan")
    name_entry.grid(row=3,column=1,columnspan=2,sticky=W,ipady=2,pady=10)

    age_lebel=Label(create_account_frame,text="Age",font=("Arial",12),fg="#F3F6FA",bg="#0554a8",height=1)
    age_lebel.grid(row=3,column=3,padx=(20,0),pady=10,sticky=(E,W))
    age_entry=Entry(create_account_frame,width=20)
    #age_entry.insert(0,"18")
    age_entry.grid(row=3,column=4,padx=(20,0),sticky=W,ipady=2,pady=10)

    phone_lebel=Label(create_account_frame,text="Phone Number ",font=("Arial",12),fg="#F3F6FA",bg="#0554a8",height=1)
    phone_lebel.grid(row=4,column=0,padx=50,pady=10,sticky=(E,W))
    phone_entry=Entry(create_account_frame,width=40)
    #phone_entry.insert(0,"01995240270")
    phone_entry.grid(row=4,column=1,columnspan=2,sticky=W,ipady=2,pady=10)

    email_lebel=Label(create_account_frame,text="Email",font=("Arial",12),fg="#F3F6FA",bg="#0554a8",height=1)
    email_lebel.grid(row=4,column=3,padx=(20,0),pady=10,sticky=(E,W))
    email_entry=Entry(create_account_frame,width=45)
    #email_entry.insert(0,"nhnirobhasan48@gmail.com")
    email_entry.grid(row=4,column=4,padx=(20,0),sticky=W,ipady=2,pady=10)

    var=StringVar()
    var.set("")
    profession_lebel=Label(create_account_frame,text="Profession ",font=("Arial",12),fg="#F3F6FA",bg="#0554a8",height=1)
    profession_lebel.grid(row=5,column=0,padx=50,pady=10,sticky=(E,W))
    profession_combobox =ttk.Combobox(create_account_frame,values=["Student","Teacher","Govt.Employee","Private Employee","Doctor","Bussinessman","Freelancer","Other"],textvariable=var,state="readonly",width=25)
    profession_combobox.grid(row=5,column=1,pady=10,sticky=W)


    gender_lebel=Label(create_account_frame,text="Gender",font=("Arial",12),fg="#F3F6FA",bg="#0554a8",height=1)
    gender_lebel.grid(row=5,column=3,padx=20,pady=10,sticky=(E,W))

    gender_frame = Frame(create_account_frame, bg="#142D4E")
    gender_value=StringVar(value="Male")

    gender_radiobutton1=Radiobutton(gender_frame,text="Male",variable=gender_value,value="Male",fg="#F3F6FA",bg="#142D4E",selectcolor="#0a0a0a",activebackground="#142D4E",activeforeground="#F3F6FA")
    gender_radiobutton1.grid(row=0,column=0,padx=5,pady=10,sticky=W)
    gender_radiobutton2=Radiobutton(gender_frame,text="Female",variable=gender_value,value="Female",fg="#F3F6FA",bg="#142D4E",selectcolor="#0a0a0a",activebackground="#142D4E",activeforeground="#F3F6FA")
    gender_radiobutton2.grid(row=0,column=1,padx=5,pady=10,sticky=W)
    gender_radiobutton3=Radiobutton(gender_frame,text="Other",variable=gender_value,value="Other",fg="#F3F6FA",bg="#142D4E",selectcolor="#0a0a0a",activebackground="#142D4E",activeforeground="#F3F6FA")
    gender_radiobutton3.grid(row=0,column=2,padx=5,pady=10,sticky=W)

    gender_frame.grid(row=5, column=4, columnspan=3, sticky=W,padx=5)


    account_info=Label(create_account_frame,text="Account Information",font=("Arial",15,"bold"),fg="#fafcff",bg="#1e7ee6",relief="raised",bd=6)
    account_info.grid(row=6,column=0,sticky=W,padx=50,pady=(30,10))

    var1=StringVar()
    var1.set("")
    accounttype_lebel=Label(create_account_frame,text="Account Type ",font=("Arial",12),fg="#F3F6FA",bg="#0554a8",height=1)
    accounttype_lebel.grid(row=7,column=0,padx=50,pady=10,sticky=(E,W))
    accounttype_combobox =ttk.Combobox(create_account_frame,values=["Savings Account","Current Account","Student Account","Fixed Deposit Account"],textvariable=var1,state="readonly",width=25)
    accounttype_combobox.grid(row=7,column=1,pady=10,sticky=W)

    deposit_lebel=Label(create_account_frame,text="Initial Deposit ($)",font=("Arial",12),fg="#F3F6FA",bg="#0554a8",height=1)
    deposit_lebel.grid(row=8,column=0,padx=50,pady=10,sticky=(E,W))
    deposit_entry=Entry(create_account_frame,width=20)
    #deposit_entry.insert(0,"5000")
    deposit_entry.grid(row=8,column=1,columnspan=2,sticky=W,ipady=2,pady=10)


    security_info=Label(create_account_frame,text="Security Information",font=("Arial",15,"bold"),fg="#F3F6FA",bg="#1e7ee6",relief="raised",bd=6)
    security_info.grid(row=6,column=3,sticky=W,padx=(20,0),pady=(30,10))

    show_password=BooleanVar(value=False)
    def show_pass():
        if show_password.get()==True:
            pass_entry.config(show="")
            cpass_entry.config(show="")
        else:
            pass_entry.config(show="*")
            cpass_entry.config(show="*") 

    
    pass_lebel=Label(create_account_frame,text="Create Password",font=("Arial",12),fg="#F3F6FA",bg="#0554a8",height=1)
    pass_lebel.grid(row=7,column=3,padx=20,pady=10,sticky=(E,W))
    password_entry_frame=Frame(create_account_frame,bg="#142D4E")
    pass_entry=Entry(password_entry_frame,width=40,show="*")
    #pass_entry.insert(0,"12345678")
    pass_entry.grid(row=0,column=0,columnspan=2,sticky=W,pady=10)
    show_pass_checkbutton=Checkbutton(password_entry_frame,bg="#142D4E",fg="#F3F6FA",activebackground="#142D4E",activeforeground="#F3F6FA",selectcolor="#0272d4",text="show password",variable=show_password,command=show_pass)
    show_pass_checkbutton.grid(row=0,column=2,sticky=W,pady=10,padx=5)
    password_entry_frame.grid(row=7,column=4,columnspan=2,sticky=W,pady=10,ipady=2)

    cpass_lebel=Label(create_account_frame,text="Confirm Password",font=("Arial",12),fg="#F3F6FA",bg="#0554a8",height=1)
    cpass_lebel.grid(row=8,column=3,padx=20,pady=10,sticky=(E,W))
    cpass_entry=Entry(create_account_frame,width=40,show="*")
    #cpass_entry.insert(0,"12345678")
    cpass_entry.grid(row=8,column=4,columnspan=2,sticky=W,pady=10,ipady=2)



    button_frame=Frame(create_account_frame,bg="#142D4E") 
    submit_button=Button(button_frame,text="Submit",height="1",width="10",font=("Arial",15,"bold"),command=create_account,activebackground="#5c99fa",activeforeground="#F3F6FA",relief="raised",bd=6)
    submit_button.grid(row=0,column=0,padx=10)
    back_button=Button(button_frame,text="Back",width=5,font=("Arial",10,"bold"),command=back_open,activebackground="#5c99fa",activeforeground="#F3F6FA",relief="raised",bd=3)
    back_button.grid(row=0,column=1,padx=15)
    button_frame.grid(row=9,column=1,columnspan=3,pady=30,padx=50)
    


    return create_account_frame
  