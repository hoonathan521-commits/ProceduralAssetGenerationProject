from UI import HomescreenSelection as home
import customtkinter as ctk 

if __name__ == "__main__":
    root = ctk.CTk()
    home.intialise_homescreen(root=root)
    root.mainloop()