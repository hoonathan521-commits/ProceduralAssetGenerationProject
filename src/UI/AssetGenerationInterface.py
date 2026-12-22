from .RootController import initialse_window_root, clear_root
from . import UIGradient as uig 
from .AssetSelection import generate_asset_selection, asset_type_assets
from .HomescreenSelection import asset_types
import customtkinter as ctk 
from customtkinter import filedialog 
import os 

imported_files = []

IMPORT_FILE_CAPACITY = 5
WORD_LIMIT = 150 

previous_text = "" #Each form will only have 1 textbox no matter the asset asset type so this is easier to keep track of text
#Can change to dictionary if multiple forms have multiple textboxes 

def back(root, asset_type):
    clear_root(root)
    generate_asset_selection(root=root, asset_type=asset_type) #Retain asset type 

def define_form_sections(master, text):
    return ctk.CTkLabel(master, text=text, font=("Arial", 18), text_color="#ffffff", 
                        fg_color="#491B55", border_color="#ffffff", border_width=2)

def generate_checkboxes(master, checkbox_strings): 
    checkbox_frame = ctk.CTkFrame(master, fg_color="#1B2855")
    checkbox_frame.pack(fill="both", expand=True, padx=20)
    for checkbox_name in checkbox_strings: 
        check_var = ctk.StringVar(value="off")
        checkbox = ctk.CTkCheckBox(checkbox_frame, text=checkbox_name, variable=check_var, 
                                   onvalue="on", offvalue="off")
        checkbox.pack(side="left", padx=5)
        
def generate_radiobuttons(master, radiobutton_strings, default_value="None"):
    radio_var = ctk.StringVar(value=default_value) #Set default value
    radiobutton_frame = ctk.CTkFrame(master, fg_color="#1B2855")
    radiobutton_frame.pack(fill="both", expand=True, padx=20)
    for radio_name in radiobutton_strings: 
        radiobutton = ctk.CTkRadioButton(radiobutton_frame, text=radio_name, variable=radio_var, value=radio_name) 
        #Leave the value of the radio button the same for consistency
        radiobutton.pack(side="left", padx=5)

def generate_slider(master, title_text, min_val, max_val, default=None): 
    slider_frame = ctk.CTkFrame(master, fg_color="#1B2855")
    slider_frame.pack(fill="both", expand=True, padx=20, pady=20)
    slider_title_label = ctk.CTkLabel(slider_frame, text=title_text, font=("Arial", 15), 
                                      text_color="#ffffff", bg_color="#1B2855")
    slider_title_label.grid(row=0, column=0)

    if default is None: 
        value = min_val
    else: 
        value = default
    slider_var = ctk.IntVar(value=value)

    #Result label is defined first, then slider and position is defined and then result label position is defined
    #This is so that result label and slider can be passed into the slider command callback
    result_label = ctk.CTkLabel(slider_frame, text=str(min_val), font=("Arial", 15), text_color="#ffffff", bg_color="#1B2855") #Will be adjustable by the slider
    slider = ctk.CTkSlider(slider_frame, from_=min_val, to=max_val, number_of_steps=max_val-min_val, variable=slider_var)
                           
    slider.grid(row=0, column=1, columnspan=2)
    result_label.grid(row=0, column=3)

    #Internal function so that slider is configured to dynamically update the label 
    def update_slider_label(value): 
        string_value = str(round(value))
        result_label.configure(text=string_value)
    slider.configure(command=update_slider_label) #Value is already directly passed when slider updates

    min_label = ctk.CTkLabel(slider_frame, text=str(min_val), font=("Arial", 15), text_color="#ffffff", bg_color="#1B2855")
    min_label.grid(row=1, column=1, sticky="w") #SPlace minlabel at the one end of the slider
    max_label = ctk.CTkLabel(slider_frame, text=str(max_val), font=("Arial", 15), text_color="#ffffff", bg_color="#1B2855")
    max_label.grid(row=1, column=2, sticky="e") #Place the maxlabel at the other end of the slider

def update_word_count(textbox, label): 
    global previous_text
    text = textbox.get("1.0", "end") #Get all the text 
    word_count = len(text.split())#Get the number of words
    label.configure(text=f"Word Count: {word_count}/{WORD_LIMIT}", text_color="#ffffff")

    if word_count > WORD_LIMIT: 
        textbox.delete("1.0", "end")
        textbox.insert("1.0", previous_text)
    else: 
        if word_count == WORD_LIMIT: 
            textbox.configure(bg_color="#640505")
            label.configure(text="AT CAPACITY!", text_color="#E51717")
        else: 
            textbox.configure(bg_color="#1B2855")
        previous_text = text 

