import sys
import subprocess
import time
import webbrowser
from Common.Gui import Gui as GUI
Net_Help = """                                                        └─> Netron Help Menu
                                                        ┌───────────────────────┐
                                                        │ 1. Run Netron Networks
                                                        │ 2. Run BLE Networks
                                                        │ 3. Attacks List
                                                        │ G. Open Netron GUI
                                                        │ F. Help
                                                        │ Q. Quit Netron
                                                        └─> 
"""


def handle(cmd):
    """Run a global command (help/exit) and return True if it was handled."""
    command = cmd.strip().lower()

    if command in ("f", "help", "?", "h"):
        print(Net_Help)
        input("                                                        └─> Press Enter to continue...")
        return True

    if command in ("exit", "q", "quit"):
        print("                                                        └─> Exiting Netron...")
        sys.exit(0)

    if  command in ("g", "gui"):
        print("                                                        └─> Opening Netron GUI...")
        time.sleep(0.5)
        subprocess.run('clear', shell=True)
        GUI.open_gui()
        return True

    return False
