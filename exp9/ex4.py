import tkinter as tk
running = False
counter = 0
def update_time():
    if running:
        global counter
        counter += 1
        label.config(text=f"Time: {counter} sec")
        root.after(1000, update_time)
def start():
    global running
    running = True
    update_time()
def stop():
    global running
    running = False
def reset():
    global counter
    counter = 0
    label.config(text="Time: 0 sec")
root = tk.Tk()
root.title("Stopwatch_107")
label = tk.Label(root, text="Time: 0 sec", font=("Arial", 20))
label.pack(pady=10)
tk.Button(root, text="Start", command=start).pack(side=tk.LEFT, padx=10)
tk.Button(root, text="Stop", command=stop).pack(side=tk.LEFT, padx=10)
tk.Button(root, text="Reset", command=reset).pack(side=tk.LEFT, padx=10)
root.mainloop()
