# 🗓️ Weekly Report 2 : Environnement et Prototypage

**Période :** 13/10/2025 - 17/10/2025
**Auteur :** Lyam Rylewski

## 🎯 Objectifs
* Mettre en place l'environnement de simulation (SITL).
* Valider la faisabilité de l'extraction de spécifications par IA (POC).

## 🔨 Réalisations
1. **Environnement Technique :**
   - Installation de Docker, ArduPilot SITL et MAVProxy.
   - Initialisation du dépôt GitLab et de l'environnement virtuel Python.
2. **Prototype Extraction (POC) :**
   - Script Python interrogeant GPT-4o pour extraire la structure de `HEARTBEAT`.
   - Résultat : JSON structuré obtenu avec succès.
3. **Validation Communication :**
   - Envoi réussi d'un paquet `HEARTBEAT` forgé vers le simulateur SITL via `pymavlink`.

## ⚠️ Blocages
* **Mapping :** Les noms de champs IA ne correspondent pas toujours à l'API `pymavlink`. (Solution : Table de mapping à prévoir).
