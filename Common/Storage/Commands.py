import sys
import subprocess
import time
import Common.Apps.Network as Network
from Common.Tui.Banners.Banner import Main_Banner_More
from Common.Gui import Gui as GUI
from Common.Storage.Stored import Done_Msg2, Exec_Msg1, Exiting_Msg1, InpMsg, Invalid_Msg1, InpReturn
from Settings.Settings import Loop_Clear
def start_screen():
    print("\033]11;#000000\033\\\033[2J\033[H", end="", flush=True)

def Clear():
    if Loop_Clear is True:
        subprocess.run('clear', shell=True)
    else:
        pass
#---------GLOBAL COMMANDS----------------
def Handle(cmd):
    """Run a global command (help/exit) and return True if it was handled."""
    Main_Inp = cmd.strip().lower()
    
    if Main_Inp in ("exit", "q", "quit", "close", "stop", "end", "shutdown", "terminate",
                    "abort", "kill", "halt", "poweroff", "power down", "turn off", "shut down",
                    "turn off", "power off", "shutdown now", "halt now", "terminate now", "abort now",
                    "kill now", "stop now", "end now", "close now", "off"):
        print(Exiting_Msg1)
        sys.exit(0)


    if Main_Inp == ("t"):
        print("Running Hardcoded Test Command...")
        from pathlib import Path
        path = Path("Stored.py")
        lines = path.read_text().splitlines(keepends=True)

        lines[4] = "TEST"
        path.write_text("".join(lines))

        



    #---------GUI BOOT----------------    
    if Main_Inp in ("g", "gui"):
        print(Exec_Msg1)
        time.sleep(0.5)
        subprocess.run(['clear'], shell=True)
        GUI.open_gui()
        return True
    
    #-------IP OUTPUT------------------
    if Main_Inp == ("ip"):
        subprocess.run('ip a', shell=True)
        input(InpReturn)
        Clear()
        return True
    
    #-------DNS LOOKUP------------------
    if Main_Inp == ("dns"):
        subprocess.run('nslookup google.com', shell=True)
        print(Done_Msg2)
        time.sleep(5)
        return True
    
    #--------TCP SCAN------------------
    if Main_Inp == ("tcp"):
        subprocess.run('nmap -p 1-65535 localhost', shell=True)
        time.sleep(5)
        return True
    
    #--------PASS GEN------------------
    if Main_Inp == ("passgen"):
        show_ip = subprocess.run('openssl rand -base64 12', shell=True)
        print(show_ip.stdout)
        return True
    
    #--------NETWORK BOOT------------------
    if Main_Inp == ("net"):
        Network.Net_Loop()
        print("test")
        time.sleep(5)
        return True

    #-------MORE BANNER OUTPUT----------------
    if Main_Inp in ("more", "m"):
        subprocess.run('clear', shell=True)
        print(Main_Banner_More)
        input(InpMsg)
        return True
    

