import subprocess
import time
import webbrowser
import Common.Banners.Banner as Banner
import Common.Apps.Network as Network
import Common.Commands.Commands as Commands

def Netron_Loop():

    while True:
        print("                                                                 Thinking...")
        time.sleep(0.2)
        subprocess.run('clear', shell=True)
        print(Banner.Main_Banner)
        Netron_Inp = input("                                                        ┌─> ")

        if Commands.handle(Netron_Inp):
            continue

if __name__ == "__main__":
    Netron_Loop()

