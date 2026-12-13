import tkinter as tk 
import customtkinter as ctk 

asset_types = ["Building"] #List of asset type buttons

def intialise_homescreen(): 
    #Initialising the root
    root = tk()
    root.title("Home")
    root.geometry("300x200")

    #Create a frame
    frame = tk.Frame(root, padding=10)
    frame.grid()
    frame.config(bg="#3D319B") #Dark Slate Blue background colour

    #Creating relevant labels
    label_welcome = tk.Label(frame, text="WELCOME TO ASSET GENERATION", 
                     font=("Arial", 24))
    label_welcome.pack()
    label_instructions = tk.Label(frame, 
                                  text="Select a certain asset type from below to start generating!", 
                                  font=("Arial", 18))
    label_instructions.pack()

    button = ctk.CTkButton(frame, text=asset_types[0])
    button.pack(padx=20, pady=20)

    root.mainloop()