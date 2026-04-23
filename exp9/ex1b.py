import tkinter as tk
from tkinter import messagebox
def show_message():
    messagebox.showinfo("Message", "Hello, Button Clicked!")
root = tk.Tk()
root.title("Button Message_107")
button = tk.Button(root, text="Click Me", command=show_message)
button.pack(pady=20)
root.mainloop()
