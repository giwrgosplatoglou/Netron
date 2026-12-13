import subprocess
from Settings.Settings import Clear_Loops_Enable,Password_Enable,Netron_User_Password,Banner_Enable,Theme_Gradient,Eye_Intro
from Dependencies.Tui.Banners.Banner import Main_Banner
from Dependencies.Tui.Themes import Rainbow_Theme
import time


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



def Start_Screen():
    print("\033]11;#000000\033\\\033[2J\033[H", end="", flush=True)

def Clear():
    if Clear_Loops_Enable is True:
        subprocess.run('clear', shell=True)
    else:
        pass     

def Banner_Handler():
    if Banner_Enable is True:
        print(Main_Banner)


def Pass_Handler():
    if Password_Enable is True:
     Pass_Verification = input(" " * 55 + "Password? ─> ")
     if Pass_Verification == (Netron_User_Password):
        pass
     else:
        from Netron import Netron_Handler
        print(Invalid_Msg)
        time.sleep(0.5)
        Netron_Handler()
    else:
       pass


def Banners_Handler():
    if Banner_Enable:
        if Theme_Gradient:
            print(Rainbow_Theme.paint(Main_Banner))
        else:
            print(Main_Banner)
    else:
        pass

def Intro_Handler():
    if Eye_Intro is True:
            from Dependencies.Tui.Intros.Eye_Intro import play_eye_intro

            play_eye_intro(duration=2.0)
            

        

                


        
