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
    check_var = ctk.StringVar(value="off")
    for i, checkbox_name in enumerate(checkbox_strings): 
        checkbox = ctk.CTkCheckBox(master, text=checkbox_name, variable=check_var, 
                                   onvalue="on", offvalue="off")
        checkbox.pack(side="left")
        
def generate_radiobuttons(master, radiobutton_strings):
    radio_var = ctk.StringVar(value="None") #Default value to None
    for i, radio_name in enumerate(radiobutton_strings): 
        radiobutton = ctk.CTkRadioButton(master, text=radio_name, variable=radio_var, value=radio_name) 
        #Leave the value of the radio button the same for consistency
        radiobutton.pack(side="left")

def update_slider_label(label, slider): 
    value = round(slider.get())
    label.configure(text=str(value))

def generate_slider(master, title_text, min_val, max_val): 
    slider_title_label = ctk.CTkLabel(master, text=title_text, font=("Arial", 15), 
                                      text_color="#ffffff", bg_color="#1B2855")
    slider_title_label.pack(side="left")

    #Result label is defined first, then slider and position is defined and then result label position is defined
    #This is so that result label and slider can be passed into the slider command callback
    result_label = ctk.CTkLabel(master, text="0", font=("Arial", 15), text_color="#ffffff", bg_color="#1B2855") #Will be adjustable by the slider
    slider = ctk.CTkSlider(master, from_=min_val, to=max_val, command=lambda: update_slider_label(result_label, slider))
    slider.pack(side="left")
    result_label.pack(side="left")

    min_label = ctk.CTkLabel(master, text=str(min_val), font=("Arial", 15), text_color="#ffffff", bg_color="#1B2855")
    min_label.pack(side="left", padx=(10, 5))
    max_label = ctk.CTkLabel(master, text=str(max_val), font=("Arial", 15), text_color="#ffffff", bg_color="#1B2855")
    max_label.pack(side="left", padx=(5, 10)) #Place the maxlabel at the other end of the slider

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

def generate_textbox(frame, initial_text): 
    word_count_label = ctk.CTkLabel(frame, text=f"Word Count: 0/{WORD_LIMIT}", font=("Arial", 15), text_color="#ffffff")
    textbox = ctk.CTkTextbox(frame, border_color="#ffffff", border_width=2, text_color="#ffffff", bg_color="#1B2855", width=300, height=200)
    textbox.pack()
    textbox.insert("0.0", initial_text)
    word_count_label.pack(anchor="se", padx=20)
    textbox.bind("<KeyRelease>", command = lambda event: update_word_count(textbox, word_count_label))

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
    doors_label.pack(anchor="nw")
    door_types = ["Front Door", "Back Door", "Side Door"]
    for i, types in enumerate(door_types): 
        #The following labels will have no variable assigned to them as we dont need to change them
        ctk.CTkLabel(frame, text=types, font=("Arial", 20), text_color="#ffffff").pack(anchor="nw", padx=20)
        need_slider = True 
        slider_titles=["Number of Side Doors", "Number of Back Doors"]
        if i == 0: 
            need_slider = False 
        if need_slider: 
            generate_slider(frame, slider_titles[i-1], 0, 2) #Both sliders will have same maximum and minimum
            

        ctk.CTkLabel(frame, text="Windows:", font=("Arial", 16), text_color="#ffffff").pack(anchor="nw", padx=20)
        generate_radiobuttons(frame, ["None", "Circular", "Square"])

        ctk.CTkLabel(frame, text="Has Steps:", font=("Arial", 16), text_color="#ffffff").pack(anchor="nw", padx=20)
        generate_radiobuttons(frame, ["Yes", "No"])
        
        ctk.CTkLabel(frame, text="Doorknob:", font=("Arial", 16), text_color="#ffffff").pack(anchor="nw", padx=20)
        generate_radiobuttons(frame, ["Spherical", "Handle"])

    #Windows section 
    windows_label = define_form_sections(frame, "Windows")
    windows_label.pack(anchor="nw")
    generate_slider(frame, "Number of Square Windows:", 1, 10)
    generate_slider(frame, "Number of Circular Windows:", 0, 10) #Can have 0 circular windows - default is to have at least 1 square window

    #Roof section 
    roof_label = define_form_sections(frame, "Roof")
    roof_label.pack(anchor="nw")
    #One-liners used as some labels we dont need to preserve
    ctk.CTkLabel(frame, text="Shape:", font=("Arial", 16), text_color="#ffffff").pack(anchor="nw", padx=20)
    generate_radiobuttons(frame, ["Flat", "Gables"], 8)
    ctk.CTkLabel(frame, text="Decorations:", font=("Arial", 16), text_color="#ffffff").pack(anchor="nw", padx=20)
    generate_checkboxes(frame, ["Eaves & Soffits", "Fascia", "Windows", "Chimney", "Satellite Dish", "Solar panels"], 8)

    #Decoration section 
    decorations_label = define_form_sections(frame, "Decorations")
    decorations_label.pack(anchor="nw")
    generate_checkboxes(frame, ["Porch", "Driveway", "Walkway", "Shutters", "Back garden"], 8)

    #Custom Requirements 
    custom_requirements_label = define_form_sections(frame, "Custom Requirements")
    custom_requirements_label.pack(anchor="nw")
    generate_textbox(frame, "Type additional requirements here...")

    generate_button = ctk.CTkButton(frame, text="Generate", text_color="#ffffff", corner_radius=4, 
                           hover=True, bg_color="#3D319B", border_width=2, border_color="#ffffff")
    generate_button.pack(anchor="center", padx=20, pady=20)

