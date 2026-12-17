import customtkinter as ctk 
from . import UIGradient as uig 
from .RootController import initialse_window_root, clear_root

asset_types = ["Building"]

def progress_to_asset_selection(root, asset_type):
    from .AssetSelection import generate_asset_selection
    clear_root(root=root) #Clear original root 
    generate_asset_selection(root, asset_type)

def intialise_homescreen(root, error_message=None): 
    #Create a frame
    initialse_window_root(root=root, geometry="800x300", title="Home")
    frame = ctk.CTkFrame(root, fg_color="#1B2855")
    frame.pack(fill="both", expand=True)

    if error_message is not None: 
        err = uig.create_error_frame(frame)
        err.pack(fill="both", expand=True)
        err_label = ctk.CTkLabel(err, text="ERROR: " + error_message, font=("Arial", 15), text_color="#ffffff")
        err_label.pack(pady=50)

    #Creating relevant labels
    label_welcome = ctk.CTkLabel(frame, text="WELCOME TO ASSET GENERATION", 
                     font=("Arial", 24), text_color="#ffffff") #Label with white text in font Arial of size 24 
    label_welcome.pack()
    label_instructions = ctk.CTkLabel(frame, 
                                  text="Select a certain asset type from below to start generating!", 
                                  font=("Arial", 18), text_color="#ffffff")
    label_instructions.pack()

    button = ctk.CTkButton(frame, text=asset_types[0], font=("Arial", 18), corner_radius=4, 
                           hover=True, bg_color="#3D319B", border_width=2, border_color="#ffffff", 
                           text_color="#ffffff", command=lambda: progress_to_asset_selection(root=root, asset_type=asset_types[0]))
    button.pack(padx=20, pady=20)