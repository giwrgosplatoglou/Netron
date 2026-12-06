import sys
import subprocess
import time
import webbrowser
from Common.Apps import Network
from Common.Banners.Banner import Main_Banner
from Common.Gui import Gui as GUI
from Common.Commands.Help.Helps import List_Help, Net_Help as Net_Help , Tools_Help as Tools_Help
from Common.Storage.Stored import Done_Msg1, Done_Msg2, Exec_Msg1, Exiting_Msg1, InpMsg, Invalid_Msg1


def handle(cmd):
    """Run a global command (help/exit) and return True if it was handled."""
    Main_Inp = cmd.strip().lower()
    Help_Choose = cmd.strip().lower()

    if Main_Inp in ("f", "help", "?", "h"):
        print(List_Help)
        Help_Choose = input(InpMsg)
        if Help_Choose in ("1", "Network", "Networks", "net", "internet", "wifi"):
            subprocess.run('clear', shell=True)
            print(Main_Banner)
            print(List_Help)
            Help_Choose = input(InpMsg)
        elif Help_Choose in ("2", "tools", "tool", "utilities", "utility", "apps", "applications"):
            subprocess.run('clear', shell=True)
            print(Main_Banner)
            print(Tools_Help)
            Help_Choose = input(InpMsg)
        else:
            print(Invalid_Msg1)
            return True
    if Main_Inp in ("exit", "q", "quit", "close", "stop", "end", "shutdown", "terminate",
                    "abort", "kill", "halt", "poweroff", "power down", "turn off", "shut down",
                      "turn off", "power off", "shutdown now", "halt now", "terminate now", "abort now",
                        "kill now", "stop now", "end now", "close now", "off"):
        
        print(Exiting_Msg1)
        sys.exit(0)
    if  Main_Inp in ("g", "gui"):
        print(Exec_Msg1)
        time.sleep(0.5)
        subprocess.run(['clear'], shell=True)
        print(GUI.__file__)
        GUI.open_gui()
        return True
    if Main_Inp in ("net", "network", "networks", "wifi", "internet", "connect"):
        Network.Network_Boot()
        return True
    if Main_Inp in ("tools", "tool"):
        print(Exec_Msg1)
        time.sleep(0.5)
        print(Done_Msg2)
        time.sleep(0.3)
        return True
    if Main_Inp in ("tools -l", "tool -l"):
        print(Exec_Msg1)
        time.sleep(0.5)
        print(Done_Msg2)                                                                                                                                                                    
        time.sleep(0.3)
        return True

    return False
