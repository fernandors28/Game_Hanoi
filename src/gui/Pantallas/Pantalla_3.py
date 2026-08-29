from gui.component.button import Play_Game
from gui.component.title import title_dificulty
import tkinter as tk

def Create_Menu_Dificulty(root, main):
    Frame = tk.Frame(root)
    title_dificulty(Frame,tk)
    Play_Game(Frame, main)
    return Frame