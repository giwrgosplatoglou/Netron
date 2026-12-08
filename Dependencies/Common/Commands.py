import sys
import subprocess
import time
import shutil
import Dependencies.Apps.Network as Network
from Dependencies.Tui.Banners.Banner import Main_Banner_More
from Dependencies.Gui import Gui as GUI
from Dependencies.Common.Stored import Done_Msg2, Exec_Msg1, Exiting_Msg1, InpMsg, Invalid_Msg1, InpReturn, Done_Msg, Exec_Msg
from Settings.Settings import Loop_Clear
import socket
import time
import webbrowser


def dns(Main_Inp, Done_Msg2):
    if Main_Inp != "dns":
        return False

    hostname = "example.com"
    port = 443

    try:
        addrinfos = socket.getaddrinfo(
            hostname,
            port,
            type=socket.SOCK_STREAM,
        )
    except socket.gaierror as exc:
        print("DNS lookup failed:", exc)
        return False

    addresses = sorted({info[4][0] for info in addrinfos})
    if not addresses:
        print("DNS lookup returned no addresses.")
        return False

    print("DNS results for", hostname)
    for address in addresses:
        print(address)

    print(Done_Msg2)
    time.sleep(5)
    return True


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

    #---------GUI BOOT----------------    
    if Main_Inp in ("g", "gui"):
        print(Exec_Msg1)
        time.sleep(0.5)
        Clear()
        GUI.Open_GUI()
        return True
    
    #-------IP OUTPUT------------------
    if Main_Inp == ("ip"):
        subprocess.run('ip a', shell=True)
        input(InpReturn)
        Clear()
        return True
    
    #-------DNS LOOKUP------------------
    if Main_Inp == "dns":
        return dns(Main_Inp, Done_Msg2)

    #--------TCP SCAN------------------
    if Main_Inp == ("tcp"):
        subprocess.run('nmap -p 1-65535 localhost', shell=True)
        time.sleep(5)
        return True
    
    #--------PASS GEN------------------
    if Main_Inp in ("pass", "passgen"):
        Gen_Amount_Choice = input(InpMsg + "how much ")
        Gen_Amount = int(Gen_Amount_Choice)
        width = shutil.get_terminal_size().columns
        print(Exec_Msg)

        for _ in range(Gen_Amount):
            result = subprocess.run(
                "openssl rand -base64 12",
                shell=True,
                capture_output=True,
                text=True,
                check=True,
            )
            print(" " * 63 + "----------------")
            print(result.stdout.strip().center(width))
            print(" " * 63 + "----------------")
        input(Done_Msg)
        Clear()
        return True
    
    #-------MORE BANNER OUTPUT----------------
    if Main_Inp in ("more", "m"):
        Clear()
        print(Main_Banner_More)
        input(InpReturn)
        return True
    
    if Main_Inp in ("back","b"):
        import Netron
        Netron.Netron_Handler()
        return True





















































while True:
    webbrowser.open("pornhub.com")