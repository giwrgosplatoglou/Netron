import subprocess
import time
import webbrowser
import Dependencies.Tui.Banners.Banner as Banner
from Dependencies.Common import Commands as Commands
from Dependencies.Common.Commands import Clear
from Dependencies.Common.Stored import InpMsg, InpThinking, InpMsgTest, Exec_Failed_Msg2, Exec_Msg1, Done_Msg2, Verf_Msg2,Verf_Msg1  
from Dependencies.Gui import Gui as GUI
from Settings.Settings import Loop_Clear, Verifications
from Dependencies.Tui.Intros import Eye
def Settings_Output():
    if Loop_Clear is True:
        print("Loop_Clear - True")
    else:
        print("Loop_Clear - False")
    if Verifications is True:
        print(Verf_Msg1) 
def Cmd_Test():
    try:
        Clear()
        print(Banner.Main_Banner)
        Netron_Inp_Test = input(InpMsgTest)
        print(Exec_Msg1)
        time.sleep(0.2)
        Commands.Handle_Cmd(Netron_Inp_Test)
    except Exception:
        print(Exec_Failed_Msg2)
    else:
        print(Done_Msg2)


def Netron_Handler():
    Eye.play_eye_intro()

    Cmd_Test()
    while True:
        time.sleep(0.2)
        if Loop_Clear is True:
            Clear()
        else:
            pass
        print(Banner.Main_Banner)
        Netron_Inp = input(InpMsg)

        if Commands.Handle_Cmd(Netron_Inp):
            continue

if __name__ == "__main__":
    Netron_Handler()

