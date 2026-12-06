import json

from tkinter import *
from tkinter import messagebox
import edit_profile as ep
import change_pass

filename="database.json"

def start_profile(root,ac_no,show_dashboard,refresh_name):
    with open(filename, "r") as f:
          
          data = json.loads(f.read())
    balance = float(data[str(ac_no)]["balance"])
    
    profile_frame = Frame(root,bg="#142D4E")
    profile_frame.grid(row=0,column=0,sticky=NSEW)
    
    for i in range(8):
        profile_frame.columnconfigure(i,weight=1)   
    
    profile_container = Frame(profile_frame,bg="#1543a1")
    profile_container.grid(row=0,column=2,columnspan=4,sticky=NSEW)
    
    for i in range(2):
            profile_container.columnconfigure(i,weight=1)
    for i in range(13):        
            profile_container.rowconfigure(i,weight=1)        
           
    def show_edit_profile():
         edit_profile_frame=ep.start_edit_profile(root,profile_frame,ac_no,refresh_name,Name_label,name,age,phone,email,profession,gender)
         edit_profile_frame.tkraise()

    def show_change_pass():
         change_pass_frame=change_pass.start_change_password(root,profile_frame,ac_no)
         change_pass_frame.tkraise()
    
    def back_to_dashboard():
        show_dashboard()

    def edit_profile():
        def submit():
            try:
                with open(filename,"r") as f:
                    data=json.loads(f.read())
                    password = data[ac_no]["password"]
            except FileNotFoundError:
                messagebox.showerror(message="Error,\nDatabase not found")
                return
            except json.JSONDecodeError:
                messagebox.showerror(message="Database error.\nUnable to read data.\nDatabase maybe corrupted")
                return

            if(pass_entry.get()==password):
                 messagebox.showinfo(title="Successfull",message="Correct Password")
                 child_root.destroy()
                 show_edit_profile()
                 return 

            messagebox.showerror(title="Failed",message="Wrong Password") 
            child_root.destroy()
            return
        
        def cancel():
             child_root.destroy()
             return()
            
        child_root=Toplevel()
        child_root.config(bg="#142D4E")
        child_root.geometry("400x280")
        child_root.resizable(True,True)
        child_root.title("NexNiro Bank")
        icon=PhotoImage(file="bank_logo.png")
        child_root.iconphoto(True,icon) 

        logo_image5= PhotoImage(file="bank_logo.png")
        logo_image5=logo_image5.subsample(30,30)
        logo_lebel2=Label(child_root,text="  NexNiro Bank ",bg="#0272d4",fg="#f5f7fa",font=("Arial",15,"bold"),image=logo_image5,compound=LEFT,anchor=W)
        logo_lebel2.pack(fill=X,ipady=3,anchor=NW)
        logo_lebel2.image=logo_image5

        verify_lebel=Label(child_root,text="Enter Your Password",bg="#142D4E",fg="#f5f7fa",font=("Arial",18,"bold"))
        verify_lebel.pack(padx=15,pady=(25,8),anchor=NW)

        pass_entry = Entry(child_root,width=30,font=("Arial",15))
        pass_entry.pack(padx=15,pady=5,anchor=NW)

        button_frame=Frame(child_root,bg="#142D4E")
        submit_button=Button(button_frame,text="Submit",width=12,font=("Arial",15,"bold"),fg="#f5f7fa",bg="#0272d4",command=submit,activebackground="#f5f7fa",activeforeground="#080807")
        submit_button.grid(row=0,column=0,padx=(5,10),pady=5)
        cancel_button=Button(button_frame,text="Cancel",width=12,font=("Arial",15,"bold"),fg="#f5f7fa",bg="#0272d4",command=cancel,activebackground="#f5f7fa",activeforeground="#080807")
        cancel_button.grid(row=0,column=1,padx=10,pady=5)
        button_frame.pack(padx=15,pady=40,anchor=NW)  


    def Change_pass():
        def submit():
            try:
                with open(filename,"r") as f:
                    data=json.loads(f.read())
                    password = data[str(ac_no)]["password"]
            except FileNotFoundError:
                messagebox.showerror(message="Error,\nDatabase not found")
                return
            except json.JSONDecodeError:
                messagebox.showerror(message="Database error.\nUnable to read data.\nDatabase maybe corrupted")
                return

            if(pass_entry.get()==password):
                 messagebox.showinfo(title="Successfull",message="Correct Password")
                 child_root.destroy()
                 show_change_pass()
                 return 

            messagebox.showerror(title="Failed",message="Wrong Password") 
            return
        
        def cancel():
             child_root.destroy()
             return()
            
        child_root=Toplevel()
        child_root.config(bg="#142D4E")
        child_root.geometry("400x280")
        child_root.resizable(True,True)
        child_root.title("NexNiro Bank")
        icon=PhotoImage(file="bank_logo.png")
        child_root.iconphoto(True,icon) 

        logo_image5= PhotoImage(file="bank_logo.png")
        logo_image5=logo_image5.subsample(30,30)
        logo_lebel2=Label(child_root,text="  NexNiro Bank ",bg="#0272d4",fg="#f5f7fa",font=("Arial",15,"bold"),image=logo_image5,compound=LEFT,anchor=W)
        logo_lebel2.pack(fill=X,ipady=3,anchor=NW)
        logo_lebel2.image=logo_image5

        verify_lebel=Label(child_root,text="Enter Your Password",bg="#142D4E",fg="#f5f7fa",font=("Arial",18,"bold"))
        verify_lebel.pack(padx=15,pady=(25,8),anchor=NW)

        pass_entry = Entry(child_root,width=30,font=("Arial",15))
        pass_entry.pack(padx=15,pady=5,anchor=NW)

        button_frame=Frame(child_root,bg="#142D4E")
        submit_button=Button(button_frame,text="Submit",width=12,font=("Arial",15,"bold"),fg="#f5f7fa",bg="#0272d4",command=submit,activebackground="#f5f7fa",activeforeground="#080807")
        submit_button.grid(row=0,column=0,padx=(5,10),pady=5)
        cancel_button=Button(button_frame,text="Cancel",width=12,font=("Arial",15,"bold"),fg="#f5f7fa",bg="#0272d4",command=cancel,activebackground="#f5f7fa",activeforeground="#080807")
        cancel_button.grid(row=0,column=1,padx=10,pady=5)
        button_frame.pack(padx=15,pady=40,anchor=NW)  

    
    logo_image2 = PhotoImage(file="bank_logo.png")
    logo_image2=logo_image2.subsample(20,20)
    logo_lebel=Label(profile_container,text=" NexNiro Bank",font=("Arial",20,"bold"),image=logo_image2,bg="#0272d4",fg="#f5f7fa",compound=LEFT,anchor=W)
    logo_lebel.grid(row=0,column=0,columnspan=2,padx=10,pady=5,ipadx=5,ipady=1,sticky=EW)
    logo_lebel.image = logo_image2   
    
    profile_lebel=Label(profile_container,text=" My Profile ",font=("Arial",25,"bold"),bg="#0272d4",fg="#f5f7fa",relief="raised",bd=5)
    profile_lebel.grid(row=1,column=0,pady=(15,10),columnspan=2,sticky=EW,ipadx=5,padx=30)
    
    Account_frame = Frame(profile_container,bg="#3a67c2")
    for i in range(2):
        Account_frame.columnconfigure(i,weight=1)
    Account_holder_label=Label(Account_frame,text="Account Holder",fg="#f5f7fa",bg="#3a67c2",font=("Arial",16),justify=CENTER)
    Account_holder_label.grid(row=0,column=0,columnspan=2,padx=10,pady=5)
    Name_label=Label(Account_frame,text=f"{data[str(ac_no)]["name"]}",fg="#f5f7fa",bg="#3a67c2",font=("Arial",22,"bold"),justify=CENTER)
    Name_label.grid(row=1,column=0,columnspan=2,padx=10,pady=5)
    acc_no_label=Label(Account_frame,text=f"Account no {ac_no}",fg="#f5f7fa",bg="#3a67c2",font=("Arial",11),justify=CENTER)
    acc_no_label.grid(row=2,column=0,padx=10,pady=5,columnspan=2)
    Account_frame.grid(row=2,column=0,columnspan=2,padx=50,pady=10,sticky=NSEW)

    name_lebel=Label(profile_container,text="Name",font=("Arial",15),bg="#1543a1",fg="#f5f7fa")
    name_lebel.grid(row=3,column=0,pady=(10,5),sticky=W,padx=50)
    name=Label(profile_container,text=f"{data[str(ac_no)]["name"]}",fg="#f5f7fa",bg="#1543a1",font=("Arial",15))
    name.grid(row=3,column=1,pady=(10,5),sticky=E,padx=50)

    age_lebel=Label(profile_container,text="Age",font=("Arial",15),bg="#1543a1",fg="#f5f7fa")
    age_lebel.grid(row=4,column=0,pady=5,sticky=W,padx=50)
    age=Label(profile_container,text=f"{data[str(ac_no)]["age"]}",fg="#f5f7fa",bg="#1543a1",font=("Arial",15))
    age.grid(row=4,column=1,pady=5,sticky=E,padx=50)

    phone_lebel=Label(profile_container,text="Phone Number",font=("Arial",15),bg="#1543a1",fg="#f5f7fa")
    phone_lebel.grid(row=5,column=0,pady=5,sticky=W,padx=50)
    phone=Label(profile_container,text=f"{data[str(ac_no)]["phone"]}",fg="#f5f7fa",bg="#1543a1",font=("Arial",15))
    phone.grid(row=5,column=1,pady=5,sticky=E,padx=50)

    email_lebel=Label(profile_container,text="Email",font=("Arial",15),bg="#1543a1",fg="#f5f7fa")
    email_lebel.grid(row=6,column=0,pady=5,sticky=W,padx=50)
    email=Label(profile_container,text=f"{data[str(ac_no)]["email"]}",fg="#f5f7fa",bg="#1543a1",font=("Arial",15))
    email.grid(row=6,column=1,pady=5,sticky=E,padx=50)        

    profession_lebel=Label(profile_container,text="Profession",font=("Arial",15),bg="#1543a1",fg="#f5f7fa")
    profession_lebel.grid(row=7,column=0,pady=5,sticky=W,padx=50)
    profession=Label(profile_container,text=f"{data[str(ac_no)]["profession"]}",fg="#f5f7fa",bg="#1543a1",font=("Arial",15))
    profession.grid(row=7,column=1,pady=5,sticky=E,padx=50)

    gender_lebel=Label(profile_container,text="Gender",font=("Arial",15),bg="#1543a1",fg="#f5f7fa")
    gender_lebel.grid(row=8,column=0,pady=5,sticky=W,padx=50)
    gender=Label(profile_container,text=f"{data[str(ac_no)]["gender"]}",fg="#f5f7fa",bg="#1543a1",font=("Arial",15))
    gender.grid(row=8,column=1,pady=5,sticky=E,padx=50)

    account_type_lebel=Label(profile_container,text="Account Type",font=("Arial",15),bg="#1543a1",fg="#f5f7fa")
    account_type_lebel.grid(row=9,column=0,pady=5,sticky=W,padx=50)
    account_type=Label(profile_container,text=f"{data[str(ac_no)]["account type"]}",fg="#f5f7fa",bg="#1543a1",font=("Arial",15))
    account_type.grid(row=9,column=1,pady=5,sticky=E,padx=50)

    balance_lebel=Label(profile_container,text="Balance",font=("Arial",15),bg="#1543a1",fg="#f5f7fa")
    balance_lebel.grid(row=10,column=0,pady=5,sticky=W,padx=50)
    balance=Label(profile_container,text=f"{float(data[str(ac_no)]["balance"]):.2f} $",fg="#f5f7fa",bg="#1543a1",font=("Arial",16,"bold"))
    balance.grid(row=10,column=1,pady=5,sticky=E,padx=50)

    button_frame=Frame(profile_container,bg="#1543a1")
    edit_profile_button=Button(button_frame,bg="#0272d4",fg="#f5f7fa",text="Edit Profile",font=("Arial",10),width=10,command=edit_profile,activebackground="#f5f7fa",activeforeground="#080807")
    edit_profile_button.grid(row=0,column=0,padx=20,pady=(5,20))
    back_button=Button(button_frame,bg="#0272d4",fg="#f5f7fa",text="Back to Dashboard",font=("Arial",14),width=15,command=back_to_dashboard,activebackground="#f5f7fa",activeforeground="#080807")
    back_button.grid(row=0,column=1,padx=25,pady=(5,15))
    change_pass_button=Button(button_frame,bg="#0272d4",fg="#f5f7fa",text="Change Password",font=("Arial",10),width=15,command=Change_pass,activebackground="#f5f7fa",activeforeground="#080807")
    change_pass_button.grid(row=0,column=2,padx=20,pady=(5,20))
    button_frame.grid(row=11,column=0,columnspan=2,padx=10,pady=(5,30))
    
    
    return profile_frame