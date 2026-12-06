import sys
import subprocess
import time
import webbrowser
from Common.Apps import Network
from Common.Banners.Banner import Main_Banner
from Common.Gui import Gui as GUI
from Common.Commands.Help.Helps import Net_Help as Net_Help , Tools_Help as Tools_Help


def handle(cmd):
    """Run a global command (help/exit) and return True if it was handled."""
    main_inp = cmd.strip().lower()

    if main_inp in ("f", "help", "?", "h"):
        print(Net_Help)
        help_choose = input("                                                        └─> ")
        if help_choose == "1":
            subprocess.run('clear', shell=True)
            print(Main_Banner)
            print(Net_Help)
            help_choose = input("                                                        └─> ")
        elif help_choose == "2":
            subprocess.run('clear', shell=True)
            print(Main_Banner)
            print(Tools_Help)
            help_choose = input("                                                        └─> ")
        else:
            print("                                                                 └─> Invalid choice.")
            return True

        return True

    if main_inp.lower() in ("exit", "q", "quit", "close", "stop", "end", "shutdown", "terminate",
                    "abort", "kill", "halt", "poweroff", "power down", "turn off", "shut down",
                      "turn off", "power off", "shutdown now", "halt now", "terminate now", "abort now",
                        "kill now", "stop now", "end now", "close now", "off"):
        
        print("                                                        └─> Exiting Netron...")
        sys.exit(0)

    if  main_inp.lower() in ("g", "gui"):
        print("                                                        └─> Opening Netron GUI...")
        time.sleep(0.5)
        subprocess.run(['clear'], shell=True)
        GUI.open_gui()
        return True

    if main_inp.lower() in ("net", "network", "networks", "wifi", "internet", "connect"):
        print("                                                        └─> Booting Netron Networks...")
        time.sleep(0.5)
        Network.NetworkStartup()
        return True

    return False
