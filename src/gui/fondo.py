def animation(np,canva):
    number_particles = 50
    particulas = []
    width_window = root.winfo_screenwidth()
    height_window = root.winfo_screenheight()
    for _ in range(number_particles):
        x = np.random.randint(0, width_window)
        y = np.random.randint(0, height_window)
        id = canva.create.oval()
def fondo():
    return