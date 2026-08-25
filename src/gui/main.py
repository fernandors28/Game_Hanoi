
from tkinter import *
from gui.component.button import button_init
from gui.component.title import title_main
import tkinter as tk
import numpy as np

def Window():
   
    root = tk.Tk()
    root.update_idletasks()
    ancho = root.winfo_screenwidth()
    alto = root.winfo_screenheight()
    root.geometry(f"{ancho-1}x{alto-1}+0+0")
    title_main(root,tk)
    button_init(root,tk)

    root.mainloop()


if __name__ == "__main__":
    Window()