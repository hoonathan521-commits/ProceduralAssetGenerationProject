from .RootController import initialse_window_root, clear_root
from . import UIGradient as uig 
from .AssetSelection import generate_asset_selection
from System.PromptFormulation import process_form

import customtkinter as ctk 
from customtkinter import filedialog 
from PIL import Image
from pathlib import Path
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

def define_error_label(master):
    return ctk.CTkLabel(master, text="", font=("Arial", 16), text_color="#E51717", justify="center")

def set_error(error_label, error_message): 
    error_label.configure(text=error_message)

def generate_checkboxes(master, checkbox_strings): 
    checkbox_frame = ctk.CTkFrame(master, fg_color="#1B2855")
    checkbox_frame.pack(fill="both", expand=True, padx=20)
    checkboxes_var = []
    for checkbox_name in checkbox_strings: 
        check_var = ctk.StringVar(value="off")
        checkbox = ctk.CTkCheckBox(checkbox_frame, text=checkbox_name, variable=check_var, 
                                   onvalue="on", offvalue="off")
        checkbox.pack(side="left", padx=5)
        checkboxes_var.append((check_var, checkbox_name)) #Only consider the variables and checkbox names

    error_checkbox_label = define_error_label(master)
    error_checkbox_label.pack(pady=10)
    return checkboxes_var, error_checkbox_label
        
def generate_radiobuttons(master, radiobutton_strings, default_value="None"):
    radio_var = ctk.StringVar(value=default_value) #Set default value
    radiobutton_frame = ctk.CTkFrame(master, fg_color="#1B2855")
    radiobutton_frame.pack(fill="both", expand=True, padx=20)
    radio_buttons = []
    for radio_name in radiobutton_strings: 
        radiobutton = ctk.CTkRadioButton(radiobutton_frame, text=radio_name, variable=radio_var, value=radio_name) 
        #Leave the value of the radio button the same for consistency
        radiobutton.pack(side="left", padx=5)
        radio_buttons.append(radiobutton)

    error_checkbox_label = define_error_label(master)
    error_checkbox_label.pack(pady=10)
    return radio_var, radiobutton #Only collect selected option 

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
    min_label.grid(row=1, column=1, sticky="w") #Place minlabel at the one end of the slider
    max_label = ctk.CTkLabel(slider_frame, text=str(max_val), font=("Arial", 15), text_color="#ffffff", bg_color="#1B2855")
    max_label.grid(row=1, column=2, sticky="e") #Place the maxlabel at the other end of the slider

    error_checkbox_label = define_error_label(master)
    error_checkbox_label.pack(pady=10)

    return slider, (min_val, max_val), error_checkbox_label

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
    textbox_frame.pack(fill="x") #Make the frame expand horizontally 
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

    error_textbox_label = define_error_label(frame)
    error_textbox_label.pack(pady=10)
    return textbox, error_textbox_label, initial_text #Returning placeholder text used for checking textbox

