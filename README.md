# PRO2102J - Fuzzing de Pile Protocolaire IoT guidé par IA (MAVLink)

**Master Cybersécurité des Systèmes Embarqués | Université Bretagne Sud**
* **Auteur :** Lyam Rylewski
* **Encadrant :** Philippe Tanguy
* **Année :** 2025

---

## 📋 Description du Projet

Ce projet vise à développer un **Fuzzer Intelligent** pour le protocole de communication de drones **MAVLink**. Contrairement aux fuzzers traditionnels (comme *4D-Fuzzer*) qui utilisent une génération aléatoire ("dumb fuzzing"), ce projet implémente une approche **"Smart Fuzzing" guidée par LLM** (inspirée par *LLMIF* et *ChatAFL*).

L'objectif est d'utiliser des modèles d'IA (GPT-4o) pour "comprendre" la spécification XML du protocole, générer des cas de tests contextuels, et détecter des vulnérabilités logiques dans les autopilotes (ArduPilot/PX4).

## 🎯 Objectifs

1.  **Extraction de Spécifications :** Automatiser la conversion des fichiers `common.xml` MAVLink en une grammaire de fuzzing exploitable via LLM.
2.  **Génération Intelligente :** Produire des scénarios d'attaques complexes (séquences d'états) que le fuzzing aléatoire ne trouve pas.
3.  **Environnement Hybride :**
    * Validation logicielle sur simulateur (**Damn Vulnerable Drone** / SITL).
    * Validation matérielle sur contrôleur de vol réel (**Pixhawk** + Modems **Simpulse/DTC**).

## 🏗️ Architecture Technique

Le système se décompose en trois blocs principaux :

1.  **Le Cerveau (LLM Processor) :** Analyse la documentation et génère des seeds valides (JSON).
2.  **Le Fuzzer (Engine) :** Script Python utilisant `pymavlink` et `scapy` pour injecter les paquets. Il gère la connexion UDP (Simu) ou Série (Radio).
3.  **La Cible (Target) :** 
    * *Simulation :* Conteneurs Docker (ArduPilot SITL + Gazebo).
    * *Matériel :* Pixhawk 2.4.8 via lien RF sécurisé (AES).

## 🛠️ Technologies et Outils

| Catégorie | Outils Retenus | Rôle |
| :--- | :--- | :--- |
| **Protocole** | **MAVLink v1/v2** | Cible de l'analyse (Common & Ardupilot dialects) |
| **IA / LLM** | **Llama (LLM home made)** | Extraction de specs et génération de mutations |
| **Langages** | **Python 3.10+** | Développement du Fuzzer |
| **Libs** | **Scapy, Pymavlink** | Manipulation de paquets bas niveau |
| **Simu** | **Damn Vulnerable Drone** | Environnement de test (Docker/SITL) sûr |
| **Hardware** | **Pixhawk, RPi 4** | Cible physique et Attaquant |
| **Radio** | **Simpulse SL200 / DTC** | Liaison de données réelle (SDR) |

## 🚀 Installation et Utilisation

### Pré-requis
* Linux (Kali ou Ubuntu)
* Docker & Docker Compose (pour le simulateur)
* Clé API OpenAI (pour le module LLM)

### 1. Installation de l'environnement
```bash
git clone [https://forgens.univ-ubs.fr/gitlab/e2100011/pro2102j-fuzzing-de-pile-protocolaire-iot.git](https://forgens.univ-ubs.fr/gitlab/e2100011/pro2102j-fuzzing-de-pile-protocolaire-iot.git)
cd pro2102j-fuzzing-de-pile-protocolaire-iot
pip install -r requirements.txt
./install_env.sh