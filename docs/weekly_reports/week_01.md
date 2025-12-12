# 🗓️ Weekly Report 1 : Cadrage et État de l'art

**Période :** 06/10/2025 - 10/10/2025
**Auteur :** Lyam Rylewski

## 🎯 Objectifs
* Comprendre la transition du périmètre (BLE vers MAVLink).
* Analyser le fonctionnement interne du protocole MAVLink.
* Définir le modèle de menace et l'architecture cible.

## 🔨 Réalisations
1. **Analyse Protocolaire :**
   - Étude de la structure des paquets (Header, Payload, CRC) via `common.xml`.
   - Identification des contraintes : protocole série/UDP, pas de garantie de livraison.
2. **Définition Architecture :**
   - Cible : Pixhawk (ArduPilot).
   - Attaquant : Raspberry Pi 4 + Simpulse SL200/DTC BluSDR.
3. **Stratégie IA :**
   - Adoption de l'approche LLMIF : Extraction de specs -> Génération de seeds -> Guidage.

## 📝 Livrables
* Cahier des charges fonctionnel (EF/ENF).
* Planification prévisionnelle (Gantt).