#Typically, forms should only take in frame as a single parameter and no extra parameter
def house_form(frame):
    #Floor Slider
    floors_label = define_form_sections(frame, "Floors*")
    floors_label.pack(anchor="nw", pady=10)
    (floor_slider, (min_floor, max_floor), floor_slider_err) = generate_slider(frame, "Number of floors:", 1, 3)

    #Style of House 
    style_label = define_form_sections(frame, "Styles*")
    style_label.pack(anchor="nw", pady=10)
    style_names = ["Futuristic", "Cartoony", "Simplistic", "Modern", "Ambandoned", "Ragged"]
    (style_name_rb, style_name_err) = generate_radiobuttons(frame, radiobutton_strings=style_names, default_value="Simplistic")

    #Doors
    doors_label = define_form_sections(frame, "Doors*")
    doors_label.pack(anchor="nw", pady=10)
    door_types = ["Front Door", "Back Door", "Side Door"]
    slider_titles=["Number of Back Doors", "Number of Side Doors"]
    slider_dict_doors = {} #These dictionaries will have door type as key and the relevant tuple as values
    radio_buttons_dict_doors = {"Window": {}, "Has Steps": {}, "Doorknob": {}}
    for i, types in enumerate(door_types): 
        door_type_frame = ctk.CTkFrame(frame, fg_color="#1B2855")
        door_type_frame.pack(fill="both", expand=True)
        
        door_type_label = ctk.CTkLabel(door_type_frame, text=types, font=("Arial", 20), text_color="#ffffff")
        door_type_label.pack(anchor="nw", padx=20, pady=10)
        need_slider = True 
        if i == 0: 
            need_slider = False 
        if need_slider: 
            (slider, (min_val, max_val), slider_err) = generate_slider(door_type_frame, slider_titles[i-1], 0, 2) #Both sliders will have same maximum and minimum
            slider_dict_doors[types] = (slider, (min_val, max_val), slider_err) #Put tuples in dictionary with their respective door types
            
        window_shape_frame = ctk.CTkFrame(door_type_frame, fg_color="#1B2855")
        window_shape_frame.pack(fill="both", expand=True, padx=10)
        window_shape_label = ctk.CTkLabel(window_shape_frame, text="Windows:", font=("Arial", 16), text_color="#ffffff")
        window_shape_label.pack(anchor="nw", padx=20, pady=10)
        (window_rb, window_rb_err) = generate_radiobuttons(window_shape_frame, ["None", "Circular", "Square"])
        window_rb_dict = radio_buttons_dict_doors["Window"]
        window_rb_dict[types] = (window_rb, window_rb_err)

        has_steps_frame = ctk.CTkFrame(door_type_frame, fg_color="#1B2855")
        has_steps_frame.pack(fill="both", expand=True, padx=10)
        has_steps = ctk.CTkLabel(has_steps_frame, text="Has Steps:", font=("Arial", 16), text_color="#ffffff")
        has_steps.pack(anchor="nw", padx=20, pady=10)
        (has_steps_rb, has_steps_err) = generate_radiobuttons(has_steps_frame, ["Yes", "No"], default_value="No")
        has_steps_rb_dict = radio_buttons_dict_doors["Has Steps"]
        has_steps_rb_dict[types] = (has_steps_rb, has_steps_err)

        doorknob_frame = ctk.CTkFrame(door_type_frame, fg_color="#1B2855")
        doorknob_frame.pack(fill="both", expand=True, padx=10)
        doorknob_label = ctk.CTkLabel(doorknob_frame, text="Doorknob:", font=("Arial", 16), text_color="#ffffff")
        doorknob_label.pack(anchor="nw", padx=20, pady=10)
        (doorknob_rb, door_knob_err) = generate_radiobuttons(doorknob_frame, ["Spherical", "Handle"], default_value="Spherical")
        doorknob_rb_dict = radio_buttons_dict_doors["Doorknob"]
        doorknob_rb_dict[types] = (doorknob_rb, door_knob_err)

    #Windows section 
    windows_label = define_form_sections(frame, "Windows*")
    windows_label.pack(anchor="nw", pady=10)
    (square_window_slider, (min_square_window, max_square_window), square_window_err) = generate_slider(frame, "Number of Square Windows:", 1, 10)
    (circular_window_slider, (min_circular_window, max_circular_window), circular_window_err) = generate_slider(frame, "Number of Circular Windows:", 0, 10) #Can have 0 circular windows - default is to have at least 1 square window

    #Roof section 
    roof_label = define_form_sections(frame, "Roof*")
    roof_label.pack(anchor="nw", pady=10)

    roof_rb_frame = ctk.CTkFrame(frame, fg_color="#1B2855")
    roof_rb_frame.pack(fill="both", expand=True, padx=10)
    roof_rbs_label = ctk.CTkLabel(roof_rb_frame, text="Shape:", font=("Arial", 16), text_color="#ffffff")
    roof_rbs_label.pack(anchor="nw", padx=20, pady=10)
    (roof_label_rb, roof_label_err) = generate_radiobuttons(roof_rb_frame, ["Flat", "Gables"], default_value="Flat")

    roof_decor_frame = ctk.CTkFrame(frame, fg_color="#1B2855")
    roof_decor_frame.pack(fill="both", expand=True, padx=10)
    roof_decor = ctk.CTkLabel(roof_decor_frame, text="Decorations (not required):", font=("Arial", 16), text_color="#ffffff")
    roof_decor.pack(anchor="nw", padx=20, pady=10)
    (roof_decor_check, _) = generate_checkboxes(roof_decor_frame, ["Eaves & Soffits", "Fascia", "Windows", "Chimney", "Satellite Dish", "Solar panels"])
    #Error label is omitted as no error will be thrown for these checkboxes 

    #Decoration section 
    decorations_label = define_form_sections(frame, "Decorations")
    decorations_label.pack(anchor="nw", pady=10)
    (decor_check, _) = generate_checkboxes(frame, ["Porch", "Driveway", "Walkway", "Shutters", "Back garden"])

    #Custom Requirements 
    custom_requirements_label = define_form_sections(frame, "Custom Requirements")
    custom_requirements_label.pack(anchor="nw", pady=10)
    (textbox, _, placeholder_text) = generate_textbox(frame, "Type additional requirements here...")
   
    generate_button_frame = ctk.CTkFrame(frame, fg_color="#1B2855")
    generate_button_frame.pack(fill="x", padx=20, pady=20)
    generate_button = ctk.CTkButton(generate_button_frame, text="Generate", text_color="#ffffff", corner_radius=4, 
                           hover=True, bg_color="#3D319B", border_width=2, border_color="#ffffff")
    generate_button.pack(anchor="center", padx=10, pady=10)
    generate_error_label = define_error_label(generate_button_frame)
    generate_error_label.pack(pady=10)

    radio_button_tuples = [(style_name_rb, style_name_err, "Style"), (roof_label_rb, roof_label_err, "Roof Shape")]
    checkbox_tuples = [(roof_decor_check, _, "Roof Decoration"), (decor_check, _, "House Decorations")]
    sliders = [(square_window_slider, (min_square_window, max_square_window), square_window_err, "Number Of Square Windows"), 
               (circular_window_slider, (min_circular_window, max_circular_window), circular_window_err, "Number of Circular Windows"), 
               (floor_slider, (min_floor, max_floor), floor_slider_err, "Number of Floors")]
    
    
    for i, slider_tuple in enumerate(slider_dict_doors.values()): 
        slider_tup = (slider_tuple[0], (slider_tuple[1][0], slider_tuple[1][1]), slider_titles[i])
        sliders.append(slider_tup)
    for door_feature, rb_dict in radio_buttons_dict_doors.items(): 
        for door_type, rb_tup in rb_dict.items(): 
            relationship_string = door_type + " " + door_feature
            radio_button_tuples.append((rb_tup[0], rb_tup[1], relationship_string))

    form_inputs = {
        "Radiobuttons": radio_button_tuples, #Check whether 1 option was actually selected
        "Sliders": sliders, #Requires Validating 
        "Checkboxes": checkbox_tuples, 
        "Textboxes": (textbox, _, placeholder_text, "Custom Requirements")
    }
    generate_button.configure(command = lambda: process_house_form(form_inputs, "House", "Building", generate_error_label))
        

