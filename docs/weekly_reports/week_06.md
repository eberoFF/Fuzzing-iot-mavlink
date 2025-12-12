# Rapport Hebdomadaire n°6

**Sujet :** Déploiement du banc de test SITL et validation de l'interception télémétrique
**Date :** 12 Décembre 2025
**Projet :** Fuzzing de pile protocolaire IoT (Drone)

## I. Objectifs de la semaine
L'objectif principal de cette itération était de finaliser l'installation de l'environnement de simulation "Damn Vulnerable Drone" (DVD), de résoudre les contraintes d'isolation réseau imposées par l'architecture Docker, et de valider techniquement la capacité à intercepter et interpréter les données de vol (protocole MAVLink) depuis un script Python.

## II. Réalisations Techniques

### 1. Infrastructure et Simulation
* Déploiement complet de l'architecture micro-services comprenant quatre conteneurs : Flight Controller (ArduPilot), Companion Computer, Ground Control Station (GCS) et Simulateur Physique (Gazebo).
* Validation du fonctionnement de la simulation de vol via l'interface web (Boot, Arming, Navigation autonome sur Waypoints).
* Vérification des logs internes du drone confirmant l'activité des capteurs (EKF3, GPS, Batterie).

### 2. Interfaçage Réseau et Contournement
* Diagnostic des problèmes de connectivité externe liés à l'absence de pont réseau (interface `docker0` inactive) sur la machine hôte.
* Mise en place d'une stratégie d'exécution interne : injection des scripts d'attaque directement au sein des conteneurs via les commandes `docker cp` et `docker exec`.
* Identification de la topologie interne : Cible identifiée sur le Companion Computer (10.13.0.3) et le GCS (10.13.0.4).

### 3. Développement des sondes (Python/MAVLink)
* Création d'un script d'interception utilisant la librairie `pymavlink`.
* Résolution des conflits d'identifiants MAVLink (changement de `source_system` en 245 pour éviter le rejet par le GCS).
* **Résultat validé :** Succès de l'interception des paquets `SYS_STATUS` (Niveau de batterie) et `VFR_HUD` (Altitude/Vitesse) en temps réel, directement depuis le flux interne du drone.
* Validation croisée avec les logs binaires `mav.tlog` générés par le système.

## III. Difficultés rencontrées et Solutions
* **Problème :** Impossibilité de communiquer avec le drone depuis l'hôte Linux (Erreurs "Connection Refused" et "Timeout").
* **Cause racine :** Isolation stricte des ports dans la configuration Docker "Lite" et problèmes de routage sur la VM hôte.
* **Solution :** Déplacement de la logique d'attaque à l'intérieur du périmètre Docker (Conteneur GCS) pour bénéficier d'un accès réseau local (localhost/127.0.0.1) aux flux de données non filtrés.

## IV. Prochaines étapes (Phase 2)
Avec un accès validé au flux de données et une capacité d'injection de paquets depuis l'intérieur du réseau, les travaux se porteront sur l'offensive :
1.  Analyse de la structure des paquets MAVLink interceptés.
2.  Développement d'un "Fuzzer" simple capable de générer des paquets malformés.
3.  Injection de commandes spécifiques (ex: Changement de mode de vol, Altitudes aberrantes) pour tester la robustesse du contrôleur de vol.
