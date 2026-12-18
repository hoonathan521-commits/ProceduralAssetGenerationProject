from .RootController import initialse_window_root, clear_root
from . import UIGradient as uig 
from .AssetSelection import generate_asset_selection
import customtkinter as ctk  
import os 

imported_files = ["test.obj", "test2.obj", "test3.obj", "test4.obj", "test5.obj"]

def back(root, asset_type):
    clear_root(root)
    generate_asset_selection(root=root, asset_type=asset_type) #Retain asset type 

def house_form(root, asset):
    print("In Progress...")

def initialise_generation_form(root, asset, asset_type, error_message=None): 
    initialse_window_root(root=root, geometry="800x800", title="Asset Generation of " + asset)
    gradient_frame = uig.create_main_frame(root)
    gradient_frame.pack(fill="both", expand=True, padx=0, pady=0)
    y_offset = 0.0 #For error messaages 

    if error_message is not None: 
            err = uig.create_error_frame(gradient_frame)
            err.place(relx=0.0, rely=0.0, relwidth=1, relheight=0.2)
            err_label = ctk.CTkLabel(err, text="ERROR: " + error_message, font=("Arial", 15), text_color="#ffffff")
            err_label.pack(pady=50)
            y_offset=0.15

    
    back_button = ctk.CTkButton(gradient_frame, text="← Back", font=("Arial", 24), corner_radius=20, hover=True, 
                                        text_color="#ffffff", bg_color="#1B2855", command=lambda: back(root=root, asset_type=asset_type))
    back_button.place(relx=0.0, rely=0.05+y_offset)
    asset_label = ctk.CTkLabel(gradient_frame, text="Asset: " + asset, font=("Arial", 24), 
                                text_color="#ffffff", bg_color="#1B2855", border_width=2, border_color="#ffffff")
    asset_label.place(relx=0.0, rely=0.1+y_offset)

    #Start with initialising the common form fiels for all asset eg import 
    import_title = ctk.CTkLabel(gradient_frame, text="Import File", font=("Arial", 18), 
                                text_color="#ffffff", fg_color="#491B55", border_color="#ffffff", border_width=2)
    import_title.place(relx=0.0, rely=0.15+y_offset)

    import_file_frame = ctk.CTkFrame(gradient_frame, bg_color="#ffffff", fg_color="#491B55", border_color="#ffffff", border_width=5)
    import_file_frame.place(relx=0.0, rely=0.2+y_offset, relwidth=1, relheight=0.25)
    import_file_frame.pack(fill="both", expand=True)
    for i, file_name in enumerate(imported_files): 
        name_label = ctk.CTkLabel(import_file_frame, text=file_name, font=("Arial", 18))
        name_label.place(relx=0.02 + (i*0.2), rely=0.25)
        remove_button = ctk.CTkButton(import_file_frame, text="Remove", corner_radius=8, 
                                      fg_color="#640505", text_color="#ffffff", font=("Arial", 16))
        remove_button.place(relx=0.02 + (i*0.2), rely=0.37)
    import_file_button = ctk.CTkButton(import_file_frame, text="Import", text_color="#ffffff", font=("Arial", 18), 
                                       corner_radius=8, bg_color="#1B2855")
    import_file_button.place(relx=0.02, rely=0.5)
    file_capacity_label = ctk.CTkLabel(import_file_frame, text=f"Imported attachments: {len(imported_files)}/5", 
                                       text_color="#ffffff", font=("Arial", 16))
    file_capacity_label.place(relx=0.75, rely=0.5)
