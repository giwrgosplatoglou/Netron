import sys
import subprocess
import time
from Common.Apps import Network
from Common.Tui.Banners.Banner import Main_Banner
from Common.Gui import Gui as GUI
from Common.Tui.Lists import List_Help, Net_Help, Tools_Help
from Common.Storage.Stored import Done_Msg2, Exec_Msg1, Exiting_Msg1, InpMsg, Invalid_Msg1

# Inputs that leave a submenu and return to the main menu.
BACK_INPUTS = ("back", "b", "return")

def handle(cmd):
    """Run a global command (help/exit) and return True if it was handled."""
    Main_Inp = cmd.strip().lower()

    if Main_Inp in ("f", "help", "?", "h"):
        print(List_Help)
        Help_Choose = input(InpMsg).strip().lower()
        if Help_Choose in ("1", "network", "networks", "net", "internet", "wifi"):
            subprocess.run('clear', shell=True)
            print(Main_Banner)
            print(Net_Help)
        elif Help_Choose in ("2", "tools", "tool", "utilities", "utility", "apps", "applications"):
            subprocess.run('clear', shell=True)
            print(Main_Banner)
            print(Tools_Help)
        elif Help_Choose in ("",) + BACK_INPUTS:
            return True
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
        GUI.open_gui()
        return True
    if Main_Inp in ("net", "network", "networks", "wifi", "internet", "connect"):
        Network.Network_Boot()
        return True
    if Main_Inp in ("tools", "tool"):
        from Common.Apps.Tools import Tools_Loop
        print(Exec_Msg1)
        time.sleep(0.5)
        Tools_Loop()
        return True
    if Main_Inp in ("tools -l", "tool -l"):
        print(Exec_Msg1)
        time.sleep(0.5)
        print(Done_Msg2)
        time.sleep(0.3)
        return True

    return False
