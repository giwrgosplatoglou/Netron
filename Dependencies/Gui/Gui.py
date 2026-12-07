import tkinter as tk
from tkinter import messagebox

from Dependencies.Common.Stored import Exec_Msg1, Exec_Failed_Msg1


def start_Netw_boot():
    from Dependencies.Apps.Network import Net_Loop    
    Net_Loop()

def open_gui():
    try:
        print(Exec_Msg1)
        root = tk.Tk()
        root.title("Netron GUI")
        root.geometry("1000x600")
    except Exception as exc:
        print(Exec_Failed_Msg1)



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




