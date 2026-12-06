import subprocess
import time
import webbrowser
import Common.Banners.Banner as Banner
import Common.Apps.Network as Network
import Common.Commands.Commands as Commands

def Netron():

    while True:
        print("                                                                 Thinking...")
        time.sleep(0.2)
        subprocess.run('clear', shell=True)
        print(Banner.mainbanner)
        netron_inp = input("                                                        ┌─> ")

        if Commands.handle(netron_inp):
            continue

        if netron_inp.lower() == "net":
            print("                                                        └─> Booting Netron Networks...")
            time.sleep(0.5)
            Network.NetworkStartup()


        



if __name__ == "__main__":
    Netron()

