import sys
import subprocess
import time
import shutil
from Dependencies.Tui.Banners.Banner import Main_Banner_Atk, Main_Banner_Apps,Main_Banner_Info,Main_Banner,Main_Banner_Apps_More,Main_Banner_Gui
from Dependencies.Gui import Gui as GUI
from Dependencies.Common.Stored import InpMsg,InpReturn,Done_Msg,Exec_Msg,Exec_Failed_Msg,Exiting_Msg,Banner_Handler
import time
from Dependencies.Scripts import Dns_Lookup as Dns_Lookup
from Dependencies.Scripts import IP_Show as IP_Show
from Dependencies.Common.Stored import Clear,Pass_Handler
import webbrowser
from Dependencies.Tui.Intros.Rainbow_Intro import Part_1,Part_2

#---------GLOBAL COMMANDS----------------
def Handle_Cmd(cmd):
    Main_Inp = cmd.strip().lower()

    #----------Exit---------------------
    if Main_Inp == ("exit"):
        print(Exiting_Msg)
        sys.exit(0)

    #---------GUI----------------    
    if Main_Inp == "gui":
        Pass_Handler()
        print(Exec_Msg)
        time.sleep(0.5)
        Clear()
        GUI.Open_GUI()
        Banner_Handler(Main_Banner_Gui)
        while True:
            Clear()
    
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
        print(Main_Banner)
        input(InpReturn)
        return True
    
    #---------Apps---------------------------
    if Main_Inp in ("apps", "app"):
        Clear()
        Banner_Handler(Main_Banner_Apps)
        Apps_Inp = input(InpMsg)
        if Apps_Inp == ("more"):
            Clear()
            Banner_Handler(Main_Banner_Apps_More)
            input(InpReturn)
        return True

    if Main_Inp == ("steam"):
        try:
            Pass_Handler()
            subprocess.run("nohup steam & disown",shell=True)
        except Exception:
            print(Exec_Failed_Msg + "Not Installed?")
        else:
            print(Done_Msg)
            return True
        
    if Main_Inp in ("yt","youtube"):
        try:
            Pass_Handler()
            webbrowser.open("youtube.com")
        except Exception:
            print(Exec_Failed_Msg + "No Browser?")
        else:
            print(Done_Msg)
            return True

    if Main_Inp in ("vscode","code","vs"):
        try:
            Pass_Handler()
            subprocess.run("nohup code & disown",shell=True)
        except Exception:
            print(Exec_Failed_Msg + "Not Installed?")
        else:
            print(Done_Msg)
            return True

    if Main_Inp == ("discord"):
        try:
            Pass_Handler()
            subprocess.run("nohup discord & disown",shell=True)
        except Exception:
            print(Exec_Failed_Msg + "Not Installed?")
        else:
            print(Done_Msg)
            return True

    if Main_Inp in ("browser","web"):
        try:
            Pass_Handler()
            webbrowser.open("")
        except Exception:
            print(Exec_Failed_Msg + "No Browser?")
        else:
            print(Done_Msg)
            return True
    
    #-------Terminal---------------------------
    if Main_Inp in ("term","terminal"):
        try:
           Pass_Handler()
           subprocess.run("nohup kitty & disown",shell=True)
        except Exception:
            print(Exec_Failed_Msg + "Not Installed?")
            return True
        else:
            print(Done_Msg)
            return True
  
    #----------Tor-----------------------------
    if Main_Inp in ("tor","browser"):
        Pass_Handler()
        try:
           print(Exec_Msg)
           time.sleep(0.5)
           subprocess.run("nohup torbrowser-launcher & disown",shell=True)
        except Exception:
            print(Exec_Failed_Msg + "Not Installed?")
            return True
        else:
            print(Done_Msg)
            return True
        
    #---------Info-------------------
    if Main_Inp == ("info"):
        Clear()
        print(Main_Banner_Info)
        input(InpReturn)
        return True

    if Main_Inp == ("banner"):
        Clear()
        print(Main_Banner)
        input(InpReturn)

    #---------Back-----------
    if Main_Inp == ("back"):
        import Netron
        Netron.Netron_Handler()
        return True
