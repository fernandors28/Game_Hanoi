
from gui.component.button import button_init
from gui.component.title import title_main
def Create_window_init(root, tk ,regresar):
    frame = tk.Frame(root)
    title_main(frame, tk)
    button_init(frame, tk)
    return frame