from .LLMController import generate

def list_to_string(alist):
    text = ""
    for i, item in enumerate(alist): 
        if i == 0: 
            text += item 
        elif i == len(alist) - 1: 
            text += f" and {item}"
        else: 
            text += f", {item}"
    return text 

def process_form(form_inputs, asset, asset_type, edit=False): 
    prompt_made = tailor_processing(asset, asset_type, edit, form_inputs)

    if "Imported Files" in form_inputs.keys(): 
        generate(prompt=prompt_made, file_imports=form_inputs["Imported Files"])
    else: 
        generate(prompt=prompt_made)


def tailor_processing(asset, asset_type, edit, form_inputs):
    #Similar to tailor_form in UI/AssetGenerationInterface.py but with 2 functions one for edit and generation
    building_asset_prompt_tailoring = {
        "House": (formulate_generation_prompt_house, "In Progress")
    }
    asset_type_tailoring = {
        "Building": building_asset_prompt_tailoring
    }
    asset_type_tailoring_dict = asset_type_tailoring[asset_type]
    prompt_formulation_func_tup = asset_type_tailoring_dict[asset]
    if edit: 
        index = 1
    else: 
        index = 0 
    prompt_formulation_function = prompt_formulation_func_tup[index]
    if callable(prompt_formulation_function):
        prompt = prompt_formulation_function(form_inputs)
        return prompt 

def formulate_generation_prompt_house(form_inputs): 
    task_prompt = "Generate a house with the following features:"
    door_text_dict = {"Window": ("has", "window"), "Has Steps": ("has", "steps"), "Doorknob": ("has a", "doorknob")}
    door_features = ["Window", "Has Steps", "Doorknob"]
    relationships_dict = {"Style": ("has a", "style"), 
                          "Number of Floors": ("has", "floors"), 
                          "Number of Circular Windows": ("has", "circular windows"), 
                          "Number of Square Windows": ("has", "square windows"), 
                          "Number of Side Doors": ("has", "side doors"), 
                          "Number of Back Doors": ("has", "back doors"),
                          "Front Door": door_text_dict,  
                          "Side Door": door_text_dict, 
                          "Back Door": door_text_dict, 
                          "House Decorations": ("with house decorations:",), #Trailing comma in tuple to indicate a 1-element tuple
                          "Roof Shape": ("has a", "roof"), 
                          "Roof Decoration": ("with roof decorations:",),  
                          "Custom Requirements": ("the user requirements are:", "Ignore if requirements are contradictory or not meaningful")}
    information_string_list = []
    input_type_relevant_relationship_keys = {
        "Radiobuttons": ["Style", "Front Door", "Side Door", "Back Door", "Roof Shape"], 
        "Sliders": ["Number of Floors", "Number of Circular Windows", "Number of Square Windows", "Number of Side Doors", "Number of Back Doors"], 
        "Checkboxes": ["Roof Decoration", "House Decorations"], 
        "Textboxes": ["Custom Requirements"], 
    }
    def translate_singular_val_to_text(input_tup, textbox=False, slider=False): #For radiobuttons, sliders, textboxes
        if textbox: 
            value = input_tup[0].get("0.0", "end-1c")
        elif slider: 
            value = input_tup[0]
        else: 
            value = input_tup[0].get()

        relation = input_tup[len(input_tup) - 1]
        sentence_tup = relationships_dict[relation]
        if len(sentence_tup) == 1: 
            sentence = f"{sentence_tup[0]} {str(value)}" #str() used just in case a numerical value from slider is retrieved
        else: 
            sentence = f"{sentence_tup[0]} {value} {sentence_tup[1]}"
        return sentence

    def translate_checkbuttons_to_text(input_tup): 
        values = input_tup[0] #The first value of a checkbox tup is a list of labels and not actual variables 
        if len(values) > 0: 
            value = list_to_string(values)
            relation = input_tup[len(input_tup) - 1]
            sentence_tup = relationships_dict[relation]
            if len(sentence_tup) == 1: 
                sentence = f"{sentence_tup[0]} {value}"
            else: 
                sentence = f"{sentence_tup[0]} {value} {sentence_tup[1]}"
            return sentence

    for input_type, keys_list in input_type_relevant_relationship_keys.items():
        if input_type in form_inputs.keys(): 
            inputs = form_inputs[input_type]
            for key in keys_list: 
                relevant_tups = [tup for tup in inputs if tup[len(tup)-1] == key or tup[len(tup)-1].startswith(key + " ")]
                if not relevant_tups: continue #Skip if its nothing relevant 

                #Handle the doors
                if key in ["Front Door", "Side Door", "Back Door"]:
                    for door_tup in relevant_tups: 
                        for door_feature in door_features: 
                            if door_feature in door_tup[len(relevant_tups) - 1]: 
                                value = door_tup[0].get()
                                if value == "None" or value == "No": continue
                                if value == "Yes": 
                                    sentence = f"{key} has steps" #The Has Steps option is the only yes/no radiobutton
                                else: 
                                    sentence_tup = door_text_dict[door_feature]
                                    sentence = f"{key} {sentence_tup[0]} {value} {sentence_tup[1]}"
                                information_string_list.append(sentence)
                else: 
                    #Handle everything else 
                    input_type_prompt_formulate = {
                        "Radiobuttons": translate_singular_val_to_text, 
                        "Sliders": translate_singular_val_to_text, 
                        "Checkboxes": translate_checkbuttons_to_text,  
                        "Textboxes": translate_singular_val_to_text, 
                    }
                    #Have the function tailored depending on the input type 
                    string_addition_func = input_type_prompt_formulate[input_type]
                    print(input_type)
                    if input_type == "Textboxes": 
                        sentence = string_addition_func(relevant_tups[0], textbox=True)
                    elif input_type == "Sliders":
                        sentence = string_addition_func(relevant_tups[0], slider=True)
                    else: 
                        sentence = string_addition_func(relevant_tups[0])

                    if sentence: 
                        information_string_list.append(sentence) #Do not include None 

    task_sentence = list_to_string(information_string_list)
    prompt = task_prompt + " " + task_sentence
    print(prompt)
            
                    




        

        



        
