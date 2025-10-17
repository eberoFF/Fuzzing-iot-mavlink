# Fuzzing de Pile Protocolaire IoT avec IA

Projet de Master Cybersécurité des Systèmes Embarqués
Encadrant : Philippe Tanguy
Année académique : 2025-2026

Table des Matières

* Description du Projet
* Objectifs
* Architecture Technique
* Technologies et Outils Utilisés
* Planification et Livrables
* Installation et Utilisation
* Fonctionnalités
* Limitations Connues
* Perspectives d'Évolution
* Documentation et Ressources
* Contribution
* Licence
* Contact


# 📋 Description du Projet

Ce projet vise à étendre les travaux existants sur le fuzzing radio des objets connectés en intégrant des techniques d'Intelligence Artificielle (IA), plus particulièrement des Large Language Models (LLM), pour améliorer la génération de tests de fuzzing et la détection de vulnérabilités.
Le protocole cible est MAVLink, un protocole de communication utilisé pour les drones. Ce projet s'appuie sur les travaux précédents réalisés sur le protocole Bluetooth Low Energy (BLE) et vise à adapter ces techniques à un nouveau contexte.

# 🎯 Objectifs

## Objectifs Principaux

1. Étendre les travaux existants : Reprendre et adapter le fuzzing radio existant pourBLE vers MAVLink.
2. Implémenter des techniques de fuzzing guidées par IA : Intégrer des modèles LLM pour améliorer l'efficacité du fuzzing.
3. Améliorer l'efficacité de détection des vulnérabilités : Preuve de koncepute de la nouvelle approche.
4. Valider l'approche sur des cibles IoT réelles : Test sur des drones et leur infrastructure.

## Fonctionnalités Attendues

* Génération intelligente de cas de test.
* Guidage du fuzzer lors des plateaux d'états (state plateaus).
* Analyse automatique des réponses pour détecter des anomalies.
* Intégration de modèles LLM pour améliorer la couverture des tests.


# 🏗️ Architecture Technique
Diagramme de Flux
markdownDownloadCopy code+-----------------+       +-------------------+       +--------------------------+
| Fuzzer         |       | Génération de     |       | Émission Radio          |
| (Python/WHAD)  +-------+ Cas de Tests      |       | (MAVLink sur Modem)     |
|                |       | (LLM/ChatGPT)     |       +-----------------------+
+-----------------+       +-------------------+             |
                             |                       |                           |
                             v                       v                           v
                   +--------------------------+  +-----------------------------+
                   | Monitoring et Logging   |  | Analyse des Réponses       |
                   +--------------------------+  +-----------------------------+

## Composants Clés

1. Fuzzer de Base : Implémenté en Python avec le framework WHAD.
2. Modèle LLM : Utilisation de GPT-3.5-turbo pour l'extraction des spécifications et la génération de cas de test.
3. Interface Radio : Modem DTC BluSDR ou Simpulse SL200 pour les communications MAVLink.
4. Système d'Exploitation : Raspberry Pi OS ou Armbian.

## Outils de Développement

* Langages : Python, C, (éventuellement C++).
* Frameworks : WHAD, Scapy, ESP-IDF.
* Bibliothèques : pymavlink pour le parsing MAVLink.


# 🛠️ Technologies et Outils Utilisés

* Protocoles : MAVLink, Bluetooth Low Energy (BLE).
* Modèles IA : OpenAI GPT-3.5-turbo et GPT-4o.
* Matériel : Raspberry Pi, DTC BluSDR, Simpulse SL200, Pixhawk.
* Logiciels : Python 3.9+, Scapy, AFL, ChatAFL, LLMIF.

## Dépendances

Les dépendances nécessaires sont listées dans le fichier requirements.txt et incluent :

* pymavlink
* beautifulsoup4
* requests
* fitz
* scapy
* git+https://github.com/openai/whisper.git


# 📅 Planification et Livrables

## Calendrier Prévisionnel

- **L1** (18/10/2025) : Rapport intermédiaire avec spécifications
- **L2** (03/11/2025) : Présentation intermédiaire
- **L3** (19/12/2025) : Rapport final
- **L4** (09/01/2026) : Présentation finale

## Étapes Clés

1. État de l'art et Spécifications (3 semaines).
2. Conception du Fuzzer (3 semaines).
3. Développement (4 semaines).
4. Tests et Validation (2 semaines).
5. Restitution Finale (2 semaines).


# 🚀 Installation et Utilisation

## Dépendances

Afin de reproduire ce projet, installez les dépendances suivantes :

```bash
# Exemple d'installation
git clone https://forgens.univ-ubs.fr/gitlab/e2100011/pro2102j-fuzzing-de-pile-protocolaire-iot.git
cd pro2102j-fuzzing-de-pile-protocolaire-iot
pip install -r requirements.txt
```

# 📚 Fonctionnalités

## Caractéristiques Principales

1. Extraction Automatique de Spécifications : Analyse des documents de spécification MAVLink pour générer des structures de messages valides.
2. Génération Intelligente de Cas de Test : Utilisation de LLM pour générer des seeds et des mutations.
3. Gestion des États : Modélisation de la machine à états du protocole MAVLink.
4. Guidage du Fuzzer : Utilisation de LLM pour sortir des plateaux d'états et explorer de nouvelles branches.
5. Analyse des Réponses : Détection d'anomalies et de crashs.

## Exemple de Cas de Test

* Génération de messages MAVLink valides (ex: HEARTBEAT, COMMAND_LONG).
* Injection de valeurs limite ou malformées pour tester la robustesse du système.


# Limitations Connues

* Couverture Limitée : Le projet se concentre actuellement sur une sous-partie du protocole MAVLink.
* Performance : La génération de tests par LLM peut être coûteuse si non optimisée.
* ** Dépendance Matérielle** : Nécessite un matériel spécifique (Raspberry Pi, modem MAVLink).


# Perspectives d'Évolution

1. Expansion Protocolaire : Étendre le projet à d'autres protocoles IoT.
2. Optimisation des Performances : Améliorer l'efficacité du modèle LLM pour réduire les coûts.
3. Intégration avec d'autres Outils : Intégrer le fuzzer avec des frameworks de sécurité existants.
4. Support de Protocoles Chiffrés : Ajouter la prise en charge de protocoles sécurisés avec chiffrement AES.


# Documentation et Ressources

## Rapports et Documents

* État de l'art existant
* Spécifications techniques détaillées
* Guide d'utilisation
* Rapports hebdomadaires

## Liens Utiles

* Documentation MAVLink officielle
* Guide de démarrage rapide pour ArduPilot
* Référencement des Vulnérabilités CVE


# Contribution

## Comment Contribuer

1. Forker le dépôt.
2. Créer une branche (git checkout -b feature/ma-feature).
3. Vítre des modifications.
4. Pusher la branche et créer une Merge Request.


# Licence

Ce projet est protégé sous licence GPLv3 et réalisé dans le cadre académique de l'Université Bretagne Sud.

# Contact

* Étudiant : Lyam RYLEWSKI
Email : rylewski.e2100011@etud.univ-ubs.fr
* Encadrant : Prof. Philippe TANGUY
Email : philippe.tanguy@univ-ubs.fr
* Département : Cybersécurité des Systèmes Embarqués

*Dernière mise à jour : 17 Octobre 2025*