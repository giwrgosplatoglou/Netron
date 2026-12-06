import webbrowser
import time
import subprocess
import Common.Banners.NetBanner as NetBanner
import Common.Commands.Commands as Commands


def NetTest():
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
        print ("                                                     └─> Netron Networks Test Failed")
        time.sleep(2)


def NetworkStartup():
    NetTest()
    print ("                                                        ┌─> Netron Networks Connecting")
    time.sleep(0.2)
    Netron()



def Netron():
    print ("                                                        └─> Netron Networks Connected")

    while True:
        subprocess.run('clear', shell=True)
        print(NetBanner.Net_Banner)
        print ("                                                        > Netron Networks Connected")
        time.sleep(0.3)
        subprocess.run('clear', shell=True)
        print(NetBanner.Net_Banner)
        Network = input("                                                        ┌─> ")

        if Commands.handle(Network):
            continue

        if Network == "1":
           pass



