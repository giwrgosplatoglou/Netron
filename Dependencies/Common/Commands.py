import sys
import subprocess
import time
import shutil
from Dependencies.Tui.Banners.Banner import Pentest_Banner, Apps_Banner, Info_Banner, Menu_Banner, Gui_Banner,Tools_Banner
from Dependencies.Gui import Gui as GUI
from Dependencies.Common.Msg import InpMsg,InpReturn,Done_Msg,Exec_Msg,Exec_Failed_Msg,Exiting_Msg
import time
from Dependencies.Common.Scripts.Netron_Scripts import Dns_Lookup as Dns_Lookup
from Dependencies.Common.Scripts.Netron_Scripts import IP_Show as IP_Show
from Dependencies.Common.Handles import Clear
import webbrowser

#---------GLOBAL COMMANDS----------------
def Handle_Cmd(cmd):
    Main_Inp = cmd.strip().lower()

    #----------Exit---------------------
    if Main_Inp == ("exit"):
        print(Exiting_Msg)
        sys.exit(0)

    #---------GUI----------------    
    if Main_Inp == "gui":
        print(Exec_Msg)
        time.sleep(0.5)
        Clear()
        GUI.Open_GUI()
        print(Gui_Banner)
        input(InpReturn)
        return True
    
    #-------IP OUTPUT------------------   
    if Main_Inp == ("ip"):
        IP_Show.IP_Show()
        return True

    #-------DNS LOOKUP------------------
    if Main_Inp == ("dns"):
        Dns_Lookup.Dns_Main(Main_Inp, Done_Msg)
        return True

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
    
    #-------Pentesting----------------
    if Main_Inp in ("pentest","pen","pentesting"):
        Clear()
        print(Pentest_Banner)
        input(InpReturn)
        return True
        
    #---------Scripts-----------------------
    if Main_Inp in ("scripts", "script"):
        Clear()
        print(Menu_Banner)
        input(InpReturn)
        return True

    if Main_Inp in ("tools","tool"):
        Clear()
        print(Tools_Banner)
        input(InpReturn)
        return True
    
    #---------Apps---------------------------
    if Main_Inp in ("apps", "app"):
        Clear()
        print(Apps_Banner)
        input(InpReturn)

    #-------------Start Steam---------------
    if Main_Inp == ("steam"):
        try:
            subprocess.run("nohup steam & disown",shell=True)
        except Exception:
            print(Exec_Failed_Msg + "Not Installed?")
        else:
            print(Done_Msg)
            return True
        
    #-----------Start Youtube-----------
    if Main_Inp in ("yt","youtube"):
        try:
            webbrowser.open("youtube.com")
        except Exception:
            print(Exec_Failed_Msg + "No Browser?")
        else:
            print(Done_Msg)
            return True
        
    #------------Start VSCode----------------
    if Main_Inp in ("vscode","code","vs"):
        try:
            subprocess.run("nohup code & disown",shell=True)
        except Exception:
            print(Exec_Failed_Msg + "Not Installed?")
        else:
            print(Done_Msg)
            return True
        
    #----------Start Discord-------------
    if Main_Inp == ("discord"):
        try:
            subprocess.run("nohup discord & disown",shell=True)
        except Exception:
            print(Exec_Failed_Msg + "Not Installed?")
        else:
            print(Done_Msg)
            return True
        
    #----------Start Browser-----------
    if Main_Inp in ("browser","web"):
        try:
            webbrowser.open("")
        except Exception:
            print(Exec_Failed_Msg + "No Browser?")
        else:
            print(Done_Msg)
            return True
    
    #-------Start Terminal---------------------------
    if Main_Inp in ("term","terminal"):
        try:
           subprocess.run("nohup kitty & disown",shell=True)
        except Exception:
            print(Exec_Failed_Msg + "Not Installed?")
            return True
        else:
            print(Done_Msg)
            return True
  
    #----------Start Tor-----------------------------
    if Main_Inp in ("tor","browser"):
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
        
    #---------Show Info-------------------
    if Main_Inp == ("info"):
        Clear()
        print(Info_Banner)
        input(InpReturn)
        return True

    #--------Show Banner------------
    if Main_Inp == ("banner"):
        Clear()
        print(Menu_Banner)
        input(InpReturn)

    #--------Jarvis AI--------------
    if Main_Inp in ("ai","jarvis"):
        from Dependencies.Common.AI_Models.Jarvis import Jarvis_Cli
        Clear()
        Jarvis_Cli()
        time.sleep(5)
    
    #---------Back-----------
    if Main_Inp == ("back"):
        import Netron
        Netron.Netron_Handler()
        return True
