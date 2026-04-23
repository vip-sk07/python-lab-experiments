import tkinter as tk
from tkinter import messagebox
def show_selection():
    messagebox.showinfo("Selection", f"You selected: {var.get()}")
root = tk.Tk()
root.title("Radio Button_107")
var = tk.StringVar(value="None")
tk.Radiobutton(root, text="Option 1", variable=var, value="Option 1").pack()
tk.Radiobutton(root, text="Option 2", variable=var, value="Option 2").pack()
tk.Radiobutton(root, text="Option 3", variable=var, value="Option 3").pack()
tk.Button(root, text="Show Selected", command=show_selection).pack(pady=10)
root.mainloop()
