import tkinter as tk
def button_init(frame, fc):
    frame_Button = tk.Frame(frame)
    frame_Button.pack(side="bottom", pady=20)
    button_start = tk.Button(frame_Button, text="Start", font=("Arial", 16), command=lambda: print("Button clicked!"))
    button_start.pack(side="left",)
    button_historial = tk.Button(frame_Button, text="historial de victorias", font=("Arial", 16), command=fc)
    button_historial.pack(side="left")
    return frame

def Button_record(frame, fc):
    frame_Button1 = tk.Frame(frame)
    frame_Button1.pack(side="bottom", pady=20)
    button_historial = tk.Button(frame_Button1, text="Regresar al menu principal", font=("Arial", 16), command=fc)
    button_historial.pack(pady=30)
    return frame