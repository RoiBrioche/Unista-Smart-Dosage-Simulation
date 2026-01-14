import customtkinter as ctk
from model.machine import MachineBackend
from view.main_view import MainView

# Configuration Globale
ctk.set_appearance_mode("Dark")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("dark-blue")  # Themes: "blue" (standard), "green", "dark-blue"

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Unista Supervisor - Dosage Unit 42")
        self.geometry("1100x700")
        
        # Instanciation du Modèle (Backend)
        self.machine_model = MachineBackend()
        
        # Instanciation de la Vue (Frontend)
        # On passe le modèle à la vue pour qu'elle puisse lire les données
        self.view = MainView(self, self.machine_model)

if __name__ == "__main__":
    app = App()
    app.mainloop()