def on_focus_event(textbox, placeholder_text, inwards=True):
    if inwards: 
        if placeholder_text == textbox.get("0.0", "end-1c"): #"end-1c" differentiates between user input and placeholder
            textbox.delete("0.0", "end")
    else: 
        if textbox.get("0.0", "end-1c") == "": 
            textbox.insert("0.0", placeholder_text)


def generate_textbox(frame, initial_text): 
    textbox_frame = ctk.CTkFrame(frame, fg_color="#1B2855")
    textbox_frame.pack(fill="both", expand=True, side="left")
    word_count_label = ctk.CTkLabel(textbox_frame, text=f"Word Count: 0/{WORD_LIMIT}", font=("Arial", 15), text_color="#ffffff")
    textbox = ctk.CTkTextbox(textbox_frame, border_color="#ffffff", border_width=2, text_color="#ffffff", 
                             bg_color="#1B2855", width=300, height=200, wrap="word")#wrap=word is used so that its wrapped on word boundaries rather than character
    textbox.grid(row=0, column=0)
    textbox.insert("0.0", initial_text) #Insert placeholder text
    word_count_label.grid(row=1, column=0, sticky="e")
    textbox.bind("<KeyRelease>", command= lambda event: update_word_count(textbox, word_count_label))

    #Have placeholder text inserted when user begins to type and removes when the user deletes everything from textbox
    textbox.bind("<FocusIn>", command=lambda event: on_focus_event(textbox, initial_text))
    textbox.bind("<FocusOut>", command=lambda event: on_focus_event(textbox, initial_text, False))

