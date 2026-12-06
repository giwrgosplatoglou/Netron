import webbrowser
import time
import subprocess
import Common.Tui.Banners.NetBanner as NetBanner
import Common.Tui.Banners.ToolsBanner as ToolsBanner
import Common.Storage.Commands as Commands
from Common.Storage.Stored import Connected_Msg2, Connecting_Msg1, Done_Msg2, Exec_Failed_Msg2, Exec_Msg1, InpMsg


def Tools_Loop():
    print (Connected_Msg2)
    time.sleep(0.3)

    while True:
        subprocess.run('clear', shell=True)
        print(ToolsBanner.Tools_Banner)
        time.sleep(0.3)
        subprocess.run('clear', shell=True)
        print(ToolsBanner.Tools_Banner)
        Tools_Inp = input(InpMsg).strip().lower()

        if Tools_Inp in Commands.BACK_INPUTS:
            return

        if Commands.handle(Tools_Inp):
            continue

        if Tools_Inp == "1":
            pass

        

