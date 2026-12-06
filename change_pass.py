import json
from tkinter import *
from tkinter import messagebox
import transection

filename= "database.json"

         

def start_change_password(root,profile_frame,ac_no):

    def save_changes():

        password=pass_entry.get()
        confirm_password=cpass_entry.get()

        if(not password or not confirm_password):
                messagebox.showerror(title="Error!!",message="You didnt fill all the field. Please fill in all required fields.")
                return
                    
        if len(password)<8 or len(password)>12:
             messagebox.showerror(title="Unacceptable password",message="Password must be within 8 to 12 characters")
             return
        if not password==confirm_password:
            messagebox.showerror(title="Invalid password",message="Password doesn't match")
            return      

        try:
             with open(filename,"r") as f:
                  data=json.loads(f.read())
        except FileNotFoundError:
            messagebox.showerror("Error", "Database not found.")
            return

        except json.JSONDecodeError:
            messagebox.showerror("Error", "Database is corrupted.")
            return

        confirm=messagebox.askyesno(title="Confirm Save changes",message=f"Are you sure to change the informations ?")
        if not confirm:
            return
        data[str(ac_no)]["password"]=password

        with open(filename,"w") as f:
            f.write(json.dumps(data,indent=4))

        messagebox.showinfo(title="Success",message="Password changed successfully.")
        change_pass_frame.destroy()
        profile_frame.tkraise()



    change_pass_frame = Frame(root,bg="#142D4E")
    change_pass_frame.grid(row=0,column=0,sticky=NSEW)

    for i in range(8):
        change_pass_frame.columnconfigure(i,weight=1)
    change_pass_frame.rowconfigure(0,weight=1)

    change_pass_containter = Frame(change_pass_frame,bg="#1543a1")
    change_pass_containter.grid(row=0,column=2,columnspan=4,sticky=NSEW)

    for i in range(2):
        change_pass_containter.columnconfigure(i,weight=1)

    def cancel():
        change_pass_frame.destroy()
        profile_frame.tkraise()


    logo_image2 = PhotoImage(file="bank_logo.png")
    logo_image2=logo_image2.subsample(20,20)
    logo_lebel=Label(change_pass_containter,text=" NexNiro Bank",font=("Arial",20,"bold"),image=logo_image2,bg="#0272d4",fg="#f5f7fa",compound=LEFT,anchor=W)
    logo_lebel.grid(row=0,column=0,columnspan=2,padx=10,pady=10,ipadx=5,ipady=1,sticky=EW)
    logo_lebel.image = logo_image2   

    Change_Password_lebel=Label(change_pass_containter,text=" Change Password ",font=("Arial",25,"bold"),bg="#0272d4",fg="#f5f7fa",relief="raised",bd=5)
    Change_Password_lebel.grid(row=1,column=0,pady=40,columnspan=2,ipadx=10,padx=30)


    pass_label=Label(change_pass_containter,bg="#1543a1",fg="#f5f7fa",text="Enter New Password      ",font=("Arial",22))
    pass_label.grid(row=4,column=0,padx=35,pady=20,sticky=E)
    pass_entry= Entry(change_pass_containter,width=25,font=("Arial",16),show="*")
    pass_entry.grid(row=4,column=1,padx=35,pady=20,sticky=W)

    cpass_label=Label(change_pass_containter,bg="#1543a1",fg="#f5f7fa",text="Enter Confirm Password  ",font=("Arial",22))
    cpass_label.grid(row=5,column=0,padx=(50,20),pady=10,sticky=E)
    cpass_entry= Entry(change_pass_containter,width=25,font=("Arial",16),show="*")
    cpass_entry.grid(row=5,column=1,padx=35,pady=10,sticky=W)

    show_password=BooleanVar(value=False)
    def show_pass():
        if show_password.get()==True:
            pass_entry.config(show="")
            cpass_entry.config(show="")            
        else:
            pass_entry.config(show="*")
            cpass_entry.config(show="*")   

    show_pass_checkbutton=Checkbutton(change_pass_containter,bg="#1543a1",fg="#F3F6FA",activebackground="#0272d4",activeforeground="#F3F6FA",selectcolor="#043056",text="show password",variable=show_password,command=show_pass)
    show_pass_checkbutton.grid(row=6,column=1,sticky=NE,pady=(5,20),padx=(5,130))  

    confirm_button=Button(change_pass_containter,bg="#0272d4",fg="#fafbfc",text="Change Password",font=("Arial",20),command=save_changes)
    confirm_button.grid(row=7,column=0,padx=35,pady=(100,5),sticky=E)

    back_button=Button(change_pass_containter,bg="#0272d4",fg="#f5f7fa",text="Cancel",font=("Arial",20),width=15,command=cancel)
    back_button.grid(row=7,column=1,padx=35,pady=(100,5),sticky=W)
   


    return change_pass_frame