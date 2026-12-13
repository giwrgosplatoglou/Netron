import subprocess
from Dependencies.Common.Msg import InpReturn
from Dependencies.Common.Handles import Clear


def IP_Show():
    subprocess.run('ip a', shell=True)
    input(InpReturn)
    Clear()
    return True
