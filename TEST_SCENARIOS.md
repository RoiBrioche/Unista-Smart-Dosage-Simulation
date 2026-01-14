# 🧪 Guide de Démonstration & Parcours de Test

Ce document propose un scénario de test rapide (3 minutes) pour explorer les fonctionnalités du simulateur **Unista Smart-Dosage Unit**.

Suivez ces étapes pour visualiser le comportement de l'interface et la logique de pilotage simulée.

---

## 🟢 Scénario 1 : Démarrage Normal et Régulation
*Objectif : Vérifier l'activation des actionneurs et la simulation physique.*

1.  **Lancement :** Lancez l'application `main.py`.
    * *Observation :* Le statut en haut à droite est **"PRÊT / ATTENTE"** (Gris). La température est ambiante (~20°C).
2.  **Mise en route :** Cliquez sur le bouton vert **"DÉMARRER CYCLE"**.
    * *Observation :*
        * Le statut passe à **"EN PRODUCTION"** (Vert).
        * La **Pression** monte instantanément vers ~2.5 Bar.
        * La **Température** commence à grimper doucement (inertie thermique) pour viser la consigne de 60°C.
        * La barre de **Niveau Cuve** commence à descendre lentement.

---

## ⚡ Scénario 2 : Variation de Cadence (Interactivité)
*Objectif : Voir l'impact des commandes opérateur sur le processus.*

1.  **Accélération :** Dans la zone de gauche, déplacez le curseur **"Vitesse Convoyeur"** vers la droite (100%).
    * *Observation :*
        * Le niveau de la cuve descend visiblement plus vite (consommation accrue).
        * Les compteurs **"Pièces OK"** et **"Total"** s'incrémentent plus rapidement.
2.  **Qualité (Aléatoire) :** Observez les compteurs "Rebuts (NOK)".
    * *Observation :* De temps en temps, une pièce défectueuse est simulée et le compteur s'incrémente. Une ligne apparaît dans les **Logs** en bas : *"Défaut qualité détecté"*.

---

## 🚨 Scénario 3 : Gestion de Sécurité (Arrêt d'Urgence)
*Objectif : Tester la priorité absolue de la sécurité.*

1.  **Action :** Alors que la machine tourne, cliquez sur le gros bouton rouge **"ARRÊT D'URGENCE"**.
    * *Observation Immédiate :*
        * Le statut clignote ou passe au **ROUGE ("DÉFAUT / AU")**.
        * La **Pression** tombe immédiatement à 0 Bar (arrêt pompe).
        * Le chauffage s'arrête (la température commence à redescendre doucement).
        * La production (compteurs) se fige.
        * Un message critique apparaît dans les Logs.
2.  **Tentative de redémarrage :** Essayez de cliquer sur "DÉMARRER CYCLE".
    * *Observation :* Rien ne se passe. La sécurité empêche le redémarrage tant que l'AU est actif.
3.  **Réarmement :** Cliquez sur le bouton **"RÉARMER URGENCE"** (devenu orange), puis cliquez sur **"DÉMARRER CYCLE"**.
    * *Observation :* La production reprend.

---

## 💧 Scénario 4 : Gestion des Pannes (Cuve Vide)
*Objectif : Voir la réaction automatique du système.*

1.  **Action :** Laissez la machine tourner (vitesse max) jusqu'à ce que la cuve soit à 0%.
    * *Observation :*
        * La machine s'arrête toute seule.
        * Un log **"ALARME : Cuve vide !"** est généré.
2.  **Résolution :** Cliquez sur le bouton **"REMPLIR CUVE"**.
    * *Observation :* La jauge remonte à 100%. Vous pouvez relancer la production.

---

## 📊 Vérification des Logs
Jetez un œil au bandeau inférieur (Scrollable Textbox).
* *Observation :* Vous devriez voir l'historique complet de votre session (Heure : Message), prouvant la traçabilité des événements.