def process_house_form(inputs, asset, asset_type, error_label):
    #Usually can_submit will always be true as these validations are already enforced
    #This is just a secondary-validation check and None input filtering 
    global imported_files
    can_submit = True 
    rbs_tup = inputs["Radiobuttons"]
    slider_tup = inputs["Sliders"]
    checkboxes = inputs["Checkboxes"]
    textboxes = inputs["Textboxes"]

    #Validate radio buttons 
    for rbs in rbs_tup: 
        if rbs[0] is None: 
            err = rbs[1]
            set_error(err, "ERROR: 1 Option MUST BE SELECTED")
            can_submit = False 

    #Validate Sliders
    new_slider_tup_list = []
    for sliders in slider_tup: 
        slider_val = sliders[0].get()
        boundary_tup = sliders[1]
        minimum_val = boundary_tup[0]
        maximum_val = boundary_tup[1]
        err_message = None 
        if slider_val is None: 
            err_message = "ERROR: Slider value doesn't exist!"
        if slider_val < minimum_val or slider_val > maximum_val: 
            err_message = "ERROR: Slider value out of bounds!"
        if err_message is not None: 
            can_submit = False 
            err = sliders[2]
            set_error(err, err_message)

        processed_slider_tup = (str(round(slider_val)), sliders[len(sliders) -1])
        new_slider_tup_list.append(processed_slider_tup)
    print("Processed sliders:", new_slider_tup_list)

    #Filter non-required None values
    input_checkboxes = []
    for checkbox in checkboxes:
        checkbox_tup_list = checkbox[0]
        category = checkbox[2]
        checkbox_input_fields = [label for var, label in checkbox_tup_list if var.get() == "on"]
        input_checkboxes.append((checkbox_input_fields, category))
            
    
    textbox_text = textboxes[0].get("0.0", "end-1c")
    #Determine whether there was user input 
    if textbox_text == "" or textbox_text is None or textbox_text == textboxes[2]: 
        validated_inputs = {
            "Radiobuttons": rbs_tup, 
            "Sliders": new_slider_tup_list, 
            "Checkboxes": input_checkboxes
        }
    else:
        validated_inputs = {
            "Radiobuttons": rbs_tup, 
            "Sliders": new_slider_tup_list, 
            "Checkboxes": input_checkboxes, 
            "Textboxes": [textboxes]
        }
    if len(imported_files) > 0: 
        validated_inputs["Imported Files"] = imported_files

    if can_submit: 
        process_form(validated_inputs, asset, asset_type)
    else: 
        set_error(error_label, "ERROR: Unable to submit form. Please check the form and retry again.")


