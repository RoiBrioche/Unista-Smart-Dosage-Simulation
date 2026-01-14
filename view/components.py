import customtkinter as ctk

class InfoCard(ctk.CTkFrame):
    """Un petit panneau pour afficher une métrique (ex: Cadence, Rebuts)"""
    def __init__(self, master, title, value_suffix="", **kwargs):
        super().__init__(master, **kwargs)
        self.configure(fg_color=("gray85", "gray20")) # Couleur de fond
        
        self.label_title = ctk.CTkLabel(self, text=title, font=("Arial", 12, "bold"))
        self.label_title.pack(pady=(5, 0))
        
        self.label_value = ctk.CTkLabel(self, text="--", font=("Arial", 24, "bold"), text_color="#3B8ED0")
        self.label_value.pack(pady=(0, 5))
        
        self.suffix = value_suffix

    def update_value(self, value):
        self.label_value.configure(text=f"{value}{self.suffix}")

class StatusBadge(ctk.CTkFrame):
    """Indicateur d'état (Marche/Arrêt/Alarme)"""
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.configure(width=200, height=40)
        self.status_label = ctk.CTkLabel(self, text="INITIALISATION", font=("Arial", 16, "bold"))
        self.status_label.place(relx=0.5, rely=0.5, anchor="center")

    def set_status(self, status, color):
        self.configure(fg_color=color)
        self.status_label.configure(text=status)