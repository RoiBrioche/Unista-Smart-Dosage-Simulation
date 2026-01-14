import customtkinter as ctk
from view.components import InfoCard, StatusBadge

class MainView(ctk.CTkFrame):
    def __init__(self, master, model):
        super().__init__(master)
        self.model = model
        self.pack(fill="both", expand=True)
        
        # Configuration de la grille principale
        # Row 0: Header, Row 1: Content, Row 2: Logs
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self._create_header()
        self._create_content()
        self._create_footer()
        
        # Lancer la boucle de mise à jour de l'interface
        self.update_ui_loop()

    def _create_header(self):
        # === BANDEAU SUPÉRIEUR ===
        header = ctk.CTkFrame(self, height=60, corner_radius=0)
        header.grid(row=0, column=0, sticky="ew", padx=0, pady=0)
        
        # Logo / Titre
        title = ctk.CTkLabel(header, text="UNISTA SMART-DOSAGE UNIT v1.0", font=("Roboto", 20, "bold"))
        title.pack(side="left", padx=20)
        
        # Indicateur État
        self.status_badge = StatusBadge(header)
        self.status_badge.pack(side="right", padx=20, pady=10)

    def _create_content(self):
        content = ctk.CTkFrame(self, fg_color="transparent")
        content.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        content.grid_columnconfigure(1, weight=1) # La zone centrale prend la place
        content.grid_rowconfigure(0, weight=1)

        # === ZONE GAUCHE : COMMANDES ===
        left_panel = ctk.CTkFrame(content, width=200)
        left_panel.grid(row=0, column=0, sticky="ns", padx=(0, 5))
        
        ctk.CTkLabel(left_panel, text="COMMANDES", font=("Arial", 14, "bold")).pack(pady=10)
        
        self.btn_start = ctk.CTkButton(left_panel, text="DÉMARRER CYCLE", command=self.model.toggle_start, fg_color="green")
        self.btn_start.pack(pady=10, padx=10, fill="x")
        
        self.btn_refill = ctk.CTkButton(left_panel, text="REMPLIR CUVE", command=self.model.refill_tank)
        self.btn_refill.pack(pady=10, padx=10, fill="x")

        ctk.CTkLabel(left_panel, text="Vitesse Convoyeur").pack(pady=(20, 0))
        self.slider_speed = ctk.CTkSlider(left_panel, from_=0, to=100, command=self._on_speed_change)
        self.slider_speed.set(50)
        self.slider_speed.pack(pady=5, padx=10, fill="x")
        
        self.mode_switch = ctk.CTkSegmentedButton(left_panel, values=["MANUEL", "AUTO", "CLEAN"])
        self.mode_switch.set("MANUEL")
        self.mode_switch.pack(pady=20, padx=10)

        # Bouton d'Urgence (En bas du panneau gauche)
        self.btn_emergency = ctk.CTkButton(left_panel, text="ARRÊT D'URGENCE", 
                                           fg_color="red", hover_color="darkred", height=50,
                                           command=self._handle_emergency)
        self.btn_emergency.pack(side="bottom", pady=20, padx=10, fill="x")

    
        # === ZONE CENTRALE : SYNOPTIQUE ===
        center_panel = ctk.CTkFrame(content)
        center_panel.grid(row=0, column=1, sticky="nsew", padx=5)
        
        ctk.CTkLabel(center_panel, text="SYNOPTIQUE MACHINE", font=("Arial", 14)).pack(pady=10)
        
        # Représentation Cuve (Progress Bar Verticale)
        self.tank_frame = ctk.CTkFrame(center_panel, fg_color="transparent")
        self.tank_frame.pack(expand=True)
        
        ctk.CTkLabel(self.tank_frame, text="Niveau Cuve Produit").pack()
        self.tank_bar = ctk.CTkProgressBar(self.tank_frame, orientation="vertical", width=40, height=200)
        self.tank_bar.pack(pady=10)
        self.lbl_tank_val = ctk.CTkLabel(self.tank_frame, text="100%")
        self.lbl_tank_val.pack()


        # === ZONE DROITE : DONNÉES TEMPS RÉEL ===
        right_panel = ctk.CTkFrame(content, width=250)
        right_panel.grid(row=0, column=2, sticky="ns", padx=(5, 0))
        
        ctk.CTkLabel(right_panel, text="MÉTRIQUES", font=("Arial", 14, "bold")).pack(pady=10)
        
        # Jauges Analogiques simulées
        self.card_temp = InfoCard(right_panel, title="Température Cuve", value_suffix=" °C")
        self.card_temp.pack(pady=5, padx=10, fill="x")
        
        self.card_pressure = InfoCard(right_panel, title="Pression Pompe", value_suffix=" Bar")
        self.card_pressure.pack(pady=5, padx=10, fill="x")

        ctk.CTkLabel(right_panel, text="KPIs PRODUCTION", font=("Arial", 14, "bold")).pack(pady=(20, 10))
        
        self.card_ok = InfoCard(right_panel, title="Pièces OK")
        self.card_ok.pack(pady=5, padx=10, fill="x")
        
        self.card_nok = InfoCard(right_panel, title="Rebuts (NOK)")
        self.card_nok.pack(pady=5, padx=10, fill="x")
        
        self.card_trs = InfoCard(right_panel, title="TRS / Qualité", value_suffix=" %")
        self.card_trs.pack(pady=5, padx=10, fill="x")


    def _create_footer(self):
        # === BANDEAU INFÉRIEUR : LOGS ===
        log_frame = ctk.CTkFrame(self, height=150)
        log_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=(0, 10))
        
        ctk.CTkLabel(log_frame, text="JOURNAL DES ÉVÉNEMENTS (LOGS)", anchor="w").pack(side="top", fill="x", padx=10, pady=5)
        
        self.log_box = ctk.CTkTextbox(log_frame, height=100)
        self.log_box.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.log_box.configure(state="disabled") # Lecture seule

    # === LOGIQUE D'INTERFACE ===

    def _on_speed_change(self, value):
        self.model.conveyor_speed = int(value)

    def _handle_emergency(self):
        if self.model.emergency_stop:
            self.model.reset_emergency()
            self.btn_emergency.configure(text="ARRÊT D'URGENCE", fg_color="red")
        else:
            self.model.trigger_emergency()
            self.btn_emergency.configure(text="RÉARMER URGENCE", fg_color="orange")

    def update_ui_loop(self):
        """Cette fonction synchronise l'affichage avec le Modèle"""
        
        # 1. Mettre à jour la physique (On le fait ici pour simplifier les threads)
        self.model.update_physics()
        
        # 2. Mise à jour Header
        if self.model.emergency_stop:
            self.status_badge.set_status("DÉFAUT / AU", "red")
        elif self.model.running:
            self.status_badge.set_status("EN PRODUCTION", "green")
            self.btn_start.configure(text="STOP CYCLE", fg_color="orange")
        else:
            self.status_badge.set_status("PRÊT / ATTENTE", "gray")
            self.btn_start.configure(text="DÉMARRER CYCLE", fg_color="green")

        # 3. Mise à jour Jauges et Métriques
        self.card_temp.update_value(f"{self.model.temperature:.1f}")
        self.card_pressure.update_value(f"{self.model.pressure:.2f}")
        
        # Mise à jour niveau cuve (0 à 1.0 pour progressbar)
        self.tank_bar.set(self.model.tank_level / 100)
        self.lbl_tank_val.configure(text=f"{int(self.model.tank_level)} %")
        
        # Mise à jour couleurs Jauges (Si température trop haute > 65, on met en rouge)
        if self.model.temperature > 65 or self.model.temperature < 55:
            self.card_temp.label_value.configure(text_color="orange")
        else:
            self.card_temp.label_value.configure(text_color="#3B8ED0")

        # 4. KPIs
        self.card_ok.update_value(str(self.model.count_ok))
        self.card_nok.update_value(str(self.model.count_nok))
        self.card_trs.update_value(f"{self.model.get_kpi_trs():.1f}")

        # 5. Logs
        self.log_box.configure(state="normal")
        self.log_box.delete("1.0", "end")
        for log in reversed(self.model.logs):
            self.log_box.insert("end", log + "\n")
        self.log_box.configure(state="disabled")

        # Rappel de la fonction dans 100ms (10 FPS)
        self.after(100, self.update_ui_loop)