#Typically, forms should only take in frame as a single parameter and no extra parameter
def house_form(frame):
    #Floor Slider
    floors_label = define_form_sections(frame, "Floors")
    floors_label.pack(anchor="nw", pady=10)
    generate_slider(frame, "Number of floors:", 1, 3)

    #Style of House 
    style_label = define_form_sections(frame, "Styles")
    style_label.pack(anchor="nw", pady=10)
    style_names = ["Futuristic", "Cartoony", "Simplistic", "Modern", "Ambandoned", "Ragged"]
    generate_radiobuttons(frame, radiobutton_strings=style_names)

    #Doors
    doors_label = define_form_sections(frame, "Doors")
    doors_label.pack(anchor="nw", pady=10)
    door_types = ["Front Door", "Back Door", "Side Door"]
    for i, types in enumerate(door_types): 
        door_type_frame = ctk.CTkFrame(frame, fg_color="#1B2855")
        door_type_frame.pack(fill="both", expand=True)
        
        door_type_label = ctk.CTkLabel(door_type_frame, text=types, font=("Arial", 20), text_color="#ffffff")
        door_type_label.pack(anchor="nw", padx=20, pady=10)
        need_slider = True 
        slider_titles=["Number of Side Doors", "Number of Back Doors"]
        if i == 0: 
            need_slider = False 
        if need_slider: 
            generate_slider(door_type_frame, slider_titles[i-1], 0, 2) #Both sliders will have same maximum and minimum
            
        window_shape_frame = ctk.CTkFrame(door_type_frame, fg_color="#1B2855")
        window_shape_frame.pack(fill="both", expand=True, padx=10)
        window_shape_label = ctk.CTkLabel(window_shape_frame, text="Windows:", font=("Arial", 16), text_color="#ffffff")
        window_shape_label.pack(anchor="nw", padx=20, pady=10)
        generate_radiobuttons(window_shape_frame, ["None", "Circular", "Square"])

        has_steps_frame = ctk.CTkFrame(door_type_frame, fg_color="#1B2855")
        has_steps_frame.pack(fill="both", expand=True, padx=10)
        has_steps = ctk.CTkLabel(has_steps_frame, text="Has Steps:", font=("Arial", 16), text_color="#ffffff")
        has_steps.pack(anchor="nw", padx=20, pady=10)
        generate_radiobuttons(has_steps_frame, ["Yes", "No"], default_value="No")

        doorknob_frame = ctk.CTkFrame(door_type_frame, fg_color="#1B2855")
        doorknob_frame.pack(fill="both", expand=True, padx=10)
        doorknob_label = ctk.CTkLabel(doorknob_frame, text="Doorknob:", font=("Arial", 16), text_color="#ffffff")
        doorknob_label.pack(anchor="nw", padx=20, pady=10)
        generate_radiobuttons(doorknob_frame, ["Spherical", "Handle"], default_value="Spherical")

    #Windows section 
    windows_label = define_form_sections(frame, "Windows")
    windows_label.pack(anchor="nw", pady=10)
    generate_slider(frame, "Number of Square Windows:", 1, 10)
    generate_slider(frame, "Number of Circular Windows:", 0, 10) #Can have 0 circular windows - default is to have at least 1 square window

    #Roof section 
    roof_label = define_form_sections(frame, "Roof")
    roof_label.pack(anchor="nw", pady=10)

    roof_rb_frame = ctk.CTkFrame(frame, fg_color="#1B2855")
    roof_rb_frame.pack(fill="both", expand=True, padx=10)
    roof_rbs_label = ctk.CTkLabel(roof_rb_frame, text="Shape:", font=("Arial", 16), text_color="#ffffff")
    roof_rbs_label.pack(anchor="nw", padx=20, pady=10)
    generate_radiobuttons(roof_rb_frame, ["Flat", "Gables"], default_value="Flat")

    roof_decor_frame = ctk.CTkFrame(frame, fg_color="#1B2855")
    roof_decor_frame.pack(fill="both", expand=True, padx=10)
    roof_decor = ctk.CTkLabel(roof_decor_frame, text="Decorations:", font=("Arial", 16), text_color="#ffffff")
    roof_decor.pack(anchor="nw", padx=20, pady=10)
    generate_checkboxes(roof_decor_frame, ["Eaves & Soffits", "Fascia", "Windows", "Chimney", "Satellite Dish", "Solar panels"])

    #Decoration section 
    decorations_label = define_form_sections(frame, "Decorations")
    decorations_label.pack(anchor="nw", pady=10)
    generate_checkboxes(frame, ["Porch", "Driveway", "Walkway", "Shutters", "Back garden"])

    #Custom Requirements 
    custom_requirements_label = define_form_sections(frame, "Custom Requirements")
    custom_requirements_label.pack(anchor="nw", pady=10)
    generate_textbox(frame, "Type additional requirements here...")
   
    generate_button_frame = ctk.CTkFrame(frame, fg_color="#1B2855")
    generate_button_frame.pack(fill="both", expand=True, padx=20, pady=20, side="bottom")
    generate_button = ctk.CTkButton(generate_button_frame, text="Generate", text_color="#ffffff", corner_radius=4, 
                           hover=True, bg_color="#3D319B", border_width=2, border_color="#ffffff")
    generate_button.pack(side="bottom")

def process_house_form(inputs, error_label_infos):
    print("In Progress...")

def set_import_file_error(error_label, error_message): 
    error_label.configure(text=error_message)

def update_import_file_frame(import_file_frame, error_label, attachment_label):
    #Clear existing widgets 
    for widget in import_file_frame.winfo_children(): 
        widget.destroy()

    for file_path in imported_files: 
        file_frame = ctk.CTkFrame(import_file_frame, fg_color="#491B55")
        file_frame.pack(pady=20, expand=True, side="left") 
        file_label = ctk.CTkLabel(file_frame, text=os.path.basename(file_path), font=("Arial", 18))
        file_label.pack(side="left") 
        remove_button = ctk.CTkButton(file_frame, text="Remove", corner_radius=8, 
                                      fg_color="#640505", text_color="#ffffff", font=("Arial", 16), 
                                      command= lambda: remove_file(file_path, error_label, import_file_frame, attachment_label))
        remove_button.pack(side="left", padx=20)


def remove_file(file, error_label, import_file_frame, attachment_label):
    global imported_files
    if file not in imported_files: 
        set_import_file_error(error_label, f"ERROR: Unable to find {os.path.basename(file)}")
        return 

    try: 
        imported_files.remove(file)
        set_import_file_error(error_label, "") #Clear error message
        attachment_label.configure(text=f"Imported attachments: {len(imported_files)}/{IMPORT_FILE_CAPACITY}")
        update_import_file_frame(import_file_frame, error_label, attachment_label)
    except Exception as e : 
        set_import_file_error(error_label, f"ERROR: Upon removing file {e}")
    

