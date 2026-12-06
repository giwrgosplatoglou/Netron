import sys
import subprocess
import time
import webbrowser
from Common.Apps import Network
from Common.Banners.Banner import Main_Banner
from Common.Gui import Gui as GUI
from Common.Commands.Help.Helps import List_Help, Net_Help as Net_Help , Tools_Help as Tools_Help


def handle(cmd):
    """Run a global command (help/exit) and return True if it was handled."""
    Main_Inp = cmd.strip().lower()
    Help_Choose = cmd.strip().lower()

    if Main_Inp in ("f", "help", "?", "h"):
        print(List_Help)
        Help_Choose = input("                                                        └─> ")
        if Help_Choose in ("1", "Network", "Networks", "net", "internet", "wifi"):
            subprocess.run('clear', shell=True)
            print(Main_Banner)
            print(List_Help)
            Help_Choose = input("                                                        └─> ")
        elif Help_Choose in ("2", "tools", "tool", "utilities", "utility", "apps", "applications"):
            subprocess.run('clear', shell=True)
            print(Main_Banner)
            print(Tools_Help)
            Help_Choose = input("                                                        └─> ")
        else:
            print("                                                                 └─> Invalid choice.")
            return True
    if Main_Inp in ("exit", "q", "quit", "close", "stop", "end", "shutdown", "terminate",
                    "abort", "kill", "halt", "poweroff", "power down", "turn off", "shut down",
                      "turn off", "power off", "shutdown now", "halt now", "terminate now", "abort now",
                        "kill now", "stop now", "end now", "close now", "off"):
        
        print("                                                        └─> Exiting Netron...")
        sys.exit(0)
    if  Main_Inp in ("g", "gui"):
        print("                                                        └─> Opening Netron GUI...")
        time.sleep(0.5)
        subprocess.run(['clear'], shell=True)
        GUI.open_gui()
        return True
    if Main_Inp in ("net", "network", "networks", "wifi", "internet", "connect"):
        print("                                                        └─> Booting Netron Networks...")
        time.sleep(0.5)
        Network.Network_Boot()
        return True
    if Main_Inp in ("tools", "tool", "utilities", "utility", "apps", "applications"):
        print("                                                        └─> Booting Netron Tools...")
        time.sleep(0.5)
        subprocess.run(['clear'], shell=True)
        print("                                                        └─> Netron Tools are not yet implemented.")
        time.sleep(1.5)
        return True

    return False
