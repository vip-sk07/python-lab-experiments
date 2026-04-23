import tkinter as tk
from tkinter import messagebox
import time
import threading
def set_alarm():
    alarm_time = entry.get()
    def check_alarm():
        while True:
            current_time = time.strftime("%H:%M")
            if current_time == alarm_time:
                messagebox.showinfo("Alarm", "Time to wake up!")
                break
            time.sleep(10)
    threading.Thread(target=check_alarm).start()
root = tk.Tk()
root.title("Alarm Clock_107")
tk.Label(root, text="Enter time in HH:MM format").pack(pady=5)
entry = tk.Entry(root)
entry.pack(pady=5)
tk.Button(root, text="Set Alarm", command=set_alarm).pack(pady=10)
root.mainloop()
