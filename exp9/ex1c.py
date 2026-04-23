import tkinter as tk
def display_text():
    text = entry.get()
    label.config(text=f"You entered: {text}")
root = tk.Tk()
root.title("Entry Widget_107")
entry = tk.Entry(root, width=30)
entry.pack(pady=10)
button = tk.Button(root, text="Display Text", command=display_text)
button.pack(pady=5)
label = tk.Label(root, text="")
label.pack(pady=10)
root.mainloop()
