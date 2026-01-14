# 🏭 Unista Smart-Dosage Unit (Simulation IHM)

## 📋 Contexte du Projet
Ce projet a été développé dans le cadre d'une **candidature spontanée chez Unista**. 

L'objectif est de démontrer une compétence technique en **développement d'interfaces industrielles (IHM/SCADA)** modernes avec Python. Il s'agit d'un simulateur logiciel complet pilotant une machine industrielle fictive de dosage (pharmaceutique/cosmétique), mettant en œuvre une architecture logicielle robuste et évolutive.

---

## ⚙️ La Machine Fictive : "Smart-Dosage Unit"

Le logiciel simule le pilotage d'une unité de remplissage de flacons automatisée.

### Fonctionnalités simulées :
1.  **Physique Réaliste :**
    * **Gestion de Température :** Simulation de l'inertie thermique (montée/descente lente) et du "bruit" capteur (fluctuations réalistes).
    * **Hydraulique :** Simulation de la pression de pompe et de la consommation du liquide dans la cuve principale en fonction de la vitesse de production.
2.  **Modes de Marche :**
    * **Manuel / Auto / Nettoyage :** Sélecteur d'état machine.
    * **Arrêt d'Urgence (AU) :** Coupe instantanément la pression et les actionneurs, nécessite un réarmement manuel.
3.  **Gestion de Production (KPI) :**
    * Calcul en temps réel du **TRS (Taux de Rendement Synthétique)**.
    * Génération aléatoire de pièces **bonnes (OK)** et de **rebuts (NOK)** pour tester les compteurs.

---

## 🖥️ Interface Homme-Machine (IHM)

L'interface a été conçue avec **CustomTkinter** pour offrir une ergonomie moderne (Dark Mode, tactile-friendly), tout en respectant les standards de disposition industrielle :

* **Bandeau Supérieur (Header) :** État global de la machine (En Production, Arrêt, Défaut) et version du logiciel.
* **Zone Gauche (Commandes) :** Pilotage opérateur (Démarrage cycle, Remplissage cuve, Réglage vitesse convoyeur, Arrêt d'Urgence).
* **Zone Centrale (Synoptique) :** Visualisation graphique du niveau de la cuve en temps réel.
* **Zone Droite (Métrologie & KPI) :**
    * **Données Analogiques :** Température (°C) et Pression (Bar) avec code couleur d'alerte.
    * **Performance :** Compteurs de production et calcul du pourcentage de qualité.
* **Bandeau Inférieur (Logs) :** Journal des événements horodaté (Alarmes, changements d'état, fin de cycle).

![alt text](image.png)
---

## 🏗️ Architecture Technique

Le code est structuré selon le patron de conception **MVC (Modèle-Vue)** pour garantir la maintenabilité et séparer la logique métier de l'affichage.

### Structure des fichiers
```text
/Unista_Project
│
├── main.py           # Point d'entrée. Initialise l'application et injecte le Modèle dans la Vue.
│
├── model/
│   └── machine.py    # LE BACKEND (Logiciel pur).
│                     # Contient la logique de simulation, les calculs physiques
│                     # et la gestion des états. Indépendant de l'interface graphique.
│
└── view/
    ├── main_view.py  # LE FRONTEND (Interface).
    │                 # Gère la disposition des éléments et l'affichage.
    │                 # Interroge le Modèle périodiquement pour se mettre à jour.
    │
    └── components.py # BIBLIOTHÈQUE DE WIDGETS.
                      # Composants réutilisables (Cartes d'info, Badges d'état)
                      # pour éviter la duplication de code.
```

### Points forts du code :
* **Programmation Orientée Objet (POO) :** Utilisation de classes pour encapsuler les données.
* **Boucle non-bloquante :** L'interface reste réactive grâce à une boucle de mise à jour (`update_ui_loop`) découplée de la simulation physique.
* **Extensibilité :** Le fichier `machine.py` pourrait être remplacé par un connecteur **Modbus TCP** ou **OPC UA** pour piloter une vraie machine sans avoir à refaire toute l'interface graphique.

---

## 🚀 Installation et Lancement

### Prérequis
* Python 3.x installé.
* Librairie `customtkinter`.

### Instructions
1.  Installer les dépendances :
    ```bash
    pip install customtkinter packaging
    ```
2.  Lancer le simulateur :
    ```bash
    python main.py
    ```

---

*Projet réalisé pour démonstration technique - Candidature Unista.*