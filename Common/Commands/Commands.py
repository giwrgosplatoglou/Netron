import sys
import subprocess
import time
import webbrowser
from Common.Apps import Network
from Common.Gui import Gui as GUI

Help = """                                                            └─> Help on what?
                                                        ┌──────────────────────────┐
                                                        │1.   ---  Networks ---     │ 
                                                        │2.   ---   Tools   ---     │
                                                        │3.   ---    ...    ---     │ 
                                                        │4.   ---    ...    ---     │
                                                        │5.   ---    ...    ---     │ 
                                                        │6.   ---    ...    ---     │
                                                        │7.   ---    ...    ---     │  
                                                        │8.   ---    ...    ---     │  
                                                        │9.   ---    ...    ---     │    
                                                        │10.  ---    ...    ---     │ 
                                                        │11.  ---    ...    ---     │   
                                                        │12.  ---Quit Netron---            
                                                        └─>
"""

Net_Help = """                                                        └─> Help on what?
                                                        ┌──────────────────────────┐
                                                        │1.   ---  Networks ---     │ 
                                                        │2.   ---   Tools   ---     │
                                                        │3.   ---    ...    ---     │ 
                                                        │4.   ---    ...    ---     │
                                                        │5.   ---    ...    ---     │ 
                                                        │6.   ---    ...    ---     │
                                                        │7.   ---    ...    ---     │  
                                                        │8.   ---    ...    ---     │  
                                                        │9.   ---    ...    ---     │    
                                                        │10.  ---    ...    ---     │ 
                                                        │11.  ---    ...    ---     │   
                                                        │12.  ---Quit Netron---            
                                                        └─>
"""

Tools_Help = """                                                        └─> Help on what?
                                                        ┌──────────────────────────┐
                                                        │1.   ---  Networks ---     │ 
                                                        │2.   ---   Tools   ---     │
                                                        │3.   ---    ...    ---     │ 
                                                        │4.   ---    ...    ---     │
                                                        │5.   ---    ...    ---     │ 
                                                        │6.   ---    ...    ---     │
                                                        │7.   ---    ...    ---     │  
                                                        │8.   ---    ...    ---     │  
                                                        │9.   ---    ...    ---     │    
                                                        │10.  ---    ...    ---     │ 
                                                        │11.  ---    ...    ---     │   
                                                        │12.  ---Quit Netron---            
                                                        └─>
"""


def handle(cmd):
    """Run a global command (help/exit) and return True if it was handled."""
    main_inp = cmd.strip().lower()

    if main_inp in ("f", "help", "?", "h"):
        print(Net_Help)
        helpchoose = input("                                                        └─> ")
        if helpchoose == "1":
            print(Net_Help)
            time.sleep(0.5)
        elif helpchoose == "2":
            print(Tools_Help)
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
