# Fuzzing de Pile Protocolaire IoT avec IA

## 📋 Description du Projet

Ce projet consiste à étendre les travaux existants sur le fuzzing radio des objets connectés BLE (Bluetooth Low Energy) en intégrant des techniques d'Intelligence Artificielle, plus particulièrement des Large Language Models (LLM), pour améliorer la génération de tests de fuzzing et la détection de vulnérabilités. Le protocole MAVLink, un protocole de réseau point à point librement accessible sur drone

à envoyer : 
plannification sous forme de GANTT
début de cahier des charges
ce que j'ai compris du projet 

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

TO DO

## 🛠️ Technologies Utilisées

- **Protocole** : Bluetooth Low Energy (BLE)
- **LLM** : OpenAI GPT, autres modèles selon besoins
- **Matériel** : Raspberry Pi, nRF52840, ESP32
- **Frameworks** : WHAD, Scapy, ESP-IDF
- **Langages** : Python, C, (éventuellement C++)

## 📅 Planification

### Livrables Principaux
- **L1** (25/10/2025) : Rapport intermédiaire avec spécifications
- **L2** (15/11/2025) : Présentation intermédiaire
- **L3** (10/01/2026) : Rapport final
- **L4** (20/01/2026) : Présentation finale

### Échéances Clés

TO DO

## 👥 Rôles et Permissions GitLab

### Philippe Tanguy (Encadrant)
**Rôle recommandé :** **Maintainer**

#### Justification du rôle :
- **Accès complet** au code pour suivi et review
- **Droits de merge** pour validation des contributions
- **Gestion des branches** protégées si nécessaire
- **Accès à la CI/CD** pour monitoring des tests
- **Permissions de modération** (issues, merge requests)

## 🚀 Installation et Utilisation

TO DO

```bash
# Exemple d'installation
git clone https://forgens.univ-ubs.fr/gitlab/e2100011/pro2102j-fuzzing-de-pile-protocolaire-iot.git
cd pro2102j-fuzzing-de-pile-protocolaire-iot
pip install -r requirements.txt
```

## 📊 Métriques et Évaluation

- Couverture de code
- Nombre de vulnérabilités détectées
- Temps de découverte des bugs
- Performance des seeds générés
- Comparaison avec méthodes traditionnelles

## 📚 Documentation

- [État de l'art existant](docs/state_of_art.md)
- [Spécifications techniques](docs/technical_specs.md)
- [Guide d'utilisation](docs/user_guide.md)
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

- **Étudiant** : [Votre Nom]
- **Encadrant** : Philippe Tanguy - philippe.tanguy@univ-ubs.fr
- **Département** : Cybersécurité des Systèmes Embarqués

---

*Dernière mise à jour : 7 Octobre 2025*