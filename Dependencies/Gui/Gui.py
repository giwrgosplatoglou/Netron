import tkinter as tk
from tkinter import messagebox
from Dependencies.Common.Msg import Exec_Msg1,Exec_Msg, Exec_Failed_Msg1


def Commands():
    messagebox.showinfo("Netron", "Network boot started.")


def Open_GUI():
    try:
        print(Exec_Msg1)
        root = tk.Tk()
        root.title("IP_Show")
        root.geometry("1000x600")
        root.configure(bg="black")
        canvas = tk.Canvas(root, bg="black", highlightthickness=0)
        canvas.pack(fill="both", expand=True)

        canvas.create_line(
            100, 900,
            100, 100,   
            fill="red",
            width=3
        )
        canvas.create_line(
            100, 100,
            900, 100,   
            fill="red",
            width=3
        )
        canvas.create_line(
            500, 500,
            500, 500,   
            fill="red",
            width=3
        )



        boot_btn = tk.Button(
            root,
            text="Start Network Boot",
            command=Commands,
            font=("DejaVu Sans", 14, "bold"),
            bg="red",
            fg="black",
            padx=20,
            pady=10
        )
        boot_btn.pack(pady=50)

        root.mainloop()
    
    except Exception as e:
        print(f"GUI Error: {e}")
