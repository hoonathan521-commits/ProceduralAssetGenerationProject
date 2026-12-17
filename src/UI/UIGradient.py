import CTkGradient as ctkg
import customtkinter as ctk

def create_gradient(root, colours, width, height, direction="vertical", corner_radius=10):
    frame = ctkg.GradientFrame(master=root, colors=colours, direction=direction, corner_radius=corner_radius, 
                               width=width, height=height)
    return frame 

def create_main_frame(root): #Creating of frame used for majority of the applications 
    frame = create_gradient(root, ("#1B2855", "#221B55", "#351B55"), width=300, height=200)
    return frame 

#Create a success label 
def create_success_label(root, success_message): 
    success_frame = create_gradient(root, ("#39F24F", "#044A0C"), direction="horizontal", 
                                    corner_radius=20, width=300, height=5)
    return success_frame

#Create an error label
def create_error_frame(root):
    error_frame = create_gradient(root, ("#E51717", "#640505"), direction="horizontal", corner_radius=20,
                                  width=300, height=5)
    return error_frame
