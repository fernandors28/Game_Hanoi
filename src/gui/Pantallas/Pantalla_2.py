from gui.component.button import Button_record
from gui.component.title import title_record


def Create_Window_Record(root, tk,regresar): 
    frame = tk.Frame(root)
    title_record(frame, tk)
    Button_record(frame, regresar)
    return frame