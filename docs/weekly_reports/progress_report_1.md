# Progress Report 1 : Modélisation et État de l'Art
**Sujet :** Architecture Système et Validation SOTA

**Auteur :** Lyam Rylewski

## Contexte
Ce rapport d'avancement valide la phase de conception théorique. L'objectif était de transformer l'étude bibliographique en une architecture technique concrète et de valider les choix par rapport à l'état de l'art (SOTA).

## 🔨 Travaux Réalisés

### 1. Modélisation et Schémas
Réalisation des diagrammes structurants pour le rapport et le développement :
* **Architecture Globale :** Définition des flux entre le Moteur IA (Llama), le Fuzzer Python et la Cible (SITL/Docker).
* **Machine à États MAVLink :** Modélisation de la séquence critique *Connexion -> Heartbeat -> Armement* pour guider le fuzzer.
* **Diagramme de Séquence :** Illustration du protocole "Mission Upload" pour justifier l'approche *Stateful*.

### 2. Validation État de l'Art (SOTA)
Vérification des approches existantes pour positionner notre contribution :
* Analyse de **ChatAFL** et **LLMIF** : Confirmation qu'ils ciblent des protocoles IoT génériques (Zigbee) ou serveurs, laissant un vide scientifique sur MAVLink/Drones.
* Adoption du modèle de menace **STRIDE** : Adaptation spécifique aux vecteurs d'attaque drones (Spoofing GCS, Denial of Service via Flooding).

### 3. Choix Techniques
* Décision d'utiliser **ArduPilot SITL** au lieu de PX4 pour sa meilleure documentation et facilité de conteneurisation Docker.
* Validation de l'utilisation de `pymavlink` pour la gestion bas-niveau du CRC, laissant l'IA se concentrer sur la sémantique (Payload).

## Conclusion
L'architecture est validée. Les schémas produits serviront de base à l'implémentation du `spec_extractor` et structureront le chapitre "Conception" du Livrable 3.
