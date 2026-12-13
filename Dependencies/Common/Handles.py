import subprocess
from Settings.Settings import Clear_Loops_Enable,Password_Enable,Netron_User_Password,Banner_Enable,Theme_Gradient,Eye_Intro
from Dependencies.Tui.Banners.Banner import Menu_Banner, Login_Banner
from Dependencies.Tui.Themes import Rainbow_Theme
from Dependencies.Common.Msg import Invalid_Msg

import time




def Start_Screen():
    print("\033]11;#000000\033\\\033[2J\033[H", end="", flush=True)

def Clear():
    if Clear_Loops_Enable is True:
        subprocess.run('clear', shell=True)
    else:
        pass     

def Banner_Handler():
    if Banner_Enable is True:
        print(Menu_Banner)


def Login_Handler():
    if Password_Enable is True:
     Clear()
     print(Login_Banner)
     Pass_Verification = input(" " * 55 + "Password? ─> ")
     if Pass_Verification == (Netron_User_Password):
        pass
     else:
        print(Invalid_Msg)
        time.sleep(0.5)
        Login_Handler()
    else:
       pass

def Banners_Handler():
    if Banner_Enable:
        if Theme_Gradient:
            print(Rainbow_Theme.paint(Menu_Banner))
        else:
            print(Menu_Banner)
    else:
        pass

def Intro_Handler():
    if Eye_Intro is True:
            from Dependencies.Tui.Intros.Eye_Intro import play_eye_intro
            play_eye_intro(duration=2.0)
    else:
        pass
            

        

                


        
