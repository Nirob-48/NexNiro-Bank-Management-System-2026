import json
import datetime
from datetime import datetime
from tkinter import messagebox
from tkinter import *
from tkinter import ttk
import random



def initialize_transection():
    filename="transection.json"
    try:
        with open(filename,"r") as f:
            data=json.loads(f.read())
    except (FileNotFoundError,json.JSONDecodeError):
            data={}  
            
    try:
        with open("database.json", "r") as f:
            accounts = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        accounts = {}

    for account in accounts:
        found=False
        for saved_accounts in data:
            if account==saved_accounts:
                found=True
                break
        if not found:
            data[account]=[]
    with open(filename,"w") as f:
        f.write(json.dumps(data,indent=4))

def save_transection(ac_no,transection_type,previous_balance,amount,updated_balance,other_account=None):
    current_time=datetime.now().strftime("%d-%m-%Y, %I:%M %p")
    filename="transection.json"
    try:
        with open(filename,"r") as f:
            data=json.loads(f.read())
    except (FileNotFoundError,json.JSONDecodeError):
        data={}        

    transection={"Date & Time":current_time,
                "Transection Type": transection_type,
                "Previous Balance":float(f"{previous_balance:.2f}"),
                "Ammout": float(f"{amount:.2f}"),
                "Updated Balance":float(f"{updated_balance:.2f}"),
                }
    if (transection_type=="Send Money" or transection_type=="Received Money"):
        transection["Transfer Account"]=other_account

    try:
        data[ac_no].append(transection)
    except KeyError:
        data[ac_no]=[]
        data[ac_no].append(transection)


    with open(filename,"w") as f:
        f.write(json.dumps(data,indent=4))

def start_transection(root,ac_no,show_dasboard):
    transection_frame=Frame(root,bg="#142D4E")
    transection_frame.grid(row=0,column=0,sticky=NSEW)

    logo_image2 = PhotoImage(file="bank_logo.png")
    logo_image2=logo_image2.subsample(20,20)
    logo_lebel=Label(transection_frame,text=" NexNiro Bank",font=("Arial",20,"bold"),image=logo_image2,bg="#0272d4",fg="#f5f7fa",compound=LEFT,anchor=W)
    logo_lebel.pack(padx=10,pady=5,fill=X)
    logo_lebel.image = logo_image2

    top_frame=Frame(transection_frame,bg="#142D2E")
    top_frame.pack(padx=20,pady=10,fill=X)
    transection_lebel=Label(top_frame,text=" TRANSECTION  ",font=("Arial",24,"bold"),bg="#0272d4",fg="#f5f7fa",relief="raised",bd=8)
    transection_lebel.pack(side=LEFT,fill=X,expand=True)

    back_button=Button(top_frame,
                       text="<- Back",
                       bg="#0272d4",
                       fg="#f5f7fa",
                       font=("Arial",10,"bold"),
                       relief="flat",
                       bd=3,
                       command=show_dasboard)
    back_button.pack(side=RIGHT,padx=10)

    style = ttk.Style()
    style.theme_use("clam")

    style.configure("Treeview.Heading",
                background="#0272d4",
                foreground="white",
                font=("Arial", 12, "bold"),
                padding=8,
                relief=FLAT)

    style.map("Treeview.Heading",
          background=[("active", "#0056a3")],
          foreground=[("active", "white")])

    style.configure("Treeview",
                background="#142D4E",
                fieldbackground="#142D4E",
                foreground="white",  
                font=("Arial", 10),
                )

    style.map("Treeview",
          background=[("selected", "#2563EB")],
          foreground=[("selected", "white")])


    tree=ttk.Treeview(transection_frame,
                   columns=("ID",
                           "D&T",
                           "Type",
                           "prev_balance",
                           "Amount",
                           "up_balance",
                           "t_ac_no"),
                           show="headings")

    tree.heading("ID",text="Transection ID",)
    tree.heading("D&T",text="Date and Time")
    tree.heading("Type",text="Transection Type")
    tree.heading("prev_balance",text="Previous Balance")
    tree.heading("Amount",text="Amount")
    tree.heading("up_balance",text="Updated Balance")
    tree.heading("t_ac_no",text="Transection Account")
    

    tree.column("ID",width=100,anchor=CENTER)
    tree.column("D&T",width=150,anchor=CENTER)
    tree.column("Type",width=150,anchor=CENTER)
    tree.column("prev_balance",width=100,anchor=CENTER)
    tree.column("Amount",width=80,anchor=CENTER)
    tree.column("up_balance",width=100,anchor=CENTER)
    tree.column("t_ac_no",width=150,anchor=CENTER)

    scrollbar=ttk.Scrollbar(transection_frame,orient=VERTICAL)
    tree.config(yscrollcommand=scrollbar.set)
    scrollbar.config(command=tree.yview)

    tree.pack(side=LEFT,fill=BOTH,expand=True)
    scrollbar.pack(side=RIGHT,fill=Y)

    tree.tag_configure("green",foreground="#03fc03")
    tree.tag_configure("red",foreground="#fc030f")

    with open("transection.json","r") as f:
        data=json.loads(f.read())

    transections=data[str(ac_no)]
    transection_id="TID"+str(random.randint(1000,9999))
    
    for transection in transections:
        Value=[]
        Value.append(transection_id)
        for value in transection.values():
            Value.append(value)

        if "Transfer Account" not in transection:
            Value.append("-") 

        if transection["Transection Type"] == " Deposit " or transection["Transection Type"] == "Received Money":
            tree.insert("",0,values=Value,tags=("green",)) #because its a tuple
        else:
            tree.insert("",0,values=Value,tags=("red",))    


        transection_id="TID"+str(random.randint(1000,9999))


    return transection_frame    




