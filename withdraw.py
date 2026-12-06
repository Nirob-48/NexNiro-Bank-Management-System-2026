import json
from tkinter import *
import dashboard
from tkinter import messagebox
import transection

filename= "database.json"

def withdraw_money(ac_no,amount,balance_label,dashboard_balance_label,clear_entry):

    amount=float(amount) 
    
    try:
         with open(filename,"r") as f:
            data=json.loads(f.read())
            current_balance= float(data[str(ac_no)]["balance"])
    except FileNotFoundError:
        messagebox.showerror(message="Error,\nDatabase not found")
        return
    except json.JSONDecodeError:
        messagebox.showerror(message="Database error.\nUnable to read data.\nDatabase maybe corrupted")
        return
    

    if(amount>current_balance):
        messagebox.showerror(title="Insufficient Balance",message="Insufficient Balance\nYou dont have enough balance")
        return

    confirm=messagebox.askyesno(title="Confirm Withdrawal",message=f"Are you sure to withdraw {amount} $ from your account?")
    if not confirm:
        return    

    new_balance = current_balance-amount

    with open(filename,"w") as f:
        data[str(ac_no)]["balance"] = str(new_balance)
        f.write(json.dumps(data,indent=4))
    
    transection.save_transection(ac_no," Withdraw ",current_balance,amount,new_balance)

    balance_label.config(text=f"{new_balance:.2f} $")
    dashboard_balance_label.config(text=f"{new_balance:.2f} $")
    
    clear_entry()
     
    messagebox.showinfo(title="Withdrawal Successfull",message=f"{amount:.2f} $ Withdrawal Successfull\nYour new balance is {new_balance:.2f}") 
     

       
    
    

def start_withdraw(root,ac_no,show_dashboard,dashboard_balance_label):

    with open(filename, "r") as f:
        data = json.loads(f.read())
    balance = float(data[str(ac_no)]["balance"])

    withdraw_frame = Frame(root,bg="#142D4E")
    withdraw_frame.grid(row=0,column=0,sticky=NSEW)

    for i in range(8):
        withdraw_frame.columnconfigure(i,weight=1)
    withdraw_frame.rowconfigure(0,weight=1)

    withdraw_containter = Frame(withdraw_frame,bg="#1543a1")
    withdraw_containter.grid(row=0,column=2,columnspan=4,sticky=NSEW)

    for i in range(2):
        withdraw_containter.columnconfigure(i,weight=1)

    def back_to_dashboard():
        show_dashboard()
    

    logo_image2 = PhotoImage(file="bank_logo.png")
    logo_image2=logo_image2.subsample(20,20)
    logo_lebel=Label(withdraw_containter,text=" NexNiro Bank",font=("Arial",20,"bold"),image=logo_image2,bg="#0272d4",fg="#f5f7fa",compound=LEFT,anchor=W)
    logo_lebel.grid(row=0,column=0,columnspan=2,padx=10,pady=10,ipadx=5,ipady=1,sticky=EW)
    logo_lebel.image = logo_image2   

    withdraw_lebel=Label(withdraw_containter,text=" Withdraw Money ",font=("Arial",25,"bold"),bg="#0272d4",fg="#f5f7fa",relief="raised",bd=5)
    withdraw_lebel.grid(row=1,column=0,pady=20,columnspan=2,sticky=EW,ipadx=10,padx=30)

    balance_frame = Frame(withdraw_containter,bg="#3a67c2")
    current_label=Label(balance_frame,text="Current Balance",fg="#f5f7fa",bg="#3a67c2",font=("Arial",22))
    current_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)
    balance_label=Label(balance_frame,text=f"{balance:.2f} $",fg="#f5f7fa",bg="#3a67c2",font=("Arial",30,"bold"))
    balance_label.grid(row=1,column=0,padx=10,pady=10,sticky=W) 
    acc_no_label=Label(balance_frame,text=f"Account no {ac_no}",fg="#f5f7fa",bg="#3a67c2",font=("Arial",15))
    acc_no_label.grid(row=2,column=0,padx=10,pady=10,sticky=W)
    balance_frame.grid(row=2,column=0,columnspan=2,rowspan=2,padx=50,pady=10,sticky=NSEW)

    ammount_label=Label(withdraw_containter,bg="#1543a1",fg="#f5f7fa",text="Enter Withdraw Ammount ($)",font=("Arial",22))
    ammount_label.grid(row=4,column=0,padx=(40,5),pady=40,sticky=E)
    ammount_entry= Entry(withdraw_containter,width=20,font=("Arial",22))
    ammount_entry.grid(row=4,column=1,padx=(5,40),pady=40,sticky=W)

    def verify():
        
        try:
            
            if(not ammount_entry.get()):
                messagebox.showerror(title="Error",message="Please fill in all fields")
                return
            amount=float(ammount_entry.get())       
            if(amount<=0):
                messagebox.showerror(title="Invalid Ammount",message="Invalid Amoount\nAmmount must be a positive number")
                return
        except ValueError:
            messagebox.showerror("Error","Please Enter a valid ammount")
            return
        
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
                 withdraw_money(ac_no,ammount_entry.get(),balance_label,dashboard_balance_label,clear_entry)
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


    withdraw_button=Button(withdraw_containter,bg="#0272d4",fg="#f5f7fa",text="Confirm Withdraw",font=("Arial",20),width=20,command=verify)
    withdraw_button.grid(row=5,column=0,columnspan=2,padx=50,pady=(20,5))

    back_button=Button(withdraw_containter,bg="#0272d4",fg="#f5f7fa",text="Back to Dashboard",font=("Arial",20),width=20,command=back_to_dashboard)
    back_button.grid(row=6,column=0,columnspan=2,padx=50,pady=5)

    def clear_entry():
        ammount_entry.delete(0,END)

    return withdraw_frame