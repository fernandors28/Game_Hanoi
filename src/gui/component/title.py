
def title_main(frame,tk):
    Label = tk.Label(frame, text="Hanoi", font=("Arial", 24))
    Label.pack(pady=20)
    return frame

def title_record(frame,tk):
    Label = tk.Label(frame, text="Historial", font=("Arial", 24))
    Label.pack(pady=20)
    return frame

def title_dificulty(frame,tk):
    Label = tk.Label(frame, text="Seleccione la dificultad", font=("Arial", 24))
    Label.pack(pady=20)
    return frame