def process_house_form(inputs, error_label_infos):
    print("In Progress...")


def remove_file(file, file_labels, buttons, attachment_count_label, error_label_info):
    global imported_files
    index = imported_files.index(file) #Get the index of the file to be removed
    removed_file = imported_files.remove(file)
    error_label = error_label_info[0]

    if removed_file is not None: 
        #Get the error information and configure the error 
        error_label.configure(text="ERROR: Unable to remove file. Please try again.")
        error_label.place(relx=error_label_info[1][0], rely=error_label_info[1][1])
    else: 
        #Get its corresponding label and button information
        label_info = file_labels[index] 
        button_info = buttons[index]
        label = label_info[0]
        button = button_info[0]
        label.place_forget() #Hide the label 
        button.configure(command=None) #Reset the buttons command 
        button.place_forget() #Hide the label
        #Update attachment count label 
        attachment_count_label.configure(text=f"Imported attachments: {len(imported_files)}/{IMPORT_FILE_CAPACITY}")
        error_label.place_forget() #Hide the error label regardless

def import_file(file_labels, buttons, attachment_count_label, error_label_info):
    filepath = filedialog.askopenfilename(
        title="Select reference OBJ file", 
        initialdir=".", #Start at downloads
        filetypes=[("OBJ files", ".obj")]
    )
    global imported_files #For modification
    global error_message
    error_message = None
    if filepath: 
        if len(imported_files) < IMPORT_FILE_CAPACITY:
            if filepath not in imported_files: 
                filename = os.path.basename(filepath)
                imported_files.append(filepath) 
                label_info = file_labels[len(imported_files) - 1] #Get coresspoding label information
                remove_info = buttons[len(imported_files) - 1]
                label = label_info[0]
                button = remove_info[0]
                label.configure(text=filename)
                label.place(relx=label_info[1][0], rely=label_info[1][1]) #Place the label in its relative position
                button.configure(command= lambda: remove_file(filepath, file_labels, buttons, attachment_count_label, error_label_info))
                button.place(relx=remove_info[1][0], rely=remove_info[1][1])
                #Update attachment count label 
                attachment_count_label.configure(text=f"Imported attachments: {len(imported_files)}/{IMPORT_FILE_CAPACITY}")
                error_message = None 
            else: 
                error_message = f"ERROR: {os.path.basename(filepath)} was already imported"
        else: 
            error_message = f"ERROR: Number of imported files already at capacity {IMPORT_FILE_CAPACITY}"
    else: 
        error_message = f"ERROR: Unable to add the file. Please try again."

    error_label = error_label_info[0]
    if error_message: 
        error_label.configure(text=error_message)
        error_label.place(relx=error_label_info[1][0], rely=error_label_info[1][1])
    else: 
        error_label.place_forget() 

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

    import_file_frame = ctk.CTkFrame(scrollable_frame, bg_color="#ffffff", fg_color="#491B55", border_color="#ffffff", border_width=5)
    import_file_frame.place(relx=0.0, rely=0.4, relwidth=1, relheight=0.25)
    imported_file_labels = []
    remove_buttons = []

    #Initially generate the labels and buttons but hide them 
    for i in range(4): 
        name_label = ctk.CTkLabel(import_file_frame, text="Initial text", font=("Arial", 18))
        name_label.place_forget() #Hide the label
        #The button has no command yet but will do as soon as file is imported
        remove_button = ctk.CTkButton(import_file_frame, text="Remove", corner_radius=8, 
                                      fg_color="#640505", text_color="#ffffff", font=("Arial", 16))
        remove_button.place_forget() #Hide the button 

        imported_file_labels.append((name_label, (0.02+(i*0.2), 0.25))) #Keep track of the individual label and its placement
        remove_buttons.append((remove_button, (0.02 + (i*0.2), 0.37))) #Same logic for the labels 

    error_label = ctk.CTkLabel(import_file_frame, text="Initial text", font=("Arial", 16), 
                                       text_color="#E51717", justify="center")
    error_label.place_forget()
    error_label_info = (error_label, (0.02, 0.75))
    file_capacity_label = ctk.CTkLabel(import_file_frame, text=f"Imported attachments: {len(imported_files)}/{IMPORT_FILE_CAPACITY}", 
                                       text_color="#ffffff", font=("Arial", 16))
    file_capacity_label.place(relx=0.75, rely=0.5)
    import_file_button = ctk.CTkButton(import_file_frame, text="Import", text_color="#ffffff", font=("Arial", 18), 
                                           corner_radius=8, bg_color="#1B2855", 
                                           command= lambda: import_file(file_labels=imported_file_labels, buttons=remove_buttons, 
                                                                        attachment_count_label=file_capacity_label, error_label_info=error_label_info))
    import_file_button.place(relx=0.02, rely=0.5)

    tailor_form(asset_type=asset_type, asset=asset, frame=scrollable_frame) #Generate relevant form
