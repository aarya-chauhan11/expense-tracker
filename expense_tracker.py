#Expense Tracker Application
#Developed using Tkinter 


import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("💰 Advanced Expense Tracker")
        self.root.geometry("750x500")
        self.root.configure(bg="#f4f6f9")

        self.expenses = []

        # ====== TITLE ======
        title = tk.Label(root, text="Expense Tracker Dashboard",
                         font=("Arial", 20, "bold"),
                         bg="#f4f6f9", fg="#2c3e50")
        title.pack(pady=10)

        # ====== INPUT FRAME ======
        input_frame = tk.Frame(root, bg="#ffffff", bd=2, relief=tk.RIDGE)
        input_frame.pack(pady=10, padx=20, fill="x")

        tk.Label(input_frame, text="Amount", bg="#ffffff").grid(row=0, column=0, padx=10, pady=5)
        self.amount_entry = tk.Entry(input_frame)
        self.amount_entry.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(input_frame, text="Category", bg="#ffffff").grid(row=0, column=2, padx=10, pady=5)
        self.category_entry = tk.Entry(input_frame)
        self.category_entry.grid(row=0, column=3, padx=10, pady=5)

        tk.Label(input_frame, text="Date (DD/MM/YYYY)", bg="#ffffff").grid(row=0, column=4, padx=10, pady=5)
        self.date_entry = tk.Entry(input_frame)
        self.date_entry.grid(row=0, column=5, padx=10, pady=5)

        # ====== BUTTON FRAME ======
        button_frame = tk.Frame(root, bg="#f4f6f9")
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Add Expense",
                  bg="#27ae60", fg="white", width=15,
                  command=self.add_expense).grid(row=0, column=0, padx=10)

        tk.Button(button_frame, text="Delete Selected",
                  bg="#e74c3c", fg="white", width=15,
                  command=self.delete_expense).grid(row=0, column=1, padx=10)

        tk.Button(button_frame, text="Clear Fields",
                  bg="#3498db", fg="white", width=15,
                  command=self.clear_fields).grid(row=0, column=2, padx=10)

        # ====== TREEVIEW TABLE ======
        table_frame = tk.Frame(root)
        table_frame.pack(padx=20, pady=10, fill="both", expand=True)

        columns = ("Amount", "Category", "Date")

        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        self.tree.heading("Amount", text="Amount (₹)")
        self.tree.heading("Category", text="Category")
        self.tree.heading("Date", text="Date")

        self.tree.column("Amount", width=150)
        self.tree.column("Category", width=200)
        self.tree.column("Date", width=150)

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # ====== TOTAL LABEL ======
        self.total_label = tk.Label(root,
                                    text="Total Expense: ₹0",
                                    font=("Arial", 14, "bold"),
                                    bg="#f4f6f9", fg="#2c3e50")
        self.total_label.pack(pady=10)

    # ====== ADD EXPENSE ======
    def add_expense(self):
        amount = self.amount_entry.get()
        category = self.category_entry.get()
        date = self.date_entry.get()

        if not amount or not category or not date:
            messagebox.showwarning("Warning", "All fields are required!")
            return

        try:
            amount = float(amount)
        except:
            messagebox.showerror("Error", "Amount must be a number!")
            return

        try:
            datetime.strptime(date, "%d/%m/%Y")
        except:
            messagebox.showerror("Error", "Invalid Date Format! Use DD/MM/YYYY")
            return

        self.expenses.append((amount, category, date))
        self.tree.insert("", tk.END, values=(amount, category, date))

        self.update_total()
        self.clear_fields()
        messagebox.showinfo("Success", "Expense Added Successfully!")

    # ====== DELETE EXPENSE ======
    def delete_expense(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Select an item to delete!")
            return

        for item in selected_item:
            values = self.tree.item(item, "values")
            self.expenses.remove((float(values[0]), values[1], values[2]))
            self.tree.delete(item)

        self.update_total()

    # ====== UPDATE TOTAL ======
    def update_total(self):
        total = sum(exp[0] for exp in self.expenses)
        self.total_label.config(text=f"Total Expense: ₹{total:.2f}")

    # ====== CLEAR FIELDS ======
    def clear_fields(self):
        self.amount_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)


# ====== RUN APPLICATION ======
if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTracker(root)
    root.mainloop() 

