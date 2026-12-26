# Météo Vidrieux

Site de la station météo de Vidrieux, à Lézigneux (Loire), 486 m d'altitude : https://meteo-vidrieux.github.io/

- `index.html` : le site complet, une seule page, sans dépendance.
- `manifest.webmanifest`, `icones/` et `sw.js` : installation comme une application et affichage hors connexion.
- Branche `donnees` : les mesures, envoyées par Home Assistant.
  - `actuel.json` : dernières valeurs et relevés de 5 minutes sur 24 heures, toutes les 15 minutes.
  - `j-AAAA.json` : une ligne par jour. `h-AAAA-MM.json` : une ligne par heure.
- Prévisions : [Open-Meteo](https://open-meteo.com/) (CC BY 4.0).
- Astuce : ajouter `#decor` à l'adresse pour essayer les saisons, l'heure et les fêtes.

Matériel : Ecowitt WS69 et passerelle GW1200. Mesures indicatives : en cas de vigilance, suivre les consignes de Météo-France.

Créé par F. Rossigneux × Claude
