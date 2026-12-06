import webbrowser
import time
import subprocess
import Common.Banners.NetBanner as NetBanner
import Common.Commands.Commands as Commands


def Net_Test():
    print ("                                                        ┌─> Netron Networks Test Started")
    time.sleep(0.2)
    try:
     opened = webbrowser.open("http://localhost:8080")
    except Exception:
     opened = False
    if opened:
     print ("                                                        └─> Netron Networks Test Executed") 
     time.sleep(3)
     return
    else:
        print ("                                                        └─> Netron Networks Test Failed")
        time.sleep(2)


def Network_Boot():
    Net_Test()
    print ("                                                        ┌─> Netron Networks Connecting")
    time.sleep(0.2)
    Netron_Net_Loop()



def Netron_Net_Loop():
    print ("                                                        └─> Netron Networks Connected")

    while True:
        subprocess.run('clear', shell=True)
        print(NetBanner.Net_Banner)
        time.sleep(0.3)
        subprocess.run('clear', shell=True)
        print(NetBanner.Net_Banner)
        Network = input("                                                        ┌─> ")

        if Commands.handle(Network):
            continue

        if Network == "1":
           pass



