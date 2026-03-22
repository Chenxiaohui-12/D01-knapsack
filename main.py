#D{0-1}背包问题求解器 - **程序入口**
#启动GUI界面

import tkinter as tk
from src.gui import D01KnapsackGUI

if __name__ == "__main__":
    root = tk.Tk()
    app = D01KnapsackGUI(root)
    root.mainloop()