def import_file(imported_file_frame, error_label, attachment_label):
    global imported_files #For modification
    try: 
        filepath = filedialog.askopenfilename(
            title="Select reference OBJ file", 
            initialdir=".", #Start at downloads
            filetypes=[("OBJ files", ".obj")]
        )
        if not filepath: 
            set_import_file_error(error_label, f"ERROR: No file was selected")
            return
        
        filename = os.path.basename(filepath) 

        if filepath in imported_files: 
            set_import_file_error(error_label, f"ERROR: File {filename} was already imported")
            return
        if len(imported_files) > IMPORT_FILE_CAPACITY: 
            set_import_file_error(error_label, f"ERROR: Capacity exceeded for imported files {IMPORT_FILE_CAPACITY}")

        imported_files.append(filepath)
        set_import_file_error(error_label, "") #Clear the error 
        attachment_label.configure(text=f"Imported attachments: {len(imported_files)}/{IMPORT_FILE_CAPACITY}")
        update_import_file_frame(imported_file_frame, error_label, attachment_label)

    except Exception as e: 
        set_import_file_error(error_label, f"Unable to import file: {e}")
            

def tailor_form(asset_type, asset, frame):
    #This is a dictionary showing the relationship of the asset to its generation form
    #Add different generation forms by defining its function and the asset name 
    building_asset_tailoring = {
        "House": house_form #DO NOT INCLUDE PARENTHESIS!!! (it will call function immediately)
    }
    #Tracks asset types with the assets tailoring
    asset_type_tailoring = {
        "Building": building_asset_tailoring
    }

    asset_type_tailoring_dict = asset_type_tailoring[asset_type]
    tailoring_form_function = asset_type_tailoring_dict[asset]
    if callable(tailoring_form_function):
        tailoring_form_function(frame)

def initialise_generation_form(root, asset, asset_type): 
    initialse_window_root(root=root, geometry="800x1000", title="Asset Generation of " + asset)
    scrollable_frame = ctk.CTkScrollableFrame(root, corner_radius=2, fg_color="#1B2855")
    scrollable_frame.pack(fill="both", expand=True, padx=0, pady=0)

    back_button = ctk.CTkButton(scrollable_frame, text="← Back", font=("Arial", 24), corner_radius=20, hover=True, 
                                        text_color="#ffffff", bg_color="#1B2855", command=lambda: back(root=root, asset_type=asset_type))
    back_button.pack(anchor="nw")
    asset_label = ctk.CTkLabel(scrollable_frame, text="Asset: " + asset, font=("Arial", 24), 
                                text_color="#ffffff", bg_color="#1B2855", border_width=2, border_color="#ffffff")
    asset_label.pack(anchor="nw", pady=10)

    #Start with initialising the common form fiels for all asset eg import 
    import_title = ctk.CTkLabel(scrollable_frame, text="Import File", font=("Arial", 18), 
                                text_color="#ffffff", fg_color="#491B55", border_color="#ffffff", border_width=2)
    import_title.pack(anchor="nw", pady=10)

    overall_import_frame = ctk.CTkFrame(scrollable_frame, fg_color="#491B55")
    overall_import_frame.pack(fill="both", expand=True)
    import_file_frame = ctk.CTkFrame(overall_import_frame, bg_color="#ffffff", fg_color="#491B55", border_color="#ffffff", border_width=5)
    import_file_frame.pack(fill="both", expand=True)

    import_file_button = ctk.CTkButton(overall_import_frame, text="Import", text_color="#ffffff", font=("Arial", 18), 
                                           corner_radius=8, bg_color="#1B2855")
    import_file_button.pack(side="left")
    file_capacity_label = ctk.CTkLabel(overall_import_frame, text=f"Imported attachments: {len(imported_files)}/{IMPORT_FILE_CAPACITY}", 
                                           text_color="#ffffff", font=("Arial", 16))
    file_capacity_label.pack(side="right")
    error_label = ctk.CTkLabel(overall_import_frame, text="", font=("Arial", 16), 
                                           text_color="#E51717", justify="center")
    error_label.pack()
    import_file_button.configure(command= lambda: import_file(import_file_frame, error_label, file_capacity_label)) #Configure comman dlater so that error label is properly defined

    tailor_form(asset_type=asset_type, asset=asset, frame=scrollable_frame) #Generate relevant form
