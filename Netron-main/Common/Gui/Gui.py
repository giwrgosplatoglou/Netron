import tkinter as tk
from tkinter import messagebox
from Common import Apps


def start_Netw_boot():
    Apps.Network_Boot()

def open_gui():
    print("open_gui called")
    root = tk.Tk()
    root.title("Netron GUI")
    root.geometry("1000x600")


    boot_btn = tk.Button(
        root,
        text="Start Network Boot",
        command=start_Netw_boot,
        font=("DejaVu Sans", 14, "bold"),
        bg="#00eaff",
        fg="black",
        padx=20,
        pady=10
    )
    boot_btn.pack(pady=50)  
    
    root.mainloop()




