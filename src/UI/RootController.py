def initialse_window_root(root, geometry, title): #Initialises the root for each window
    root.geometry(geometry)
    root.title(title)

def clear_root(root):
    for widget in root.winfo_children():
        widget.destroy()