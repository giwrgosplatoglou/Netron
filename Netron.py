import subprocess
import time
import webbrowser
import Common.Banners.Banner as Banner
import Common.Apps.Network as Network
import Common.Commands.Commands as Commands
from manim import *




class test(Scene):
    def construct(self):
        t = Text("Manim Test")
        self.play(Write(t))
        self.wait(5)







def Netron():

    while True:
        print("                                                                 Thinking...")
        time.sleep(0.2)
        subprocess.run('clear', shell=True)
        print(Banner.mainbanner)
        netron_inp = input("                                                        ┌─> ")

        if Commands.handle(netron_inp):
            continue

        if netron_inp == "1":
            print("                                                        └─> Booting Netron Networks...")
            time.sleep(0.5)
            Network.NetworkStartup()
        if netron_inp == "2":
            print("                                                        └─> Testing Manim...")
            time.sleep(0.5)
            class test(Scene):
                def construct(self):
                    t = Text("Manim Test")
                    self.play(Write(t))
                    self.wait(5)
            





if __name__ == "__main__":
    Netron()

