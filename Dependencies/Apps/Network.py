import webbrowser
import time
import subprocess
import Dependencies.Common.Commands as Commands
from Dependencies.Common.Stored import Connected_Msg2, Connecting_Msg1, Done_Msg2, Exec_Failed_Msg2, Exec_Msg1, InpMsg
from Dependencies.Tui.Banners import Banner


def Net_Loop():
    print (Connected_Msg2)
    time.sleep(0.3)

    while True:
        subprocess.run('clear', shell=True)
        print(Banner.Net_Banner)
        time.sleep(0.3)
        subprocess.run('clear', shell=True)
        print(Banner.Net_Banner)
        Network = input(InpMsg).strip().lower()

        if Commands.Handle(Network):
            continue

        if Network == "1":
            pass




