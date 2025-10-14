# Fuzzing de Pile Protocolaire IoT avec IA

## 📋 Description du Projet

Ce projet consiste à étendre les travaux existants sur le fuzzing radio des objets connectés BLE (Bluetooth Low Energy) en intégrant des techniques d'Intelligence Artificielle, plus particulièrement des Large Language Models (LLM), pour améliorer la génération de tests de fuzzing et la détection de vulnérabilités. Le protocole MAVLink, un protocole de réseau point à point librement accessible sur drone.

### Contexte

- **Sujet** : Fuzzing de pile protocolaire IoT guidé par l'IA
- **Encadrant** : Philippe Tanguy
- **Formation** : Master Cybersécurité des Systèmes Embarqués - M1 S1
- **Période** : Octobre 2025

## 🎯 Objectifs

### Principaux

- Reprendre et étendre le travail existant sur le fuzzing BLE
- Implémenter des techniques de fuzzing guidées par LLM
- Améliorer l'efficacité de détection des vulnérabilités
- Valider l'approche sur des cibles IoT réelles

### Techniques

- Extraction automatique des spécifications protocolaires via LLM
- Génération intelligente de seeds de test
- Guidage du fuzzer lors des plateaux d'état (state plateaus)
- Analyse des séquences de messages prometteuses

## 🏗️ Architecture du Projet

📂 pro2102j-fuzzing-de-pile-protocolaire-iot
 |-- 📂 Diagramme de flux
 |  |-- 📊 Fuzzing_-_vulnerability_discovery_process.pdf 
 |  |-- 📊 TO DO
 |  |-- 📊 TO DO
 |
 |-- 📂 Documents utiles
 |  |-- 📔 BluSDR-6-BluSDR-Module.pdf
 |  |-- 📔 SL200_datasheet_2021.pdf
 |  |-- 📔 Security_Analysis_of_the_Drone_Communication.pdf
 |
 |-- 📂 Weekly Report
 |  |-- 📄 Main Weekly Report
 |  |-- 📂 Weekly Report 1
 |  |-- 📂 Weekly Report 2
 |  |-- 📂 Weekly Report 3
 |  |-- 📂 Weekly Report 4
 |
 |-- 📂 Image (TO DO)
 |-- 📂 Outils (TO DO)
 |-- 📖 README.md

## 🛠️ Technologies Utilisées

- **Protocole** : Bluetooth Low Energy (BLE) & MavLink
- **LLM** : OpenAI GPT, autres modèles selon besoins
- **Matériel** : Raspberry Pi, nRF52840, ESP32
- **Frameworks** : WHAD, Scapy, ESP-IDF
- **Langages** : Python, C, (éventuellement C++)

## 📅 Planification

### Livrables Principaux

- **L1** (18/10/2025) : Rapport intermédiaire avec spécifications
- **L2** (03/11/2025) : Présentation intermédiaire
- **L3** (19/12/2025) : Rapport final
- **L4** (09/01/2026) : Présentation finale

### Échéances Clés

TO DO

## 🚀 Installation et Utilisation

TO DO

```bash
# Exemple d'installation
git clone https://forgens.univ-ubs.fr/gitlab/e2100011/pro2102j-fuzzing-de-pile-protocolaire-iot.git
cd pro2102j-fuzzing-de-pile-protocolaire-iot
pip install -r requirements.txt
```

## 📊 Métriques et Évaluation

TO DO

## 📚 Documentation

- [État de l'art existant] ✅
- [Spécifications techniques] TO DO
- [Guide d'utilisation] TO DO
- [Rapports hebdomadaires](weekly_reports/)

## 🤝 Contribution

1. Fork du projet
2. Création d'une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commit des changements (`git commit -m 'Add some AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Création d'une Merge Request

## 📝 License

Ce projet est réalisé dans le cadre académique de l'Université Bretagne Sud.

## 📞 Contact

- **Étudiant** : Lyam Rylewski - rylewski.e2100011@etud.univ-ubs.fr
- **Encadrant** : Philippe Tanguy - philippe.tanguy@univ-ubs.fr
- **Département** : Cybersécurité des Systèmes Embarqués

---

*Dernière mise à jour : 14 Octobre 2025*