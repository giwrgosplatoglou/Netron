import tkinter as tk
from tkinter import messagebox
from Dependencies.Common.Stored import Exec_Msg1, Exec_Failed_Msg1


def Start_Net_Boot():
    from Dependencies.Apps.Network import Net_Loop    
    Net_Loop()

def Open_GUI():
    try:
        print(Exec_Msg1)
        root = tk.Tk()
        canvas = tk.Canvas(root, bg="black")
        root.title("Netron GUI")
        root.geometry("1000x600")
        canvas.create_line(
            1000, 600,
            900, 300,
            fill="grey",
            width=3
        )

    boot_btn = tk.Button(
        root,
        text="",
        command=Start_Net_Boot,
        font=("DejaVu Sans", 14, "bold"),
        bg="#00eaff",
        fg="black",
        padx=20,
        pady=10
    )
    boot_btn.pack(pady=50)
    
    root.mainloop()



