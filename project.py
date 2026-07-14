import tkinter as tk
from tkinter import messagebox

expenses = []

# Function to add expense
def add_expense():
    name = entry_name.get()
    amount = entry_amount.get()

    if name == "" or amount == "":
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Error", "Amount must be a number")
        return

    expenses.append([name, amount])

    listbox.insert(tk.END, f"{name}  -  ₹{amount:.2f}")

    entry_name.delete(0, tk.END)
    entry_amount.delete(0, tk.END)

    messagebox.showinfo("Success", "Expense Added Successfully!")

# Function to calculate total
def show_total():
    total = sum(expense[1] for expense in expenses)
    lbl_total.config(text=f"Total Expense : ₹{total:.2f}")

# Function to delete expense
def delete_expense():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Select an expense to delete")
        return

    index = selected[0]

    listbox.delete(index)
    expenses.pop(index)

    show_total()

# Function to save expenses
def save_file():
    with open("expenses.txt", "w") as file:
        for item in expenses:
            file.write(f"{item[0]},{item[1]}\n")

    messagebox.showinfo("Saved", "Expenses saved successfully!")

# Function to load expenses
def load_file():
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                name, amount = line.strip().split(",")

                expenses.append([name, float(amount)])
                listbox.insert(tk.END, f"{name}  -  ₹{float(amount):.2f}")

        show_total()

    except FileNotFoundError:
        pass

# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("500x500")
root.resizable(False, False)

title = tk.Label(root,
                 text="Expense Tracker",
                 font=("Arial", 18, "bold"))
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Expense Name").grid(row=0, column=0, padx=5, pady=5)

entry_name = tk.Entry(frame, width=25)
entry_name.grid(row=0, column=1)

tk.Label(frame, text="Amount").grid(row=1, column=0, padx=5, pady=5)

entry_amount = tk.Entry(frame, width=25)
entry_amount.grid(row=1, column=1)

btn_add = tk.Button(root,
                    text="Add Expense",
                    width=20,
                    bg="green",
                    fg="white",
                    command=add_expense)
btn_add.pack(pady=10)

listbox = tk.Listbox(root, width=50, height=12)
listbox.pack()

btn_delete = tk.Button(root,
                       text="Delete Selected",
                       width=20,
                       bg="red",
                       fg="white",
                       command=delete_expense)
btn_delete.pack(pady=5)

btn_total = tk.Button(root,
                      text="Show Total",
                      width=20,
                      command=show_total)
btn_total.pack(pady=5)

btn_save = tk.Button(root,
                     text="Save to File",
                     width=20,
                     command=save_file)
btn_save.pack(pady=5)

lbl_total = tk.Label(root,
                     text="Total Expense : ₹0.00",
                     font=("Arial", 12, "bold"))
lbl_total.pack(pady=10)

load_file()

root.mainloop()