import webbrowser
import time
import subprocess
import Common.Tui.Banners.NetBanner as NetBanner
import Common.Storage.Commands as Commands
from Common.Storage.Stored import Connected_Msg2, Connecting_Msg1, Done_Msg2, Exec_Failed_Msg2, Exec_Msg1, InpMsg


def Net_Test():
    print (Exec_Msg1)
    time.sleep(0.2)
    try:
     opened = webbrowser.open("http://localhost:8080")
    except Exception:
     opened = False
    if opened:
     print (Done_Msg2)
     time.sleep(3)
     return
    else:
        print (Exec_Failed_Msg2)
        time.sleep(2)




def Netron_Net_Loop():
    print (Connected_Msg2)
    time.sleep(0.3)

    while True:
        subprocess.run('clear', shell=True)
        print(NetBanner.Net_Banner)
        time.sleep(0.3)
        subprocess.run('clear', shell=True)
        print(NetBanner.Net_Banner)
        Network = input(InpMsg).strip().lower()

        if Network in Commands.BACK_INPUTS:
            return

        if Commands.handle(Network):
            continue

        if Network == "1":
            pass



def Network_Boot():
    Net_Test()
    print (Connecting_Msg1)
    time.sleep(0.2)
    Netron_Net_Loop()

