def process_form(form_inputs, asset, asset_type, edit=False): 
    tailor_processing(asset, asset_type, edit, form_inputs)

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
        prompt_formulation_function(form_inputs)

def formulate_generation_prompt_house(form_inputs): 
    task_prompt = "Generate a house with the following features: it's"
    relationships_dict = {"Style": ("of style"), 
                          "Number of floors": ("has", "floors"), 
                          "Number of Circular Windows": ("has", "circular windows"), 
                          "Number of Square Windows": ("has", "square windows"), 
                          "Number of Side Doors": ("has", "side doors"), 
                          "Number of Back Doors": ("has", "back doors"), 
                          "House Decorations": ("with house decorations:"), 
                          "Roof Shape": ("roof shape is"), 
                          "Roof Decorations": ("with roof decorations:"), 
                          "Imported Files": ("in similar style to these assets"), 
                          "Custom Requirements": ("with these user requirements:", ". Ignore if requirements are contradictory or not meaningful")}
    input_type_relevant_relationship_keys = {
        "Radiobuttons": ["Style", "Roof Shape"], 
        "Sliders": ["Number of floors", "Number of Circular Windows", "Number of Square Windows", "Number of Side Doors", "Number of Back Doors"], 
        "Checkboxes": ["Roof Decorations", "House Decorations"], 
        "Textboxes": ["Custom Requirements"]
    }
        



        
