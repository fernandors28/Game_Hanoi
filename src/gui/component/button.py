def button_init(frame, tk):
    button_start = tk.Button(frame, text="Start", font=("Arial", 16), command=lambda: print("Button clicked!"))
    button_start.pack(pady=10)
    button_historial = tk.Button(frame, text="historial de victorias", font=("Arial", 16), command=lambda: print("Button clicked!"))
    button_historial.pack(pady=10)
    return frame