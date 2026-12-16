import customtkinter as ctk 
from . import UIGradient as uig 

asset_types = ["Building"]

def progress_to_asset_selection(asset_type, root):
    print("Progressing...") 
    from .AssetSelection import generate_asset_selection
    generate_asset_selection(asset_type)

def intialise_homescreen(root, error_message=None): 
    
    #Create a frame
    frame = ctk.CTkFrame(root, fg_color="#1B2855")
    frame.pack(fill="both", expand=True)

    if error_message is not None: 
        err = uig.create_error_label(frame, error_message)
        err.pack(pady=40)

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
                           text_color="#ffffff", command=lambda: progress_to_asset_selection(asset_types[0], root))
    button.pack(padx=20, pady=20)

    root.mainloop()