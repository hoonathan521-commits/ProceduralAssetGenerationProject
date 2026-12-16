from . import UIGradient as uig 
from . import HomescreenSelection as home 
import tkinter as tk 
import customtkinter as ctk  

#Just add to the list for more assets of specific asset type
#Add more keys for more asset_types - ensure consistency from HomesceenSelection.py
asset_type_assets = {
    "Building": ["House"]
}
MAX_COLUMN = 3 #Maximum number of columsn for multiple assets 

#Go back to homescreen 
def back(root, error_mesage=None):
    home.intialise_homescreen(root=root, error_message=error_mesage)

def progress_to_asset_generation(asset, root):
    print("Progressing...")

def generate_asset_selection(asset_type):
    #back(None, error_mesage="Unable to go to asset selection. Please try again.")
    asset_types = asset_type_assets.keys()
    has_message = False #Determines an error/success has been made at this window

    if asset_type not in asset_types:
        print("Unable to find asset type")
        back(None, error_mesage="Invalid asset type. Please try again.") 
        #Instantly go back to Homescreen 

    assets = asset_type_assets[asset_type] #Collect list of assets

    root = ctk.CTk()
    root.title("Asset Selection")
    root.geometry("300x200")

    #Create the gradient frame 
    gradient_frame = uig.create_main_frame(root)
    gradient_frame.pack()

    #Create back button to go back to the homescreen
    back_button = ctk.CTkButton(gradient_frame, text="← Back", font=("Arial", 24), corner_radius=20, hover=True, 
                                text_color="#ffffff", bg_color="#3D319B", command=lambda: back(root))
    back_button.pack()
    #Create asset type label and instruction label 
    asset_type_label = ctk.CTkLabel(gradient_frame, text="Asset type:" + asset_type, font=("Arial", 24), 
                                    text_color="#ffffff", bg_color="#3D319B", border_width=2, border_color="#ffffff")
    asset_type_label.pack(pady=40)
    instruction_label = ctk.CTkLabel(gradient_frame, text="Select an asset from the following buttons to begin generating", 
                     font=("Arial", 24), text_color="#ffffff")
    instruction_label.pack(pady=40)

    if len(assets) == 1: 
        asset_button = ctk.CTkButton(gradient_frame, text=assets[0], font=("Arial", 18), corner_radius=4, hover=True, 
                                   text_color="#ffffff", bg_color="#1B2855", border_width=2, border_color="#ffffff")
        asset_button.pack()
    else: 
        if has_message:
            rows = 6
        else: 
            rows = 5

        #UNCOMMENT BELOW BLOCK STRING for (row, 3) grid of buttons
        """
        for i, asset in enumerate(assets): 
            row = i // MAX_COLUMN
            col = i % MAX_COLUMN 
            asset_button = ctk.CTkButton(gradient_frame, text=asset, font=("Arial", 18), corner_radius=4, hover=True, 
                                   text_color="#ffffff", bg_color="#1B2855", border_width=2, border_color="#ffffff")
            asset_button.grid(row=row+rows, column=col, padx=10, pady=10)
        """

