
from gui.component.button import button_init
from gui.component.title import title_main
import tkinter as tk
def Create_window_init(root,regresar, start):
    
    frame = tk.Frame(root)
    frame.pack(fill= "both", expand=True)
    
    title_main(frame, tk)
    button_init(frame, regresar,start)
    return frame