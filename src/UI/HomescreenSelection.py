import tkinter as tk 
import customtkinter as ctk 
import UIGradient as uig 

from AssetSelection import generate_asset_selection

asset_types = ["Building"]

def progress_to_asset_selection(asset_type):
    generate_asset_selection(asset_type)

def intialise_homescreen(error_message=None): 
    #Initialising the root
    root = tk()
    root.title("Home")
    root.geometry("300x200")

    #Create a frame
    frame = tk.Frame(root, padding=10)
    frame.grid()
    frame.config(bg="#3D319B") #Dark Slate Blue background colour

    if error_message is not None: 
        err = uig.create_error_label(frame, error_message)
        err.pack(pady=40)

    #Creating relevant labels
    label_welcome = tk.Label(frame, text="WELCOME TO ASSET GENERATION", 
                     font=("Arial", 24), fg="#ffffff") #Label with white text in font Arial of size 24 
    label_welcome.pack()
    label_instructions = tk.Label(frame, 
                                  text="Select a certain asset type from below to start generating!", 
                                  font=("Arial", 18), fg="#ffffff")
    label_instructions.pack()

    button = ctk.CTkButton(frame, text=asset_types[0], font=("Arial", 18), corner_radius=4, 
                           hover=True, bg_color="#1B2855", border_width=2, border_color="#ffffff", 
                           text_color="#ffffff", command=lambda: progress_to_asset_selection(asset_types[0]))
    button.pack(padx=20, pady=20)

    root.mainloop()