def update_import_file_frame(import_file_frame, error_label, attachment_label):
    #Clear existing widgets 
    for widget in import_file_frame.winfo_children(): 
        widget.destroy()

    for file_path in imported_files: 
        file_frame = ctk.CTkFrame(import_file_frame, fg_color="#491B55")
        file_frame.pack(pady=20, expand=True) 

        #Create file icon label
        file_icon_path = Path("data") / "icons" / "file_icon.png"
        img = Image.open(file_icon_path)
        file_icon = ctk.CTkImage(light_image=img, dark_image=img, size=(30, 30))
        file_icon_label = ctk.CTkLabel(file_frame, image=file_icon, text="")#text="" ensures no text overlapping
        file_icon_label.pack()

        file_label = ctk.CTkLabel(file_frame, text=os.path.basename(file_path), font=("Arial", 18))
        file_label.pack(padx=20)
        remove_button = ctk.CTkButton(file_frame, text="Remove", corner_radius=8, 
                                      fg_color="#640505", text_color="#ffffff", font=("Arial", 16), 
                                      command= lambda: remove_file(file_path, error_label, import_file_frame, attachment_label))
        remove_button.pack(padx=20)


def remove_file(file, error_label, import_file_frame, attachment_label):
    global imported_files
    if file not in imported_files: 
        set_error(error_label, f"ERROR: Unable to find {os.path.basename(file)}")
        return 

    try: 
        imported_files.remove(file)
        set_error(error_label, "") #Clear error message
        attachment_label.configure(text=f"Imported attachments: {len(imported_files)}/{IMPORT_FILE_CAPACITY}")
        update_import_file_frame(import_file_frame, error_label, attachment_label)
    except Exception as e : 
        set_error(error_label, f"ERROR: Upon removing file {e}")
    

def import_file(imported_file_frame, error_label, attachment_label):
    global imported_files #For modification
    try: 
        filepath = filedialog.askopenfilename(
            title="Select reference OBJ file", 
            initialdir=".", #Start at downloads
            filetypes=[("OBJ files", ".obj")]
        )
        if not filepath: 
            set_error(error_label, f"ERROR: No file was selected")
            return
        
        filename = os.path.basename(filepath) 

        if filepath in imported_files: 
            set_error(error_label, f"ERROR: File {filename} was already imported")
            return
        if len(imported_files) > IMPORT_FILE_CAPACITY: 
            set_error(error_label, f"ERROR: Capacity exceeded for imported files {IMPORT_FILE_CAPACITY}")

        imported_files.append(filepath)
        set_error(error_label, "") #Clear the error 
        attachment_label.configure(text=f"Imported attachments: {len(imported_files)}/{IMPORT_FILE_CAPACITY}")
        update_import_file_frame(imported_file_frame, error_label, attachment_label)

    except Exception as e: 
        set_error(error_label, f"Unable to import file: {e}")
            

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

    require_info_label = ctk.CTkLabel(scrollable_frame, text="* = REQUIRED \n Sections without (*) do not require input for generation \n Some sections have partial required fields, in which not required files will be outlined with (not required)", 
                                          font=("Arial", 18), text_color="#ffffff")
    require_info_label.pack()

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
