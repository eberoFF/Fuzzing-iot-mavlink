# 🗓️ Weekly Report 5 : Implémentation des Mutations Intelligentes

**Période :** 01/12/2025 - 05/12/2025
**Auteur :** Lyam Rylewski

## 🎯 Objectifs de la semaine
* Passer du "Dumb Fuzzing" (aléatoire) au "Smart Fuzzing" (guidé par la structure).
* Implémenter le module de mutation (`src/mutator.py`) exploitant les spécifications JSON.
* Améliorer la robustesse du monitoring pour détecter les "hangs" (gels) du drone.

## 🔨 Travaux à réaliser

### 1. Développement du Mutateur (`src/mutator.py`)
J'ai développé une classe Python capable de prendre un message valide (Seed) et de lui appliquer des altérations ciblées basées sur les types de données extraits par le LLM :
* **Stratégie "Boundary" (Limites) :** Pour chaque champ numérique (ex: `param1` float), injection automatique des valeurs limites (`MIN`, `MAX`, `0`, `NaN`, `Inf`).
* **Stratégie "Bit-Flip" :** Inversion aléatoire de bits dans les champs critiques (`command_id`, `target_system`).
* **Stratégie "Overflow" :** Injection de valeurs dépassant la capacité du type (ex: 256 pour un `uint8`) pour tester la robustesse du parser.

### 2. Intégration dans le Moteur (Engine)
* Modification de la boucle principale du fuzzer pour alterner entre :
    1.  Envoi d'un message valide (pour maintenir la connexion).
    2.  Envoi de 10 versions mutées de ce message.
* **Résultat :** Le fuzzer ne tire plus "au hasard", il teste les cas limites définis par la spécification.

### 3. Amélioration du Monitoring
* Le simple "Heartbeat check" ne suffisait pas. J'ai ajouté une mesure de la **latence**.
* Si le drone met plus de 500ms à répondre à un `PING` (ou Heartbeat) après une injection, cela est loggué comme une "Anomalie de Performance" (potentiel DoS).

## 🧪 Résultats Campagne #2 (SITL)
* **Cible :** ArduPilot SITL (Docker).
* **Messages testés :** `COMMAND_LONG` et `RC_CHANNELS_OVERRIDE`.
* **Observations :**
    * Le SITL rejette correctement la plupart des valeurs hors limites (Code : `MAV_RESULT_FAILED`).
    * **Découverte :** Quelques séquences de mutations provoquent un ralentissement visible de la simulation (latence > 1s), suggérant une surcharge du CPU du drone simulé.

## ⚠️ Difficultés
* **Gestion du redémarrage :** Quand le fuzzer plante le simulateur (rare mais arrivé une fois), il faut redémarrer le conteneur Docker manuellement.
    * *Plan d'action :* Automatiser le redémarrage du conteneur via un script Python (`docker-py`).

## 📝 Livrables
* Script `src/mutator.py` opérationnel.
* Logs de la campagne #2 (`logs/campaign_2025-12-05.log`).
