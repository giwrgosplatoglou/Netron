import subprocess
import time
from Settings.Settings import Loop_Clear,Verifications,Password,Netron_User_Password
from Dependencies.Tui.Banners.Banner import Main_Banner_Atk, Main_Banner_Apps,Main_Banner_Info,Main_Banner


def Start_Screen():
    print("\033]11;#000000\033\\\033[2J\033[H", end="", flush=True)

def Clear():
    if Loop_Clear is True:
        subprocess.run('clear', shell=True)
    else:
        pass

def Verf_Output():
    if Verifications is True:
        Verf_Inp = input(Verf_Msg + """
                                                                 Y/N """ + "─> ")
        if Verf_Inp.lower() == "y":
            pass
        else:
            print("FALSE")

    else:
        pass

def Pass_Handler():
    if Password is True:
     Pass_Verification = input(" " * 55 + "Password? ─> ")
     if Pass_Verification == (Netron_User_Password):
        pass
    else:
        print(Invalid_Msg)
        




_INDENT = " " * 65
_TOP = "┌─> "
_BOTTOM = "└─> "

InpMsgTest = (" " * 60 + "─> Press Enter...")
InpMsg = (" " * 65 + "─> ")
InpMsg_Down = (" " * 65 + "┌─> ")
InpReturn = (" " * 65 + "─> Return... ")
InpThinking = (" " * 65 + "└─> Thinking...")
InpThinking = (" " * 65 + "┌─> Thinking...")


Connecting_Msg = (_INDENT + "Connecting...")
Connecting_Msg1 = (_INDENT + _TOP + "Connecting...")
Connecting_Msg2 = (_INDENT + _BOTTOM + "Connecting...")

Connected_Msg = (_INDENT + "Connected.")
Connected_Msg1 = (_INDENT + _TOP + "Connected.")
Connected_Msg2 = (_INDENT + _BOTTOM + "Connected.")

Exec_Msg = (_INDENT + "Executing...")
Exec_Msg1 = (_INDENT + _TOP + "Executing...")
Exec_Msg2 = (_INDENT + _BOTTOM + "Executing...")

Exec_Failed_Msg = (_INDENT + "Execution Failed.")
Exec_Failed_Msg1 = (_INDENT + _TOP + "Execution Failed.")
Exec_Failed_Msg2 = (_INDENT + _BOTTOM + "Execution Failed.")

Invalid_Msg = (_INDENT + "Invalid Input.")
Invalid_Msg1 = (_INDENT + _TOP + "Invalid Input.")
Invalid_Msg2 = (_INDENT + _BOTTOM + "Invalid Input.")

Done_Msg = (_INDENT  + "Done.")
Done_Msg1 = (_INDENT + _TOP + "Done.")
Done_Msg2 = (_INDENT + _BOTTOM + "Done.")

Exiting_Msg = (_INDENT + "Exiting Netron...")
Exiting_Msg1 = (_INDENT + _TOP + "Exiting Netron...")
Exiting_Msg2 = (_INDENT + _BOTTOM + "Exiting Netron...")

Verf_Msg = (_INDENT + "Are You Sure?")
Verf_Msg1 = (_INDENT + _TOP + "Are You Sure?")
Verf_Msg2 = (_INDENT + _BOTTOM + "Are You Sure?")
