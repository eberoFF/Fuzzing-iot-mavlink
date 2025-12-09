# 📈 Main Weekly Report - Suivi Global du Projet

**Projet :** Fuzzing de Pile Protocolaire IoT guidé par IA (MAVLink)
**Auteur :** Lyam Rylewski
**Période :** Octobre 2025

---

## 📅 Vue d'ensemble des avancements

### Semaine 1 (06/10 - 10/10) : Cadrage et Analyse
* **Transition protocolaire :** Passage de l'étude BLE vers MAVLink.
* **Analyse technique :** Étude de la structure des paquets MAVLink (Header, Payload, CRC) et des spécifications XML (`common.xml`).
* **Définition des objectifs :** Extraction de specs par IA, Génération de seeds, Monitoring.
* **Livrables :** Cahier des charges, Planification prévisionnelle.

### Semaine 2 (13/10 - 17/10) : Environnement et Prototypage
* **Infrastructure :** Mise en place de l'environnement de simulation (SITL, MAVProxy) et du dépôt GitLab.
* **POC Extraction IA :** Premier script Python pour interroger GPT-4o et convertir des définitions XML en JSON.
* **POC Communication :** Validation de l'envoi de paquets via `pymavlink` vers le simulateur.

### Semaine 3 (20/10 - 24/10) : Architecture et Structuration
* **Validation :** Réunion avec l'encadrant (M. Tanguy) pour valider le matériel (Pixhawk, Simpulse/DTC).
* **Modélisation :** Création des diagrammes d'architecture (OTA Fuzzing), de séquence et d'états.
* **Refactoring :** Réorganisation professionnelle du dépôt (`src/`, `docs/`, `data/`) pour séparer code et documentation.
* **Livrable :** Rapport intermédiaire (L1).

### Semaine 4 (27/10 - 31/10) : Développement Core (Extraction & Génération)
* **Automatisation :** Finalisation du script `spec_extractor.py` pour traiter l'intégralité de `common.xml`.
* **Génération :** Implémentation du `seed_generator.py` capable de créer des paquets valides à partir des JSONs extraits.
* **Tests préliminaires :** Premiers tirs de fuzzing "dumb" (aléatoire) sur le simulateur pour valider la chaîne de crash-detection.

---

## 📊 État des Risques et Points d'Attention

* **Matériel Radio :** En attente de confirmation définitive sur la disponibilité des modems (Simpulse vs DTC) pour la phase finale.
* **Coût API LLM :** Stratégie d'optimisation mise en place (Extraction "One-shot" avec GPT-4o, puis utilisation locale des JSONs).