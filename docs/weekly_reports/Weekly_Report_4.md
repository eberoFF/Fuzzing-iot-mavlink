# 🗓️ Weekly Report 4 : Développement Core

**Période :** 27/10/2025 - 31/10/2025
**Auteur :** Lyam Rylewski

## 🎯 Objectifs
* Automatiser l'extraction XML vers JSON.
* Développer le générateur de "seeds" (messages valides).

## 🔨 Réalisations
1. **Extracteur Finalisé (`spec_extractor.py`) :**
   - Le script parcourt désormais automatiquement tout le fichier `common.xml`.
   - Génération réussie du fichier `mavlink_specs.json` complet.
2. **Générateur de Seeds (`seed_generator.py`) :**
   - Création de la fonction de génération capable de produire des paquets valides basés sur le JSON.
3. **Tests SITL :**
   - Premier test de "Dumb Fuzzing" (envoi aléatoire) sur le simulateur : Pas de crash, comportement stable.

## 🔮 Prochaines étapes
* Implémentation des mutations intelligentes (Bit flipping, Boundary testing).
* Amélioration du monitoring de crash.
