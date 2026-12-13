import subprocess
import time
from Dependencies.Common.Handles import Clear
from Dependencies.Tui.Banners.Banner import Netron_Ai_Banner

def Jarvis_Cli():
    Clear()
    print(Netron_Ai_Banner)
    subprocess.run("nohup ollama serve & disown",shell=True)
    time.sleep(0.5)
    subprocess.call("ollama run qwen3:4b",shell=True)
    Clear()
    input("->")
    
Jarvis_Cli()