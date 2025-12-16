# PRO2102J - Fuzzing de Pile Protocolaire IoT guidé par IA (MAVLink)

**Master Cybersécurité des Systèmes Embarqués | Université Bretagne Sud**
* **Auteur :** Lyam Rylewski
* **Encadrant :** Philippe Tanguy
* **Année :** 2025

---

## Description du Projet

Ce projet vise à développer un Fuzzer Intelligent pour le protocole de communication de drones MAVLink. Contrairement aux fuzzers traditionnels qui utilisent une génération aléatoire ("dumb fuzzing"), ce projet implémente une approche "Smart Fuzzing" guidée par Intelligence Artificielle Générative.

L'objectif est d'utiliser un LLM local (Llama 3.1) pour analyser la spécification XML du protocole, comprendre la sémantique des champs, et générer des vecteurs d'attaques contextuels (Edge cases, Type confusion, Buffer overflows) afin de détecter des vulnérabilités logiques dans les autopilotes.

## Objectifs

1.  **Extraction de Spécifications :** Parsing des définitions `common.xml` MAVLink pour créer une grammaire structurée.
2.  **Génération Intelligente (Smart Fuzzing) :** Utilisation de Llama 3.1 pour produire des mutations complexes que l'aléatoire pur ne peut atteindre.
3.  **Environnement Hybride :**
    * Validation logicielle sur simulateur (SITL / Damn Vulnerable Drone).
    * Architecture modulaire permettant le passage ultérieur sur cible matérielle.

## Architecture Technique

Le système se décompose en trois blocs principaux :

1.  **Le Cerveau (AI Engine) :** Modèle Llama 3.1 hébergé localement via Ollama. Il reçoit des paquets valides et génère des variantes malveillantes.
2.  **Le Fuzzer (Injection) :** Script Python utilisant `pymavlink` pour encapsuler les payloads générés et les injecter via UDP.
3.  **La Cible (Target) :** Environnement de simulation ArduPilot SITL conteneurisé sous Docker.

## Technologies et Outils

| Catégorie | Outils Retenus | Rôle |
| :--- | :--- | :--- |
| **Protocole** | **MAVLink v1/v2** | Cible de l'analyse (Common & Ardupilot dialects) |
| **IA / LLM** | **Ollama + Llama 3.1** | Moteur de génération de mutations (Local, CPU-based) |
| **Langage** | **Python 3.10+** | Orchestration, Parsing et Injection |
| **Simulation** | **ArduPilot SITL** | Environnement de test sécurisé (Docker) |

## Installation et Utilisation

### Pré-requis
* Linux (Ubuntu 22.04/24.04 recommandé)
* Docker & Docker Compose
* Python 3.10+ avec `venv`
* Ollama (pour l'exécution du modèle IA)

### Installation
```bash
git clone [https://forgens.univ-ubs.fr/gitlab/e2100011/pro2102j-fuzzing-de-pile-protocolaire-iot.git](https://forgens.univ-ubs.fr/gitlab/e2100011/pro2102j-fuzzing-de-pile-protocolaire-iot.git)
cd pro2102j-fuzzing-de-pile-protocolaire-iot
./install_env.sh
