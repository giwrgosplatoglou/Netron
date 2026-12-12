import sys
import subprocess
import time
import shutil
from Dependencies.Tui.Banners.Banner import Main_Banner_Atk, Main_Banner_Apps,Main_Banner_Info,Main_Banner
from Dependencies.Gui import Gui as GUI
from Dependencies.Common.Stored import InpMsg,InpReturn,Done_Msg,Exec_Msg,Exec_Failed_Msg,Exiting_Msg
import time
from Dependencies.Scripts import Dns_Lookup as Dns_Lookup
from Dependencies.Scripts import IP_Show as IP_Show
from Dependencies.Common.Stored import Clear,Verf_Output,Pass_Handler

#---------GLOBAL COMMANDS----------------
def Handle_Cmd(cmd):
    Main_Inp = cmd.strip().lower()

    #----------Exit---------------------
    if Main_Inp == ("exit"):
        print(Exiting_Msg)
        Verf_Output()
        sys.exit(0)

    #---------GUI BOOT----------------    
    if Main_Inp == "gui":
        Pass_Handler()
        print(Exec_Msg)
        time.sleep(0.5)
        Clear()
        GUI.Open_GUI()
        return True
    
    #-------IP OUTPUT------------------   
    if Main_Inp == ("ip"):
        Pass_Handler()
        IP_Show.IP_Show()
        return True

    #-------DNS LOOKUP------------------
    if Main_Inp == ("dns"):
        Pass_Handler()
        Dns_Lookup.Dns_Main(Main_Inp, Done_Msg)
        return True

    #--------TCP SCAN------------------
    if Main_Inp == ("tcp"):
        Pass_Handler()
        subprocess.run('nmap -p 1-65535 localhost', shell=True)
        time.sleep(5)
        return True
    
    #--------PASS GEN------------------
    if Main_Inp in ("pass", "passgen"):
        Pass_Handler()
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
    
    #-------ATK BANNER OUTPUT----------------
    if Main_Inp in ("atk", "attacks","attack"):
        Clear()
        print(Main_Banner_Atk)
        input(InpReturn)
        return True
        
    #---------Scripts-----------------------
    if Main_Inp in ("scripts", "script"):
        Clear()
        print(Main_Banner_Atk)
        input(InpReturn)
        return True
    
    #---------Apps---------------------------
    if Main_Inp in ("apps", "app"):
        Clear()
        print(Main_Banner_Apps)
        input(InpReturn)
        return True
    
    #-------Terminal---------------------------
    if Main_Inp in ("term","terminal"):
        Pass_Handler()
        subprocess.run("nohup ghostty",shell=True)

    #----------Tor-----------------------------
    if Main_Inp in ("tor","browser"):
        Pass_Handler()
        try:
           print(Exec_Msg)
           time.sleep(0.5)
           subprocess.run("nohup torbrowser-launcher",shell=True)
        except Exception:
            print(Exec_Failed_Msg)
            return True
        else:
            print(Done_Msg)
            return True
        
    #---------Info-------------------
    if Main_Inp == "info":
        Clear()
        print(Main_Banner_Info)
        input(InpReturn)
        return True
    
    #---------Back-----------
    if Main_Inp == "back":
        import Netron
        Netron.Netron_Handler()
        return True