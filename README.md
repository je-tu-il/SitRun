# 🛋️🏃‍♂️ SitRun - Le Run Parfait Depuis Votre Canapé

> **Générateur d'activités sportives artificielles (Course à pied, Vélo, Marche) & Créateur de fichiers GPX 100% réalistes pour Strava, Garmin, Coros et Apple Health.**

Inspiré de l'expérience de *Canaprun.com*, **SitRun** est une solution moderne, **100% gratuite et sans limite d'exportation**, dotée d'une interface ultra-intuitive pour concevoir sur mesure vos traces GPS, simuler des données physiologiques cohérentes (rythme cardiaque, cadence, dénivelé réel) et les exporter au format GPX officiel.

---

## ✨ Fonctionnalités Principales

### 🗺️ 1. Tracé Intuitif sur Carte Interactive
- **Aimant automatique sur routes & sentiers (Snap to road)** : Grâce au moteur de routage OpenStreetMap (OSRM), vos clics suivent fidèlement les trottoirs, sentiers de parcs, pistes cyclables et routes.
- **Mode Vol d'oiseau / Ligne droite** : Idéal pour les raccourcis à travers champ, les pistes d'athlétisme (400m) ou les dessins GPS (GPS Art).
- **Outils rapides** :
  - `🔁 Boucler` : Connecte en un clic l'arrivée au point de départ par la route.
  - `↶ Annuler` (Ctrl+Z) & `↷ Rétablir` (Ctrl+Y) avec historique de 50 actions.
  - `⇄ Inverser` le sens du parcours.
  - `📂 Importer GPX` : Chargez un tracé existant pour régénérer son allure, son horodatage ou son cardio.
  - Recherche instantanée d'adresses, villes ou parcs (géocodage Nominatim).
  - 5 fonds de carte au choix : Voyager (Clair), Dark (Sombre), OpenStreetMap, Satellite (Esri), Topographique Relief.

### ⏱️ 2. Moteur Physiologique & Allure Réaliste
- **Multi-sport** : Course à pied 🏃, Cyclisme 🚴, Marche / Randonnée 🚶.
- **Double contrôle Allure / Vitesse** : Réglage instantané en `min/km` (ex: 4:45 /km) ou en `km/h` (ex: 12.63 km/h).
- **Profils d'effort dynamiques** :
  - **Régulier** : Allure stable avec micro-variations respiratoires humaines (±3%).
  - **Negative Split** : Départ prudent, accélération progressive et sprint final (le profil idéal pour les records personnels sur Strava !).
  - **Positive Split** : Départ rapide avec légère fatigue progressive.
  - **Fractionné / Intervalles** : Échauffement 1 km puis cycles alternant 400m rapides et 200m de récupération active.
  - **Adapté au relief (GAP)** : Ralentissement naturel en côte et relance en descente.

### ❤️ 3. Données Cardiaques & Biomatiques (Garmin TrackPointExtension)
- **Fréquence cardiaque dynamique** :
  - Montée progressive lors de l'échauffement (Warmup sur les premiers 800m).
  - Corrélation avec les montées (hausse des BPM) et les descentes.
  - Variabilité naturelle (HRV jitter) pour éviter toute courbe plate suspecte.
- **Cadence de pas / pédalage** : 160-190 spm en course, 70-100 rpm à vélo.
- **Bruit GPS sub-métrique (Anti-détection)** : Reproduction fidèle de la dérive naturelle des puces GNSS (Garmin / Apple Watch / Coros).
- **Empreinte d'appareil officielle** : Signatures Garmin Forerunner 965, Fēnix 7, Apple Watch Ultra 2, Coros Pace 3 intégrées dans le fichier XML.

### ⛰️ 4. Altitude & Relief Réel (Open-Meteo)
- Interrogation automatique de l'altitude réelle par coordonnées (API Open-Meteo DEM SRTM).
- Calcul précis du dénivelé positif ($D+$) et négatif ($D-$).
- Graphique interactif de profil altimétrique avec curseur synchronisé sur la carte en temps réel !
- Tableau détaillé des temps de passage au kilomètre (Splits).

---

## 🚀 Comment Lancer SitRun ?

L'application est conçue pour démarrer instantanément sous Windows, Linux ou macOS.

### Option 1 (Windows - Le plus simple)
Double-cliquez simplement sur :
```
start.bat
```
Le serveur local démarre et ouvre automatiquement votre navigateur sur `http://localhost:8080`.

### Option 2 (Via Python 3)
```bash
python server.py
```

### Option 3 (Via Node.js)
```bash
node server.js
```

### Option 4 (Sans serveur local)
Ouvrez directement le fichier `index.html` dans Google Chrome, Firefox, Safari ou Microsoft Edge.

---

## 📥 Comment Importer Votre Fichier sur Strava ?

1. Tracez votre parcours sur SitRun et ajustez vos paramètres (date, heure, allure).
2. Cliquez sur le bouton orange **🚀 Télécharger le Fichier GPX**.
3. Ouvrez [strava.com/upload/select](https://www.strava.com/upload/select) dans votre navigateur.
4. Glissez-déposez le fichier `.gpx` téléchargé.
5. Strava reconnaît immédiatement l'activité avec :
   - La trace GPS et la carte d'activité
   - La durée exacte, la vitesse moyenne et l'allure
   - Le profil d'altitude et le dénivelé $D+$
   - La fréquence cardiaque minute par minute
   - La cadence de foulée
   - Les splits par kilomètre
6. Donnez un titre personnalisé, validez et profitez des Kudos ! 👍

---

## 🔒 Conseils de Sécurité & Fair-play
- **Cohérence des horaires** : Veillez à ne pas importer deux sorties qui se chevauchent sur la même plage horaire (Strava refuserait la seconde).
- **Plausibilité sportive** : Restez dans des allures réalistes pour votre profil afin d'éviter tout signalement par d'autres utilisateurs.
- **Segments publics** : Évitez de rafler les records mondiaux de segments (KOM) à 60 km/h en course à pied.

---

## 🛠️ Structure du Projet

```
SitRun/
├── index.html          # Page web principale et interface utilisateur
├── css/
│   └── style.css       # Styles modernes (Sport UI, Glassmorphism, Thème sombre)
├── js/
│   ├── app.js          # Contrôleur principal et gestion des événements
│   ├── map.js          # Gestion de la carte Leaflet, waypoints et marqueurs
│   ├── routing.js      # Routage OpenStreetMap OSRM & calculs géométriques
│   ├── elevation.js    # Service d'altitude réelle Open-Meteo & D+/D-
│   ├── simulator.js    # Moteur de simulation 1 Hz, physiologie (FC, allure, GPS)
│   ├── gpx.js          # Générateur & parseur XML GPX 1.1 Garmin
│   └── chart.js        # Graphique Canvas interactif de profil altimétrique
├── server.py           # Serveur web local Python 3 avec auto-ouverture du navigateur
├── server.js           # Serveur web local Node.js
├── start.bat           # Lanceur double-clic pour Windows
└── README.md           # Documentation
```

---

*Développé pour un usage récréatif, artistique (GPS Art) et pour combler les éventuelles pertes de données de montres sportives.*
