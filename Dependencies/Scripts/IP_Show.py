import subprocess
from Dependencies.Common.Stored import InpReturn, Clear


def IP_Show():
    subprocess.run('ip a', shell=True)
    input(InpReturn)
    Clear()
    return True
