import json
from tkinter import *
from tkinter import messagebox
import transection

filename= "database.json"

def transfer_money(ac_no,rcv_no,ammount,balance_label,dashboard_balance_label,clear_entry):

    ammount=float(ammount)   
    rcv_no=str(rcv_no)

    try:
         with open(filename,"r") as f:
            data=json.loads(f.read())

            account_exists=False
            for account in data:
                if account == rcv_no:
                    account_exists=True
                    break
            if not account_exists:
                messagebox.showerror(title="Error",message="Reciver account not exists")
                return
            if rcv_no==ac_no:
                messagebox.showerror(title="Error",message="Sender and receiver accout no is same")
                return
            
            own_balance= float(data[str(ac_no)]["balance"])
            rcv_balance= float(data[str(rcv_no)]["balance"])

            if(ammount>own_balance):
                messagebox.showerror(title="Insufficient Balance",message="Insufficient Balance\nYou dont have enough balance")
                return
            
    except FileNotFoundError:
        messagebox.showerror(message="Error,\nDatabase not found")
        return
    except json.JSONDecodeError:
        messagebox.showerror(message="Database error.\nUnable to read data.\nDatabase maybe corrupted")
        return
        

    confirm=messagebox.askyesno(title="Confirm Transfer",message=f"Are you sure to transfer {ammount} $ to {rcv_no} account?")
    if not confirm:
        return    
    

    new_own_balance = own_balance-ammount
    new_rcv_balance =  rcv_balance+ammount

    with open(filename,"w") as f:
        data[str(ac_no)]["balance"] = str(new_own_balance)
        data[str(rcv_no)]["balance"] = str(new_rcv_balance)
        f.write(json.dumps(data,indent=4))

    transection.save_transection(ac_no,"Send Money",own_balance,ammount,new_own_balance,rcv_no)
    transection.save_transection(rcv_no,"Received Money",rcv_balance,ammount,new_rcv_balance,ac_no)

    balance_label.config(text=f"{float(data[str(ac_no)]["balance"]):.2f} $")
    dashboard_balance_label.config(text=f"{float(data[str(ac_no)]["balance"]):.2f} $")
    
    clear_entry()
     
    messagebox.showinfo(title="Money transfer Successfull",message=f"{ammount:.2f} $ has been transferred to {rcv_no}\nYour new balance is {new_own_balance:.2f}") 
     

       
    
    

def start_transfer(root,ac_no,show_dashboard,dashboard_balance_label):


    with open(filename, "r") as f:
        data = json.loads(f.read())
    balance = float(data[str(ac_no)]["balance"])

    transfer_frame = Frame(root,bg="#142D4E")
    transfer_frame.grid(row=0,column=0,sticky=NSEW)

    for i in range(8):
        transfer_frame.columnconfigure(i,weight=1)
    transfer_frame.rowconfigure(0,weight=1)

    transfer_containter = Frame(transfer_frame,bg="#1543a1")
    transfer_containter.grid(row=0,column=2,columnspan=4,sticky=NSEW)

    for i in range(2):
        transfer_containter.columnconfigure(i,weight=1)

    def back_to_dashboard():
        show_dashboard()
    

    logo_image2 = PhotoImage(file="bank_logo.png")
    logo_image2=logo_image2.subsample(20,20)
    logo_lebel=Label(transfer_containter,text=" NexNiro Bank",font=("Arial",20,"bold"),image=logo_image2,bg="#0272d4",fg="#f5f7fa",compound=LEFT,anchor=W)
    logo_lebel.grid(row=0,column=0,columnspan=2,padx=10,pady=10,ipadx=5,ipady=1,sticky=EW)
    logo_lebel.image = logo_image2   

    withdraw_lebel=Label(transfer_containter,text=" MoneyTransfer ",font=("Arial",25,"bold"),bg="#0272d4",fg="#f5f7fa",relief="raised",bd=5)
    withdraw_lebel.grid(row=1,column=0,pady=20,columnspan=2,sticky=EW,ipadx=10,padx=30)

    balance_frame = Frame(transfer_containter,bg="#3a67c2")
    current_label=Label(balance_frame,text="Current Balance",fg="#f5f7fa",bg="#3a67c2",font=("Arial",22))
    current_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)
    balance_label=Label(balance_frame,text=f"{balance:.2f} $",fg="#f5f7fa",bg="#3a67c2",font=("Arial",30,"bold"))
    balance_label.grid(row=1,column=0,padx=10,pady=10,sticky=W) 
    acc_no_label=Label(balance_frame,text=f"Account no {ac_no}",fg="#f5f7fa",bg="#3a67c2",font=("Arial",15))
    acc_no_label.grid(row=2,column=0,padx=10,pady=10,sticky=W)
    balance_frame.grid(row=2,column=0,columnspan=2,rowspan=2,padx=50,pady=10,sticky=NSEW)

    receiver_label=Label(transfer_containter,bg="#1543a1",fg="#f5f7fa",text="Enter Receiver Account No  ",font=("Arial",22))
    receiver_label.grid(row=4,column=0,padx=(20,5),pady=20,sticky=E)
    receiver_entry= Entry(transfer_containter,width=20,font=("Arial",22))
    receiver_entry.grid(row=4,column=1,padx=(5,20),pady=20,sticky=W)

    ammount_label=Label(transfer_containter,bg="#1543a1",fg="#f5f7fa",text="Enter Transfer Ammount ($)",font=("Arial",22))
    ammount_label.grid(row=5,column=0,padx=(20,5),pady=10,sticky=E)
    ammount_entry= Entry(transfer_containter,width=15,font=("Arial",22))
    ammount_entry.grid(row=5,column=1,padx=(5,20),pady=10,sticky=W)

    def verify():
        try:
            if (not receiver_entry.get() or not ammount_entry.get()):
                messagebox.showerror(title="Error",message="Account no or Ammout cant be empty.")
                return
                
            rcv_no=int(receiver_entry.get())
            ammount=float(ammount_entry.get())

            if (len(str(rcv_no))!=6):
                messagebox.showerror(title="Error",message="Account no must be 6 valid digit.")
                return        
            if(ammount<=0):
                messagebox.showerror(title="Invalid Ammount",message="Invalid Amoount\nAmmount must be a positive number")
                return

        except ValueError:
            messagebox.showerror(title="Error.",message="Please Enter a valid account no and ammount\nAccount number must a integer and ammount must be float")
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
                 transfer_money(ac_no,receiver_entry.get(),ammount_entry.get(),balance_label,dashboard_balance_label,clear_entry)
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


    transfer_button=Button(transfer_containter,bg="#0272d4",fg="#f5f7fa",text="Confirm Transfer",font=("Arial",20),width=15,command=verify)
    transfer_button.grid(row=6,column=0,padx=(75,30),pady=(55,5),sticky=EW)

    back_button=Button(transfer_containter,bg="#0272d4",fg="#f5f7fa",text="Back to Dashboard",font=("Arial",20),width=15,command=back_to_dashboard)
    back_button.grid(row=6,column=1,padx=(30,75),pady=(55,5),sticky=EW)

    def clear_entry():
        receiver_entry.delete(0,END)
        ammount_entry.delete(0,END)

    return transfer_frame