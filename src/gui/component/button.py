import tkinter as tk
def button_init(frame, fc1, fc2):
    frame_Button = tk.Frame(frame)
    frame_Button.pack(side="bottom", pady=20)
    button_start = tk.Button(frame_Button, text="Start", font=("Arial", 16), command=fc2)
    button_start.pack(side="left",)
    button_historial = tk.Button(frame_Button, text="historial de victorias", font=("Arial", 16), command=fc1)
    button_historial.pack(side="left")
    return frame

def Button_record(frame, fc):
    frame_Button1 = tk.Frame(frame)
    frame_Button1.pack(side="bottom", pady=20)
    button_historial = tk.Button(frame_Button1, text="Regresar al menu principal", font=("Arial", 16), command=fc)
    button_historial.pack(pady=30)
    return frame

def Play_Game(frame, fc1):
    frame_Button3 = tk.Frame(frame)
    frame_Button3.pack(side="bottom", pady=20)
    button_play = tk.Button(frame_Button3, text="play", font=("Arial", 16))
    button_play.pack(side="left")
    button_back = tk.Button(frame_Button3, text="regresar", font=("Arial", 16), command=fc1)
    button_back.pack(side="left")
    return frame