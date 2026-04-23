import tkinter as tk
from tkinter import messagebox
def login():
    user = username.get()
    pwd = password.get()
    if user == "user" and pwd == "1234":
        messagebox.showinfo("Login", f"Welcome {user}!")
    else:
        messagebox.showerror("Login Failed", "Invalid credentials!")
root = tk.Tk()
root.title("Login Form_107")
tk.Label(root, text="Username:").pack()
username = tk.Entry(root)
username.pack(pady=5)
tk.Label(root, text="Password:").pack()
password = tk.Entry(root, show="*")
password.pack(pady=5)
tk.Button(root, text="Login", command=login).pack(pady=10)
root.mainloop()
