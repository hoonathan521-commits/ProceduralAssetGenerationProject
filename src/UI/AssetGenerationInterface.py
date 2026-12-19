from .RootController import initialse_window_root, clear_root
from . import UIGradient as uig 
from .AssetSelection import generate_asset_selection
import customtkinter as ctk 
from customtkinter import filedialog 
import os 

imported_files = []

IMPORT_FILE_CAPACITY = 5
number_of_floors=1

def back(root, asset_type):
    clear_root(root)
    generate_asset_selection(root=root, asset_type=asset_type) #Retain asset type 

def define_form_sections(master, text):
    return ctk.CTkLabel(master, text=text, font=("Arial", 18), text_color="#ffffff", 
                        fg_color="#491B55", border_color="#ffffff", border_width=2)

def generate_checkboxes(master, checkbox_strings, min_relx, min_rely, number_of_columns): 
    check_var = ctk.StringVar(value="off")
    for i, checkbox_name in checkbox_strings: 
        checkbox = ctk.CTkCheckBox(master, text=checkbox_name, variable=check_var, 
                                   onvalue="on", offvalue="off")
        checkbox.place(relx=min_relx + ((i%number_of_columns)*(1/number_of_columns)), 
                       rely=min_rely + ((i//number_of_columns)*0.03))
        
def generate_radiobuttons(master, radiobutton_strings, min_relx, min_rely, number_of_columns):
    radio_var = ctk.StringVar(value="None") #Default value to None
    for i, radio_name in radiobutton_strings: 
        radiobutton = ctk.CTkRadioButton(master, text=radio_name, variable=radio_var, value=radio_name) 
        #Leave the value of the radio button the same for consistency
        radiobutton.place(relx=min_relx + ((i%number_of_columns)*(1/number_of_columns)), 
                       rely=min_rely + ((i//number_of_columns)*0.03))


def house_form(frame, asset):
    #Floor Slider
    floors_label = define_form_sections(frame, "Floors")
    floors_label.place(relx=0.0, rely=0.55)
    number_of_floors_label = ctk.CTkLabel(frame, text="Number of floors:", font=("Arial", 15), 
                                          text_color="#ffffff")
    number_of_floors_label.place(relx=0.1, rely=0.57)
    floors_slider = ctk.CTkSlider(frame, from_=1, to=3)
    floors_slider.place(relx=0.5, rely=0.57)
    floors_label = ctk.CTkLabel(frame, text="Floors: " + number_of_floors, font=("Arial", 15), text_color="#ffffff")
    floors_label.place(relx=0.9, rely=0.57)
    min_floor_label = ctk.CTkLabel(frame, text="1", font=("Arial", 15), text_color="#ffffff")
    min_floor_label.place(relx=0.5, rely=0.6)
    max_floor_label = ctk.CTkLabel(frame, text="3", font=("Arial", 15), text_color="#ffffff")
    max_floor_label.place(relx=0.5 + floors_slider.winfo_width()/100, rely=0.6)

    #Style of House 
    style_label = define_form_sections(frame, "Styles")
    style_label.place(relx=0.0, rely=0.63)
    style_names = ["Futuristic", "Cartoony", "Simplistic", "Modern", "Ambandoned", "Ragged"]
    generate_radiobuttons(frame, radiobutton_strings=style_names, min_relx=0.1, min_rely=0.65, number_of_columns=4)

    #Doors
    doors_label = define_form_sections(frame, "Doors")
    doors_label.place(relx=0.0, rely=0.7)
    door_types = ["Front Door", "Back Door", "Side Door"]
    current_rely=0.71
    for i, types in enumerate(door_types): 
        #The following labels will have no variable assigned to them as we dont need to change them
        ctk.CTkLabel(frame, text=types, font=("Arial", 20), text_color="#ffffff").place(relx=0.1, rely=current_rely)
        current_rely += 0.01
        need_slider = True 
        if i == 1: 
            need_slider = False 
        if need_slider: 
            current_rely += 0.03 

        ctk.CTkLabel(frame, text="Windows:", font=("Arial", 16), text_color="#ffffff").place(relx=0.2, rely=current_rely)
        generate_radiobuttons(frame, ["None", "Circular", "Square"], min_relx=0.3, min_rely=current_rely)
        current_rely += 0.01
        ctk.CTkLabel(frame, text="Has Steps:", font=("Arial", 16), text_color="#ffffff").place(relx=0.2, rely=current_rely)
        generate_radiobuttons(frame, ["Yes", "No"],  min_relx=0.3, min_rely=current_rely)
        current_rely += 0.01
        ctk.CTkLabel(frame, text="Doorknob:", font=("Arial", 16), text_color="#ffffff").place(relx=0.2, rely=current_rely)
        generate_radiobuttons(frame, ["Spherical", "Handle"], min_relx=0.3, min_rely=current_rely)
        current_rely += 0.01
        
    


def import_file(imported_file_frame):
    filepath = filedialog.askopenfilename(
        title="Select reference OBJ file", 
        initialdir=".", #Start at downloads
        filetypes=[("OBJ files", ".obj")]
    )
    global imported_files #For modification
    error_message = None
    if filepath: 
        filename = os.path.basename(filepath)
        if len(imported_files) < IMPORT_FILE_CAPACITY:
            if filename not in imported_files: 
                imported_files.append(filename) 
                error_message = None 
            else: 
                error_message = f"ERROR: {filename} was already imported"
        else: 
            error_message = f"ERROR: Number of imported files already at capacity {IMPORT_FILE_CAPACITY}"
    else: 
        error_message = f"ERROR: Unable to add the file. Please try again."

    if error_message: 
        error_label = ctk.CTkLabel(imported_file_frame, text=error_message, font=("Arial", 24), 
                                   text_color="#E51717")
        error_label.place(relx=0.02, rely=0.45)

def remove_file(file, imported_file_frame):
    global imported_files
    removed_file = imported_files.remove(file)
    if not removed_file: 
        error_label = ctk.CTkLabel(imported_file_frame, text="ERROR: Unable to remove file. Please try again.", 
                                   font=("Arial", 24), text_color="#E51717")
        error_label.place(relx=0.02, rely=0.45)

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
                                      fg_color="#640505", text_color="#ffffff", font=("Arial", 16), 
                                      command = lambda: remove_file(file=file_name))
        remove_button.place(relx=0.02 + (i*0.2), rely=0.37)
    import_file_button = ctk.CTkButton(import_file_frame, text="Import", text_color="#ffffff", font=("Arial", 18), 
                                       corner_radius=8, bg_color="#1B2855", command= lambda: import_file(imported_file_frame=import_file_frame))
    import_file_button.place(relx=0.02, rely=0.5)
    file_capacity_label = ctk.CTkLabel(import_file_frame, text=f"Imported attachments: {len(imported_files)}/5", 
                                       text_color="#ffffff", font=("Arial", 16))
    file_capacity_label.place(relx=0.75, rely=0.5)
