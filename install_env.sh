#!/bin/bash

echo "Démarrage de l'installation de l'environnement..."

# 1. Installation des dépendances système
echo "Installation des paquets système..."
sudo apt update
sudo apt install -y git python3-venv docker.io docker-compose-v2

# 2. Configuration Python
echo "Configuration de l'environnement virtuel Python..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "venv créé."
fi
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# 3. Installation des outils externes (DVD & 4D-Fuzzer)
echo "Récupération des outils externes..."
mkdir -p external_tools
cd external_tools

if [ ! -d "Damn-Vulnerable-Drone" ]; then
    echo "Téléchargement de Damn Vulnerable Drone..."
    git clone https://github.com/nicholasaleks/Damn-Vulnerable-Drone.git
    # Pré-chargement des images Docker (Optionnel mais pratique)
    # cd Damn-Vulnerable-Drone && docker compose -f docker-compose-lite.yaml pull && cd ..
else
    echo "DVD est déjà installé."
fi

if [ ! -d "4D-Fuzzer" ]; then
    echo "Téléchargement de 4D-Fuzzer..."
    git clone https://github.com/BOB4Drone/4D-Fuzzer.git
else
    echo "4D-Fuzzer est déjà installé."
fi

cd ..
echo "Installation terminée ! Tu peux lancer le projet."
