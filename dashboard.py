import json
from tkinter import *
import deposit
import withdraw
import transfer
import profile
import transection


file = "database.json"
  
        

def logout(open_frame):
    open_frame.tkraise()
    

def start_dashboard(root,ac_no,open_frame):
    
    with open(file,"r") as f:
        data=json.loads(f.read())
    account = data[str(ac_no)]  
    name=account["name"] 
    balance=float(account["balance"])
        

    dashboard_frame = Frame(root,bg="#142D4E")
    dashboard_frame.grid(row=0,column=0,sticky=NSEW)
    dashboard_frame.columnconfigure(0,weight=1)
    dashboard_frame.columnconfigure(1,weight=1)
    dashboard_frame.columnconfigure(2,weight=1)
    dashboard_frame.columnconfigure(3,weight=1)

    

    def show_dashboard():
        dashboard_frame.tkraise()

    def show_deposit():
        deposit_frame= deposit.start_deposit(root,ac_no,show_dashboard,dashboard_balance_label)
        deposit_frame.tkraise()

    def show_withdraw():
        withdraw_frame= withdraw.start_withdraw(root,ac_no,show_dashboard,dashboard_balance_label)
        withdraw_frame.tkraise() 

    def show_transfer():
        transfer_frame= transfer.start_transfer(root,ac_no,show_dashboard,dashboard_balance_label)
        transfer_frame.tkraise() 

    def show_transection():
        transection_frame=transection.start_transection(root,ac_no,show_dashboard)
        transection_frame.tkraise() 

    def show_profile():
        profile_frame= profile.start_profile(root,ac_no,show_dashboard,refresh_name)
        profile_frame.tkraise()

    def show_logout():
        open_frame.tkraise()    

    
    def refresh_name():
        with open(file,"r") as f:
            info=json.loads(f.read())
        welcome_label.config(text=f"Welcome, {info[ac_no]["name"]}") 

    logo_image2 = PhotoImage(file="bank_logo.png")
    logo_image2=logo_image2.subsample(20,20)
    logo_lebel=Label(dashboard_frame,text=" NexNiro Bank",font=("Arial",20,"bold"),image=logo_image2,bg="#0272d4",fg="#f5f7fa",compound=LEFT,anchor=W)
    logo_lebel.grid(row=0,column=0,columnspan=4,padx=5,pady=10,ipadx=5,ipady=1,sticky=EW)
    logo_lebel.image = logo_image2

    dashboard_lebel=Label(dashboard_frame,text=" DASH BOARD ",font=("Arial",24,"bold"),bg="#0272d4",fg="#f5f7fa",relief="raised",bd=10,anchor=CENTER)
    dashboard_lebel.grid(row=1,column=1,padx=(25,0),columnspan=2,sticky=EW,ipadx=30)

    top_button_frame=Frame(dashboard_frame,bg="#142D4E")
    top_about_button=Button(top_button_frame,bg="#0272d4",fg="#f5f7fa",text="Profile ",font=("Arial",8),command=show_profile,relief=RAISED,bd=3)
    top_about_button.grid(row=0,column=0)
    top_logout_button=Button(top_button_frame,bg="#0272d4",fg="#f5f7fa",text="Log out",font=("Arial",8),command=show_logout,relief=RAISED,bd=3)
    top_logout_button.grid(row=1,column=0)
    top_button_frame.grid(row=1,column=2,columnspan=2,padx=(15,20),sticky=E)

    welcome_frame=Frame(dashboard_frame,bg="#142D4E")
    welcome_label=Label(welcome_frame,text=f"Welcome, {name}",bg="#142D4E",fg="#f5f7fa",font=("Arial",20,"bold"),anchor=W)
    welcome_label.grid(row=0,column=0,padx=10,pady=(10,5))
    acc_no_label=Label(welcome_frame,text=f"Account Number: {ac_no}",bg="#142D4E",fg="#f5f7fa",font=("Arial",15),anchor=W)
    acc_no_label.grid(row=1,column=0,padx=0,pady=5)
    welcome_frame.grid(row=2,column=1,padx=(25,5),pady=15,sticky=NSEW)

    sidebar_frame=Frame(dashboard_frame,bg="#0b285e")
    sidebar_frame.columnconfigure(0,weight=1)
    profile_button=Button(sidebar_frame,bg="#0272d4",fg="#f5f7fa",text="My Profile",font=("Arial",18),height=2,command=show_profile)
    profile_button.grid(row=1,column=0,sticky=EW,pady=2,padx=5)
    deposit_button=Button(sidebar_frame,bg="#0272d4",fg="#f5f7fa",text="Deposit",font=("Arial",18),height=2,command=show_deposit)
    deposit_button.grid(row=2,column=0,sticky=EW,pady=2,padx=5)
    withdraw_button=Button(sidebar_frame,bg="#0272d4",fg="#f5f7fa",text="Withdraw",font=("Arial",18),height=2,command=show_withdraw)
    withdraw_button.grid(row=3,column=0,sticky=EW,pady=2,padx=5)
    transfer_button=Button(sidebar_frame,bg="#0272d4",fg="#f5f7fa",text="Transfer",font=("Arial",18),height=2,command=show_transfer)
    transfer_button.grid(row=4,column=0,sticky=EW,pady=2,padx=5)
    transaction_button=Button(sidebar_frame,bg="#0272d4",fg="#f5f7fa",text="Transaction",font=("Arial",18),height=2,command=show_transection)
    transaction_button.grid(row=5,column=0,sticky=EW,pady=2,padx=5)
    logout_button=Button(sidebar_frame,bg="#0272d4",fg="#f5f7fa",text="Log Out",font=("Arial",18),height=2,command=show_logout)
    logout_button.grid(row=6,column=0,sticky=EW,pady=2,padx=5)
    sidebar_frame.grid(row=2,column=0,rowspan=8,sticky=NSEW,pady=(20,0))

    logo_image3 = PhotoImage(file="bank_logo.png")
    logo_image3=logo_image3.subsample(50,50)


    balance_frame = Frame(dashboard_frame,bg="#7d8ca8")
    balancecard_label=Label(balance_frame,text="Balance Card",fg="#f5f7fa",bg="#7d8ca8",font=("Arial",9))
    balancecard_label.grid(row=0,column=0,padx=5,pady=2,sticky=W)
    balancecard_photo=Label(balance_frame,text="NexNiro Bank ",fg="#f5f7fa",bg="#7d8ca8",font=("Arial",9),image=logo_image3,compound=RIGHT)
    balancecard_photo.grid(row=0,column=3,padx=2,pady=2,sticky=E)  
    balancecard_photo.image = logo_image3  
    acc_no_label=Label(balance_frame,text=f"Account no {ac_no}",fg="#f5f7fa",bg="#7d8ca8",font=("Arial",12))
    acc_no_label.grid(row=1,column=0,padx=5,pady=3,sticky=W)
    Available_label=Label(balance_frame,text="Available Balance",fg="#f5f7fa",bg="#7d8ca8",font=("Arial",22))
    Available_label.grid(row=2,column=0,padx=5,pady=(5,2),sticky=W)
    dashboard_balance_label=Label(balance_frame,text=f"{balance:.2f} $",fg="#f5f7fa",bg="#7d8ca8",font=("Arial",30,"bold"))
    dashboard_balance_label.grid(row=3,column=0,padx=5,pady=2,sticky=W)
    balance_frame.grid(row=2,column=2,columnspan=2,rowspan=2,padx=(5,20),pady=(15,8))

    quickservice_lebel=Label(dashboard_frame,text="Quick Services",font=("Arial",18,"bold"),bg="#0b285e",fg="#f5f7fa",relief="raised",bd=5,anchor=CENTER)
    quickservice_lebel.grid(row=4,column=1,padx=(50,5),columnspan=2,sticky=EW,pady=15)

    service_button_frame = Frame(dashboard_frame,bg="#142D4E")
    deposit_button1=Button(service_button_frame,bg="#0272d4",fg="#f5f7fa",text="  Deposit Money  ",font=("Arial",22),command=show_deposit,height=2,relief="raised",bd=6)
    deposit_button1.grid(row=0,column=0,columnspan=2,sticky=EW,padx=(90,30),pady=10)
    withdraw_button1=Button(service_button_frame,bg="#0272d4",fg="#f5f7fa",text="  Withdraw Money  ",font=("Arial",22),command=show_withdraw,height=2,relief="raised",bd=6)
    withdraw_button1.grid(row=0,column=2,columnspan=2,sticky=EW,padx=25,pady=10)
    transfer_button1=Button(service_button_frame,bg="#0272d4",fg="#f5f7fa",text="  Transfer Money  ",font=("Arial",22),command=show_transfer,height=2,relief="raised",bd=6)
    transfer_button1.grid(row=1,column=0,columnspan=2,sticky=EW,padx=(90,30),pady=20)
    transaction_button1=Button(service_button_frame,bg="#0272d4",fg="#f5f7fa",text="  Transactions  ",font=("Arial",22),command=show_transection,height=2,relief="raised",bd=6)
    transaction_button1.grid(row=1,column=2,columnspan=2,sticky=EW,padx=25,pady=20)
    service_button_frame.grid(row=5,column=1,rowspan=4,columnspan=4,padx=5,pady=15,sticky=NSEW)

    show_dashboard()
    







