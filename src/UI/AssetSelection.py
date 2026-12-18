from . import UIGradient as uig 
from . import HomescreenSelection as home 
from .RootController import initialse_window_root, clear_root
import customtkinter as ctk  

#Just add to the list for more assets of specific asset type
#Add more keys for more asset_types - ensure consistency from HomesceenSelection.py
asset_type_assets = {
    "Building": ["House"]
}
MAX_COLUMN = 3 #Maximum number of columsn for multiple assets 

#Go back to homescreen 
def back(root, error_mesage=None):
    clear_root(root=root)
    home.intialise_homescreen(root=root, error_message=error_mesage)

def progress_to_asset_generation(root, asset, asset_type):
    clear_root(root=root)
    from .AssetGenerationInterface import initialise_generation_form
    initialise_generation_form(root, asset, asset_type)

def generate_asset_selection(root, asset_type): 
    asset_types = asset_type_assets.keys()
    
    if asset_type not in asset_types:
        print("Unable to find asset type")
        back(root, error_mesage="Invalid asset type. Please try again.") 
        #Instantly go back to Homescreen 

    initialse_window_root(root=root, geometry="800x800", title="Asset Selection")
    assets = asset_type_assets[asset_type] #Collect list of assets

    #Create the gradient frame 
    gradient_frame = uig.create_main_frame(root)
    gradient_frame.pack(fill="both", expand=True, padx=0, pady=0)

    #Create back button to go back to the homescreen
    back_button = ctk.CTkButton(gradient_frame, text="← Back", font=("Arial", 24), corner_radius=20, hover=True, 
                                text_color="#ffffff", bg_color="#1B2855", command=lambda: back(root=root))
    back_button.place(relx=0.0, rely=0.05)#Use place for specific coordinates widget placement 
    #Create asset type label and instruction label (with centre frame)
    asset_type_label = ctk.CTkLabel(gradient_frame, text="Asset type: " + asset_type, font=("Arial", 24), 
                                    text_color="#ffffff", bg_color="#1B2855", border_width=2, border_color="#ffffff")
    asset_type_label.place(relx=0.0, rely=0.1)

    instruction_label = ctk.CTkLabel(gradient_frame, text="Select an asset from the following buttons to begin generating", 
                     font=("Arial", 24), text_color="#ffffff", bg_color="#1B2855")
    instruction_label.pack(pady=20)

    asset_button = ctk.CTkButton(gradient_frame, text=assets[0], font=("Arial", 18), corner_radius=4, hover=True, 
                                       text_color="#ffffff", bg_color="#1B2855", border_width=2, border_color="#ffffff", 
                                       command = lambda: progress_to_asset_generation(root, asset=assets[0], asset_type=asset_type))
    asset_button.pack()
        
   

