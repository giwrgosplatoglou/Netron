import subprocess
import time
import webbrowser
import Common.Tui.Banners.Banner as Banner
import Common.Apps.Network as Network
import Common.Storage.Commands as Commands
from Common.Storage.Stored import InpMsg, InpThinking, InpMsgTest, Exec_Failed_Msg2, Exec_Msg1, Done_Msg2
from Common.Gui import Gui as GUI

def Cmd_Test():
    try:
        subprocess.run('clear', shell=True)
        print(Banner.Main_Banner)
        Netron_Inp_Test = input(InpMsgTest)
        print(Exec_Msg1)
        time.sleep(0.2)
        Commands.Handle(Netron_Inp_Test)
    except Exception:
        print(Exec_Failed_Msg2)
    else:
        print(Done_Msg2)


def Netron_Loop():
    Cmd_Test()
    while True:
        time.sleep(0.2)
        subprocess.run('clear', shell=True)
        print(Banner.Main_Banner)
        Netron_Inp = input(InpMsg)

        if Commands.Handle(Netron_Inp):
            continue

if __name__ == "__main__":
    Netron_Loop()

