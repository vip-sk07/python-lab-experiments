import tkinter as tk
from tkinter import messagebox
def show_selected():
    selected = listbox.get(tk.ACTIVE)
    messagebox.showinfo("Selected Item", f"You selected: {selected}")
root = tk.Tk()
root.title("Listbox_107")
listbox = tk.Listbox(root)
for item in ["Apple", "Banana", "Cherry", "Grapes"]:
    listbox.insert(tk.END, item)
listbox.pack(pady=10)
tk.Button(root, text="Show Selected", command=show_selected).pack()
root.mainloop()
