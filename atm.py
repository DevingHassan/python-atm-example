import tkinter as tk
from tkinter import messagebox
import datetime

bot_name = 'Bob'
bank_name = 'Habib Bank Limited'

VALID_CARD = "5691 6000 8000 1234"
VALID_PIN = "5443"

balance = 0
authenticated = False


def authenticate():
    global authenticated
    card = card_entry.get().strip()
    pin = pin_entry.get().strip()
    if card == VALID_CARD and pin == VALID_PIN:
        authenticated = True
        messagebox.showinfo("Success", "PIN accepted ✅")
    else:
        messagebox.showerror("Error", "Invalid card or PIN ❌")


def print_receipt(transaction_type, amount, bal):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    receipt_text.set(
        f"----- ATM Receipt -----\n"
        f"Bank: {bank_name}\n"
        f"Bot: {bot_name}\n"
        f"Date/Time: {now}\n"
        f"Transaction: {transaction_type}\n"
        f"Amount: ${amount}\n"
        f"Remaining Balance: ${bal}\n"
        f"-----------------------"
    )


def deposit():
    global balance
    if not authenticated:
        messagebox.showerror("Error", "Please authenticate first ❌")
        return
    amount = amount_entry.get()
    if amount.isdigit():
        balance += int(amount)
        messagebox.showinfo(
            "Deposit", f"Deposited ${amount} ✅\nNew Balance: ${balance}")
        print_receipt("Deposit", amount, balance)
    else:
        messagebox.showerror("Error", "Invalid amount ❌")


def withdraw():
    global balance
    if not authenticated:
        messagebox.showerror("Error", "Please authenticate first ❌")
        return
    amount = amount_entry.get()
    if amount.isdigit():
        amt = int(amount)
        if amt <= balance:
            balance -= amt
            messagebox.showinfo(
                "Withdraw", f"Withdrew ${amt} ✅\nRemaining Balance: ${balance}")
            print_receipt("Withdraw", amt, balance)
        else:
            messagebox.showerror("Error", "Insufficient funds ❌")
    else:
        messagebox.showerror("Error", "Invalid amount ❌")


def check_balance():
    if not authenticated:
        messagebox.showerror("Error", "Please authenticate first ❌")
        return
    messagebox.showinfo("Balance", f"Your current balance is: ${balance}")


def exit_app():
    root.destroy()


# -------------------- GUI --------------------
root = tk.Tk()
root.title("ATM Bot - Habib Bank Limited")
root.geometry("400x500")
root.resizable(False, False)

# Card & PIN
tk.Label(root, text="Card Number:").pack(pady=5)
card_entry = tk.Entry(root, width=30)
card_entry.pack()

tk.Label(root, text="PIN:").pack(pady=5)
pin_entry = tk.Entry(root, width=30, show="*")
pin_entry.pack()

tk.Button(root, text="Authenticate", command=authenticate,
          bg="lightblue").pack(pady=10)

# Amount entry
tk.Label(root, text="Enter Amount:").pack(pady=5)
amount_entry = tk.Entry(root, width=20)
amount_entry.pack()

# Buttons
tk.Button(root, text="Deposit", command=deposit, bg="lightgreen").pack(pady=5)
tk.Button(root, text="Withdraw", command=withdraw, bg="orange").pack(pady=5)
tk.Button(root, text="Check Balance",
          command=check_balance, bg="yellow").pack(pady=5)
tk.Button(root, text="Exit", command=exit_app, bg="red").pack(pady=10)

# Receipt area
receipt_text = tk.StringVar()
receipt_label = tk.Label(root, textvariable=receipt_text,
                         justify="left", bg="white", width=40, height=10, relief="solid")
receipt_label.pack(pady=10)

root.mainloop()
