
import tkinter as tk

from gui.Pantallas.Pantalla_1 import Create_window_init
from gui.Pantallas.Pantalla_2 import Create_Window_Record


open_frame = None

def Window():
    global open_frame
    root = tk.Tk()
   
    root.update_idletasks()
    ancho = root.winfo_screenwidth()
    alto = root.winfo_screenheight()
    root.geometry(f"{ancho-1}x{alto-1}+0+0")
    def view_init():
       global open_frame
       if open_frame is not None:
           open_frame.destroy()
       open_frame = Create_window_init(root, View_record)
       open_frame.pack(fill= "both", expand=True)
    def View_record():
      global open_frame
      if open_frame is not None:
          open_frame.destroy()
      open_frame = Create_Window_Record(root, tk, view_init)
      open_frame.pack(fill="both", expand=True)
    view_init()
    root.mainloop()

if __name__ == "__main__":
    Window()








#def view_init():
#        global open_frame
#        if open_frame is not None:
#            open_frame.destroy()
#        open_frame = Create_window_init(root, tk, View_record)
#        open_frame.pack(pady=100)
#
#    def View_record():
#        global open_frame
#        if open_frame is not None:
#            open_frame.destroy()
#        open_frame = Create_Window_Record(root, tk, view_init)
#        open_frame.pack(fill="both", expand=True)
#    view_init()
#    