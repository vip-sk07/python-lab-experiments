import tkinter as tk
from tkinter import messagebox
def about():
    messagebox.showinfo("About", "This is a GUI Menu Example")
root = tk.Tk()
root.title("Menu_107")
menubar = tk.Menu(root)
file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="New")
file_menu.add_command(label="Exit", command=root.quit)
menubar.add_cascade(label="File", menu=file_menu)
help_menu = tk.Menu(menubar, tearoff=0)
help_menu.add_command(label="About", command=about)
menubar.add_cascade(label="Help", menu=help_menu)
root.config(menu=menubar)
root.mainloop()
