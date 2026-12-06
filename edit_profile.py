import tkinter as tk
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import json
import dashboard


filename = "database.json"

       
 

def start_edit_profile(root,profile_frame,ac_no,refresh_name,profile_Name_label,profile_name,profile_age,profile_phone,profile_email,profile_profession,profile_gender):

    def cancel():
        edit_profile_frame.destroy()
        profile_frame.tkraise()


    def save_changes():
        name = name_entry.get()
        age = age_entry.get()
        phone = phone_entry.get()
        email = email_entry.get()
        profession = profession_combobox.get()
        gender = gender_value.get()  

        if not name.replace(" ","").isalpha():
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
             with open(filename,"r") as f:
                  info=json.loads(f.read())
        except FileNotFoundError:
            messagebox.showerror("Error", "Database not found.")
            return

        except json.JSONDecodeError:
            messagebox.showerror("Error", "Database is corrupted.")
            return

        confirm=messagebox.askyesno(title="Confirm Save changes",message=f"Are you sure to change the informations ?")
        if not confirm:
            return

        info[ac_no]["name"] = name
        info[ac_no]["age"] = age
        info[ac_no]["phone"] = phone
        info[ac_no]["email"] = email
        info[ac_no]["profession"] = profession
        info[ac_no]["gender"] = gender   

        with open(filename,"w") as f:
             f.write(json.dumps(info,indent=4))

        messagebox.showinfo(title="Success",message="Profile updated successfully!")

        profile_Name_label.config(text=f"{name}")
        profile_name.config(text=f"{name}")
        profile_age.config(text=f"{age}")
        profile_phone.config(text=f"{phone}")
        profile_email.config(text=f"{email}")
        profile_profession.config(text=f"{profession}")
        profile_gender.config(text=f"{gender}")

        refresh_name()
        
        edit_profile_frame.destroy()
        profile_frame.tkraise()
        
        

    edit_profile_frame = Frame(root,bg="#142D4E")
    edit_profile_frame.grid(row=0,column=0,sticky=NSEW)

    for i in range(8):
        edit_profile_frame.columnconfigure(i,weight=1)      

    edit_profile_container = Frame(edit_profile_frame,bg="#1543a1")
    edit_profile_container.grid(row=0,column=2,columnspan=4,sticky=NSEW)    
 
    for i in range(2):
            edit_profile_container.columnconfigure(i,weight=1)
    for i in range(8):        
            edit_profile_container.rowconfigure(i,weight=1)          
    
    logo_image2 = PhotoImage(file="bank_logo.png")
    logo_image2=logo_image2.subsample(20,20)
    logo_lebel=Label(edit_profile_container,text=" NexNiro Bank",font=("Arial",20,"bold"),image=logo_image2,bg="#0272d4",fg="#f5f7fa",compound=LEFT,anchor=W)
    logo_lebel.grid(row=0,column=0,columnspan=2,padx=10,pady=5,ipadx=5,ipady=1,sticky=EW)
    logo_lebel.image = logo_image2   
    
    profile_lebel=Label(edit_profile_container,text="Edit Profile ",font=("Arial",25,"bold"),bg="#0272d4",fg="#f5f7fa",relief="raised",bd=5)
    profile_lebel.grid(row=1,column=0,pady=(15,10),columnspan=2,ipadx=8,padx=20)

    try:
        with open(filename,"r") as f:
            data=json.loads(f.read())
    except FileNotFoundError:
        messagebox.showerror(message="Error,\nDatabase not found")
        return
    except json.JSONDecodeError:
        messagebox.showerror(message="Database error.\nUnable to read data.\nDatabase maybe corrupted")
        return
        

    name_lebel=Label(edit_profile_container,text="Name",font=("Arial",18),bg="#1543a1",fg="#f5f7fa")
    name_lebel.grid(row=2,column=0,pady=(40,10),sticky=W,padx=(50,0))
    name_entry=Entry(edit_profile_container,width=25,font=("Arial",18))
    name_entry.insert(0,f"{data[ac_no]["name"]}")
    name_entry.grid(row=2,column=1,ipady=2,padx=(80,0),pady=10,sticky=W)

    age_lebel=Label(edit_profile_container,text="Age",font=("Arial",18),bg="#1543a1",fg="#f5f7fa")
    age_lebel.grid(row=3,column=0,pady=10,sticky=W,padx=(50,0))
    age_entry=Entry(edit_profile_container,width=10,font=("Arial",15))
    age_entry.insert(0,f"{data[ac_no]["age"]}")
    age_entry.grid(row=3,column=1,ipady=2,padx=(80,0),pady=10,sticky=W)

    phone_lebel=Label(edit_profile_container,text="Phone Number",font=("Arial",18),bg="#1543a1",fg="#f5f7fa")
    phone_lebel.grid(row=4,column=0,pady=10,sticky=W,padx=(50,0))
    phone_entry=Entry(edit_profile_container,width=20,font=("Arial",15))
    phone_entry.insert(0,f"{data[ac_no]["phone"]}")
    phone_entry.grid(row=4,column=1,ipady=2,padx=(80,0),pady=10,sticky=W)

    email_lebel=Label(edit_profile_container,text="Email",font=("Arial",18),bg="#1543a1",fg="#f5f7fa")
    email_lebel.grid(row=5,column=0,pady=10,sticky=W,padx=(50,0))
    email_entry=Entry(edit_profile_container,width=25,font=("Arial",15))
    email_entry.insert(0,f"{data[ac_no]["email"]}")
    email_entry.grid(row=5,column=1,ipady=2,padx=(80,0),pady=10,sticky=W)       

    var=StringVar()
    var.set(data[ac_no]["profession"])
    profession_lebel=Label(edit_profile_container,text="Profession",font=("Arial",18),bg="#1543a1",fg="#f5f7fa")
    profession_lebel.grid(row=6,column=0,pady=10,sticky=W,padx=50)
    profession_combobox =ttk.Combobox(edit_profile_container,values=["Student","Teacher","Govt.Employee","Private Employee","Doctor","Bussinessman","Freelancer","Other"],textvariable=var,state="readonly",width=25)
    profession_combobox.grid(row=6,column=1,ipady=2,padx=(80,0),pady=10,sticky=W)

    gender_lebel=Label(edit_profile_container,text="Gender",font=("Arial",18),bg="#1543a1",fg="#f5f7fa")
    gender_lebel.grid(row=7,column=0,pady=10,sticky=W,padx=50)

    gender_frame = Frame(edit_profile_container, bg="#1543a1")
    gender_value=StringVar(value=data[ac_no]["gender"])
    gender_radiobutton1=Radiobutton(gender_frame,text="Male",variable=gender_value,value="Male",fg="#F3F6FA",bg="#1543a1",selectcolor="#0a0a0a",activebackground="#142D4E",activeforeground="#F3F6FA")
    gender_radiobutton1.grid(row=0,column=0,padx=5,pady=10,sticky=W)
    gender_radiobutton2=Radiobutton(gender_frame,text="Female",variable=gender_value,value="Female",fg="#F3F6FA",bg="#1543a1",selectcolor="#0a0a0a",activebackground="#142D4E",activeforeground="#F3F6FA")
    gender_radiobutton2.grid(row=0,column=1,padx=5,pady=10,sticky=W)
    gender_radiobutton3=Radiobutton(gender_frame,text="Other",variable=gender_value,value="Other",fg="#F3F6FA",bg="#1543a1",selectcolor="#0a0a0a",activebackground="#142D4E",activeforeground="#F3F6FA")
    gender_radiobutton3.grid(row=0,column=2,padx=5,pady=10,sticky=W)
    gender_frame.grid(row=7, column=1, columnspan=2, padx=(80,0),pady=10,sticky=W)


    button_frame=Frame(edit_profile_container,bg="#1543a1")
    edit_profile_button=Button(button_frame,bg="#0272d4",fg="#f5f7fa",text="Save Changes",font=("Arial",18),width=12,command=save_changes,activebackground="#f5f7fa",activeforeground="#080807")
    edit_profile_button.grid(row=0,column=0,padx=25,pady=10,sticky=EW)
    back_button=Button(button_frame,bg="#0272d4",fg="#f5f7fa",text="Cancel",font=("Arial",18),width=12,command=cancel,activebackground="#f5f7fa",activeforeground="#080807")
    back_button.grid(row=0,column=1,padx=25,pady=10,sticky=EW)
    button_frame.grid(row=8,column=0,columnspan=2,padx=25,pady=(40,50))
    
    return edit_profile_frame

     