# NexNiro Bank Management System

A desktop-based banking management application developed using Python and Tkinter. This project provides essential banking operations through a simple and user-friendly graphical interface.

## Features

- Create a new bank account
- Secure account login
- View account dashboard and balance
- Deposit money
- Withdraw money
- Transfer money between accounts
- View transaction history
- View and edit user profile
- Change account password
- Support for multiple account types

## Technologies Used

- **Python** – Core programming language
- **Tkinter** – Graphical User Interface (GUI)
- **JSON** – Local data storage

## Project Structure

| File | Description |
|---|---|
| `open.py` | Application entry point |
| `main.py` | Main application interface |
| `create.py` | Account creation |
| `login.py` | User authentication |
| `dashboard.py` | User dashboard |
| `deposit.py` | Deposit operations |
| `withdraw.py` | Withdrawal operations |
| `transfer.py` | Money transfer |
| `profile.py` | User profile |
| `edit_profile.py` | Profile editing |
| `transection.py` | Transaction history |
| `about.py` | About page |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Nirob-48/NexNiro-Bank-Management-System-2026.git
```

### 2. Navigate to the project directory

```bash
cd NexNiro-Bank-Management-System-2026
```

### 3. Run the application

```bash
python open.py
```

## Data Storage

## Data Storage

NexNiro Bank Management System uses local JSON files to store and manage account and transaction data.

- **`database.json`** – Stores customer account details, login credentials, and account balances.
- **`transection.json`** – Stores transaction records, including deposits, withdrawals, and money transfers.
- **Automatic Initialization** – JSON files are automatically created when they do not exist.
- **Local Storage** – All data is stored locally on the user's computer.
- **No External Database** – The application does not require MySQL, SQLite, or any external database server.

**Note:** JSON database files are excluded from version control using `.gitignore` to protect user data and prevent personal account information from being published on GitHub.

## Future Improvements

- Database integration
- Improved security and authentication
- Enhanced user interface
- Additional banking functionalities

## Author

**Nazat Al Hasan**

CSE Student | Python Developer

---

*Developed as a learning project to practice Python programming, GUI development, file handling, and modular programming.*

---

## Screenshots

### 1. Home Page
![Home Page](screenshots/01_home.png)

### 2. Create Account
![Create Account](screenshots/02_create_account.png)

### 3. Login
![Login](screenshots/03_login.png)

### 4. Dashboard
![Dashboard](screenshots/04_dashboard.png)

### 5. My Profile
![My Profile](screenshots/05_my_profile.png)

### 6. Edit Profile
![Edit Profile](screenshots/06_edit_profile.png)

### 7. Change Password
![Change Password](screenshots/07_change_password.png)

### 8. Deposit
![Deposit](screenshots/08_deposit.png)

### 9. Withdraw
![Withdraw](screenshots/09_withdraw.png)

### 10. Transfer
![Transfer](screenshots/10_transfer.png)

### 11. Transaction History
![Transaction History](screenshots/11_transaction.png)

### 12. About & Contact
![About & Contact](screenshots/12_about_contact.png)