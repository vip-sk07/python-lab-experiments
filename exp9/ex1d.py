import tkinter as tk
from tkinter import messagebox
def check_status():
    if var.get() == 1:
        messagebox.showinfo("Status", "Checkbox is selected!")
    else:
        messagebox.showinfo("Status", "Checkbox is not selected!")
root = tk.Tk()
root.title("Checkbox_107")
var = tk.IntVar()
checkbox = tk.Checkbutton(root, text="Accept Terms", variable=var)
checkbox.pack(pady=10)
button = tk.Button(root, text="Check Status", command=check_status)
button.pack(pady=10)
root.mainloop()
