import subprocess
import time
import webbrowser
from Dependencies.Common import Commands as Commands
from Dependencies.Common.Commands import Clear
from Dependencies.Common.Stored import InpMsg,Banners_Handler,Intro_Handler

def Netron_Boot():
    Clear()
    time.sleep(0.3)
    Intro_Handler()
    Netron_Handler()
                     

def Netron_Handler():
    while True:
        Clear()
        Banners_Handler()
        Netron_Inp = input(InpMsg)
        if Commands.Handle_Cmd(Netron_Inp):
         continue
 
if __name__ == "__main__":
    Netron_Boot()
