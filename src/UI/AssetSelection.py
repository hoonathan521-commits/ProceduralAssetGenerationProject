import UIGradient as uig 
import HomescreenSelection as home 
import tkinter as tk 
import customtkinter as ctk  

#Just add to the list for more assets of specific asset type
#Add more keys for more asset_types - ensure consistency from HomesceenSelection.py
asset_type_assets = {
    "Building": ["House"]
}

#Go back to homescreen 
def back(root, error_mesage=None):
    if root is not None: 
        root.destroy()
        root = None 
    home.intialise_homescreen(error_message=error_mesage)

def generate_asset_selection(asset_type):
    asset_types = asset_type_assets.keys()
    if asset_type not in asset_types:
        error_message = "Invalid asset type. Please try again. "
        back(None, error_mesage=error_message) #Instantly go back to Homescreen 

    root = tk.Tk()
    root.title("Asset Selection")
    root.geometry("300x200")

    #Create the gradient frame 
    gradient_frame = uig.create_main_frame(root)
    gradient_frame.pack()
    #Create instruction label 
    instruction_label = tk.Label(gradient_frame, text="Select an asset from the following buttons to begin generating", 
                     font=("Arial", 24), fg="#ffffff")
    instruction_label.pack(pady=40)
