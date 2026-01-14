import random
import time
from threading import Thread

class MachineBackend:
    def __init__(self):
        # État de la machine
        self.running = False
        self.emergency_stop = False
        self.mode = "MANUEL"  # MANUEL, AUTO, NETTOYAGE
        
        # Données Physiques (Simulation)
        self.tank_level = 100.0  # Pourcentage
        self.temperature = 20.0  # °C (Ambiante au départ)
        self.target_temp = 60.0  # °C Consigne
        self.pressure = 0.0      # Bar
        self.conveyor_speed = 0  # %
        
        # KPIs / Compteurs
        self.total_produced = 0
        self.count_ok = 0
        self.count_nok = 0
        self.start_time = time.time()
        
        # Logs (Liste de tuples : (heure, message))
        self.logs = []
        self.add_log("Système initialisé - Prêt")

    def toggle_start(self):
        if not self.emergency_stop:
            self.running = not self.running
            status = "DÉMARRAGE" if self.running else "ARRÊT"
            self.add_log(f"Commande opérateur : {status}")

    def trigger_emergency(self):
        self.emergency_stop = True
        self.running = False
        self.pressure = 0
        self.add_log("!!! ARRÊT D'URGENCE ENCLENCHÉ !!!")

    def reset_emergency(self):
        self.emergency_stop = False
        self.add_log("Arrêt d'urgence réarmé.")

    def refill_tank(self):
        self.tank_level = 100.0
        self.add_log("Remplissage cuve effectué.")

    def add_log(self, message):
        timestamp = time.strftime("%H:%M:%S")
        self.logs.append(f"[{timestamp}] {message}")
        # On garde seulement les 20 derniers logs
        if len(self.logs) > 20:
            self.logs.pop(0)

    def update_physics(self):
        """Cette méthode est appelée périodiquement pour simuler la physique"""
        
        # 1. Simulation Température (Inertie thermique + Bruit capteur)
        target = self.target_temp if self.running else 20.0
        # La température tend vers la cible doucement
        if self.temperature < target:
            self.temperature += 0.2
        elif self.temperature > target:
            self.temperature -= 0.1
        
        # Ajout de "bruit" (les capteurs ne sont jamais parfaits)
        noise = random.uniform(-0.1, 0.1)
        self.temperature += noise

        # 2. Simulation Pression et Niveau si en marche
        if self.running and not self.emergency_stop:
            # Pression monte
            self.pressure = 2.5 + random.uniform(-0.05, 0.05)
            
            # Le niveau baisse
            self.tank_level -= 0.05 * (self.conveyor_speed / 50) # Vitesse influe conso
            if self.tank_level <= 0:
                self.tank_level = 0
                self.running = False
                self.add_log("ALARME : Cuve vide !")
            
            # Simulation Production (Hasard OK/NOK)
            # On simule une pièce produite toutes les X itérations
            if random.random() < (self.conveyor_speed / 2000): 
                self.total_produced += 1
                if random.random() > 0.05: # 95% de chance OK
                    self.count_ok += 1
                else:
                    self.count_nok += 1
                    self.add_log("Défaut qualité détecté (Rebut)")
        else:
            self.pressure = 0.0

    def get_kpi_trs(self):
        """Calcul simple du TRS (Taux de qualité ici pour l'exemple)"""
        if self.total_produced == 0:
            return 0.0
        return (self.count_ok / self.total_produced) * 100