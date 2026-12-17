from .RootController import initialse_window_root, clear_root
from . import UIGradient as uig 
from .AssetSelection import generate_asset_selection
import customtkinter as ctk  

def back(root, asset_type):
    clear_root(root)
    generate_asset_selection(root=root, asset_type=asset_type) #Retain asset type 

def house_form(root, asset):
    print("In Progress...")

def initialise_generation_form(root, asset, asset_type): 
    initialse_window_root(root=root, geometry="800x800", title="Asset Generation of " + asset)
    gradient_frame = uig.create_main_frame(root)
    gradient_frame.pack(fill="both", expand=True, padx=0, pady=0)

    back_button = ctk.CTkButton(gradient_frame, text="← Back", font=("Arial", 24), corner_radius=20, hover=True, 
                                    text_color="#ffffff", bg_color="#1B2855", command=lambda: back(root=root))
    back_button.pack(anchor="nw")
    asset_label = ctk.CTkLabel(gradient_frame, text="Asset: " + asset, font=("Arial", 24), 
                                text_color="#ffffff", bg_color="#1B2855", border_width=2, border_color="#ffffff")
    asset_label.pack(anchor="nw", pady=20)