import CTkGradient as ctkg
import customtkinter as ctk

def create_gradient(root, colours, height, width, direction="vertical", corner_radius=10):
    frame = ctkg.GradientFrame(master=root, colors=colours, direction=direction, corner_radius=corner_radius, 
                               height=height, width=width)
    return frame 

def create_main_frame(root): #Creating of frame used for majority of the applications 
    frame = create_gradient(root, ("#1B2855", "#221B55", "#351B55"), height=300, width=200)
    return frame 

#Create a success label 
def create_success_label(root, success_message): 
    success_frame = create_gradient(root, ("#39F24F", "#044A0C"), 50, root.winfo_width(), direction="horizontal", 
                                    corner_radius=20)
    success_frame.pack(pady=40)
    success_label = ctk.CTkLabel(success_frame, text="SUCCESS: " + success_message, text_color="#ffffff", font=("Arial", 20))
    success_label.pack()
    return success_label

#Create an error label
def create_error_label(root, error_message):
    error_frame = create_gradient(root, ("#E51717", "#640505"), 50, root.winfo_width(), direction="horizontal", corner_radius=20)
    error_frame.pack(pady=40)
    error_label = ctk.CTkLabel(error_frame, text="ERROR: " + error_message, text_color="#ffffff", font=("Arial", 20))
    error_label.pack()
    return error_label
