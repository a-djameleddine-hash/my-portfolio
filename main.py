import tkinter as tk
from tkinter import ttk, messagebox
import database
import sqlite3

database.create_tables()

class Application:

    def __init__(self, root):
        self.root = root
        self.root.title("University Personnel Management")
        self.root.geometry("1000x600")

        self.create_widgets()
        self.load_data()

    def create_widgets(self):

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Label(frame, text="ID").grid(row=0, column=0)
        tk.Label(frame, text="First Name").grid(row=0, column=1)
        tk.Label(frame, text="Last Name").grid(row=0, column=2)
        tk.Label(frame, text="Birth Date").grid(row=0, column=3)
        tk.Label(frame, text="Salary").grid(row=0, column=4)

        self.id_entry = tk.Entry(frame)
        self.first_entry = tk.Entry(frame)
        self.last_entry = tk.Entry(frame)
        self.birth_entry = tk.Entry(frame)
        self.salary_entry = tk.Entry(frame)

        self.id_entry.grid(row=1, column=0)
        self.first_entry.grid(row=1, column=1)
        self.last_entry.grid(row=1, column=2)
        self.birth_entry.grid(row=1, column=3)
        self.salary_entry.grid(row=1, column=4)

        tk.Button(frame, text="Add Professor", command=self.add_professor).grid(row=2, column=0)
        tk.Button(frame, text="Add Admin", command=self.add_admin).grid(row=2, column=1)
        tk.Button(frame, text="Update", command=self.update_employee).grid(row=2, column=2)
        tk.Button(frame, text="Delete", command=self.delete_employee).grid(row=2, column=3)
        tk.Button(frame, text="Search", command=self.search_employee).grid(row=2, column=4)

        self.tree = ttk.Treeview(self.root, columns=("ID","First","Last","Birth","Salary","Type"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)

        self.tree.pack(fill="both", expand=True)

    def connect(self):
        return sqlite3.connect("university.db")

    def add_professor(self):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("INSERT INTO employees VALUES (?,?,?,?,?,?)",
                       (self.id_entry.get(),
                        self.last_entry.get(),
                        self.first_entry.get(),
                        self.birth_entry.get(),
                        self.salary_entry.get(),
                        "Professor"))

        conn.commit()
        conn.close()
        self.load_data()

    def add_admin(self):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("INSERT INTO employees VALUES (?,?,?,?,?,?)",
                       (self.id_entry.get(),
                        self.last_entry.get(),
                        self.first_entry.get(),
                        self.birth_entry.get(),
                        self.salary_entry.get(),
                        "Administrator"))

        conn.commit()
        conn.close()
        self.load_data()

    def load_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM employees")

        for row in cursor.fetchall():
            self.tree.insert("", tk.END, values=row)

        conn.close()

    def delete_employee(self):
        selected = self.tree.selection()
        if not selected:
            return

        confirm = messagebox.askyesno("Confirm", "Delete selected employee?")
        if confirm:
            item = self.tree.item(selected[0])
            emp_id = item["values"][0]

            conn = self.connect()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM employees WHERE id=?", (emp_id,))
            conn.commit()
            conn.close()
            self.load_data()

    def update_employee(self):
        selected = self.tree.selection()
        if not selected:
            return

        item = self.tree.item(selected[0])
        emp_id = item["values"][0]

        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("""
        UPDATE employees
        SET first_name=?, last_name=?, birth_date=?, salary=?
        WHERE id=?
        """, (self.first_entry.get(),
              self.last_entry.get(),
              self.birth_entry.get(),
              self.salary_entry.get(),
              emp_id))

        conn.commit()
        conn.close()
        self.load_data()

    def search_employee(self):
        search_id = self.id_entry.get()

        for row in self.tree.get_children():
            self.tree.delete(row)

        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM employees WHERE id=?", (search_id,))

        for row in cursor.fetchall():
            self.tree.insert("", tk.END, values=row)

        conn.close()


if __name__ == "__main__":
    root = tk.Tk()
    app = Application(root)
    root.mainloop()
