
import json
import os
import random 
from tkinter import messagebox



filename = "database.json"

class Account:
    def __init__(self,acc,name,age,phone,email,profession,gender,balance,account_type,password):
        self.acc=acc
        self.name=name
        self.age=age
        self.phone=phone
        self.email=email
        self.profession=profession
        self.gender=gender
        self.balance=balance
        self.account_type=account_type
        self.password=password


    def get_details(self):
        return{

            "name" : self.name,
            "age" : self.age,
            "phone" : self.phone,
            "email" : self.email,
            "profession" : self.profession,
            "gender" : self.gender,
            "balance" : self.balance,
            "account type" : self.account_type,
            "password" :self.password
          }

        
def load_account():
    if os.path.exists(filename): 
        try:
            with open(filename, "r") as f:
                return json.loads(f.read())
        except (json.JSONDecodeError):  # if file has no data
            with open(filename, "w") as f:
                json.dump({}, f, indent=4)            
            return {}
    else:  # if file does not exist
        messagebox.showerror(message="File doesn't exist")
        with open(filename, "w") as f:
            json.dump({}, f, indent=4)
        return {}        

def generate_acc_no(accounts):
    ac_no = random.randint(100000, 199999)        # generate random number
    while str(ac_no) in accounts:               # Check whether the account number already exists.   
        ac_no = random.randint(100000, 199999)    # If it exists, generate another account number.
    return ac_no

def save_info(name, age, phone, email, profession, gender, balance, account_type, password):

    accounts = load_account()

    acc = generate_acc_no(accounts)        
    
    account1 = Account(
        acc, name, age, phone, email,
        profession, gender, balance, account_type, password
    )

    accounts[str(acc)] = account1.get_details()

   

    data = json.dumps(accounts, indent=4)

    with open(filename, "w") as f:
        f.write(data)

    return acc


