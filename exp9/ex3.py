import tkinter as tk
def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = eval(str(screen.get()))
            screen.delete(0, tk.END)
            screen.insert(tk.END, result)
        except:
            screen.insert(tk.END, "Error")
    elif text == "C":
        screen.delete(0, tk.END)
    else:
        screen.insert(tk.END, text)
root = tk.Tk()
root.title("Simple Calculator_107")
screen = tk.Entry(root, font="Arial 16")
screen.pack(fill=tk.X, padx=10, pady=10)
buttons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+","C"
]
frame = tk.Frame(root)
frame.pack()
for b in buttons:
    button = tk.Button(frame, text=b, width=5, height=2, font="Arial 14")
    button.pack(side=tk.LEFT, padx=5, pady=5)
    button.bind("<Button-1>", click)
root.mainloop()
