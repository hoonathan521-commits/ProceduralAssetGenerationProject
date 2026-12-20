from .RootController import initialse_window_root, clear_root
from . import UIGradient as uig 
from .AssetSelection import generate_asset_selection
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

def update_slider_label(label, slider): 
    value = round(slider.get())
    label.configure(text=str(value))

def generate_slider(master, title_text, min_relx, min_rely, min_val, max_val): 
    slider_title_label = ctk.CTkLabel(master, text=title_text, font=("Arial", 15), 
                                      text_color="#ffffff")
    slider_title_label.place(relx=min_relx, rely=min_rely)

    #Result label is defined first, then slider and position is defined and then result label position is defined
    #This is so that result label and slider can be passed into the slider command callback
    result_label = ctk.CTkSlider(master, text="Initial text", font=("Arial", 15), text_color="#ffffff") #Will be adjustable by the slider
    slider = ctk.CTkSlider(master, from_=min_val, to=max_val, command=lambda: update_slider_label(result_label, slider))
    slider.place(relx=min_relx+0.4, rely=min_rely)
    result_label.place(relx=min_relx + (slider.winfo_width()/100) + 0.1, rely=min_rely)

    min_label = ctk.CTkLabel(master, text=str(min_val), font=("Arial", 15), text_color="#ffffff")
    min_label.place(relx=min_relx+0.4, rely=min_rely+0.03) #Hard-coded offset - may need adjustable directly or through parameter
    max_label = ctk.CTkLabel(master, text=str(max_val), font=("Arial", 15), text_color="#ffffff")
    max_label.place(relx=min_relx+0.4 + slider.winfo_width()/100, rely=min_rely+0.03) #Place the maxlabel at eht other end of the slider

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

def generate_textbox(frame, minrelx, minrely, width_rel, height_rel, initial_text): 
    word_count_label = ctk.CTkLabel(frame, text=f"Word Count: 0/{WORD_LIMIT}", font=("Arial", 15), text_color="#ffffff")
    textbox = ctk.CTkTextbox(frame, border_color="#ffffff", border_width=2, text_color="#ffffff", bg_color="#1B2855")
    textbox.place(relx=minrelx, rely=minrely, relwidth=width_rel, relheight=height_rel)
    textbox.insert("0.0", initial_text)
    word_count_label.place(relx=minrelx + 0.01 + textbox.winfo_width()/100, rely=minrely + 0.01 + textbox.winfo_height()/100)
    textbox.bind("<KeyRelease>", command = lambda event: update_word_count(textbox, word_count_label))

def house_form(frame):
    #Floor Slider
    floors_label = define_form_sections(frame, "Floors")
    floors_label.place(relx=0.0, rely=0.55)
    generate_slider(frame, "Number of floors:", 0.1, 0.57, 1, 3)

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

    #current_rely is now ~0.79 so rely would be 0.8 
    #Windows section 
    windows_label = define_form_sections(frame, "Windows")
    windows_label.place(relx=0.0, rely=0.8)
    generate_slider(frame, "Number of Square Windows:", 0.1, 0.81, 1, 10)
    generate_slider(frame, "Number of Circular Windows:", 0.1, 0.85, 0, 10) #Can have 0 circular windows - default is to have at least 1 square window

    #Roof section 
    roof_label = define_form_sections(frame, "Roof")
    roof_label.place(relx=0.0, rely=0.9)
    #One-liners used as some labels we dont need to preserve
    ctk.CTkLabel(frame, text="Shape:", font=("Arial", 16), text_color="#ffffff").place(relx=0.1, rely=0.91)
    generate_radiobuttons(frame, ["Flat", "Gables"], 0.2, 0.91, 2)
    ctk.CTkLabel(frame, text="Decorations:", font=("Arial", 16), text_color="#ffffff").place(relx=0.1, rely=0.92)
    generate_radiobuttons(frame, ["Eaves & Soffits", "Fascia", "Windows", "Chimney", "Satellite Dish", "Solar panels"], 0.2, 0.92, 3)

    #Decoration section 
    decorations_label = define_form_sections(frame, "Decorations")
    decorations_label.place(relx=0.0, rely=0.94)
    generate_radiobuttons(frame, ["Porch", "Driveway", "Walkway", "Shutters", "Back garden"], 0.1, 0.95, 5)

    #Custom Requirements 
    custom_requirements_label = define_form_sections(frame, "Custom Requirements")
    custom_requirements_label.place(relx=0.0, rely=0.96)
    generate_textbox(frame, 0.1, 0.97, 0.8, 0.02)

def remove_file(file, file_labels, buttons, attachment_count_label, error_label_info):
    global imported_files
    index = imported_files.index(file) #Get the index of the file to be removed
    removed_file = imported_files.remove(file)
    if not removed_file: 
        #Get the error information and configure the error 
        error_label = error_label_info[0]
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
                error_message = f"ERROR: {filepath} was already imported"
        else: 
            error_message = f"ERROR: Number of imported files already at capacity {IMPORT_FILE_CAPACITY}"
    else: 
        error_message = f"ERROR: Unable to add the file. Please try again."

    if error_message: 
        error_label = error_label_info[0]
        error_label.configure(text=error_message)
        error_label.place(relx=error_label_info[1][0], rely=error_label_info[1][1])


def initialise_generation_form(root, asset, asset_type, error_message=None): 
    initialse_window_root(root=root, geometry="800x1000", title="Asset Generation of " + asset)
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

    error_label = ctk.CTkLabel(import_file_frame, text="Initial text", font=("Arial", 24), 
                                       text_color="#E51717")
    error_label.place_forget()
    error_label_info = (error_label, (0.02, 0.45))
    file_capacity_label = ctk.CTkLabel(import_file_frame, text=f"Imported attachments: {len(imported_files)}/{IMPORT_FILE_CAPACITY}", 
                                       text_color="#ffffff", font=("Arial", 16))
    file_capacity_label.place(relx=0.75, rely=0.5)
    import_file_button = ctk.CTkButton(import_file_frame, text="Import", text_color="#ffffff", font=("Arial", 18), 
                                           corner_radius=8, bg_color="#1B2855", 
                                           command= lambda: import_file(file_labels=imported_file_labels, buttons=remove_buttons, 
                                                                        attachment_count_label=file_capacity_label, error_label_info=error_label_info))
    import_file_button.place(relx=0.02, rely=0.5)
