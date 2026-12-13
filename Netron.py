import time
from Dependencies.Common import Commands as Commands
from Dependencies.Common.Handles import Clear
from Dependencies.Common.Handles import Banners_Handler,Intro_Handler,Login_Handler
from Dependencies.Common.Msg import InpMsg

def Netron_Boot():
    Clear()
    Login_Handler()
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
