## Prérequis

- Python 3.11+
- Docker 

## Installation

1. Construire l'image Docker
```bash
docker build -t tiktok-scraper .
```

2. Lancer le conteneur
```bash
docker run -v $(pwd):/app tiktok-scraper
```

## Configuration

Dans le fichier `scraper.py`, vous pouvez modifier les paramètres suivants :

```python
TIKTOK_USERNAME = "hugodecrypte"  # Nom d'utilisateur TikTok à scraper
OUTPUT_CSV = "tiktok_videos.csv"  # Nom du fichier de sortie
MAX_VIDEOS = 20                    # Nombre maximum de vidéos à récupérer
```

## Utilisation

### Exécution avec Docker
```bash
docker run -v $(pwd):/app tiktok-scraper
```

Le script va :
1. Se connecter à TikTok
2. Récupérer les vidéos de l'utilisateur spécifié
3. Extraire les métadonnées (vues, likes, commentaires, partages)
4. Sauvegarder les données dans un fichier CSV

## Données récupérées

Le fichier CSV généré contient les colonnes suivantes :

| Colonne | Description |
|---------|-------------|
| `url` | URL complète de la vidéo TikTok |
| `description` | Description/caption de la vidéo |
| `thumbnail` | URL de la miniature |
| `views` | Nombre de vues |
| `likes` | Nombre de likes |
| `comments` | Nombre de commentaires |


## Exemple de sortie

```
PS C:\Users\lolao\OneDrive\Bureau\test_technique> docker run --rm -v ${PWD}:/app tiktok-scraper
Démarrage du scraper TikTok avec TikTokApi...

Récupération des vidéos de @hugodecrypte (limite: 20)
Récupération des vidéos en cours...
Vidéo 1: L’artiste @BILLIE EILISH répond au Oui/Non en 60 s... (2,600,000 vues)
Vidéo 2: J’ai posé une question à Donald Trump sur Vladimir... (9,800,000 vues)
Vidéo 3: 🔥 Le Oui/Non de Brad Pitt en 60 secondes, à l’occa... (8,500,000 vues)
Vidéo 4: @David Guetta me raconte comment il a appris à mix... (18,000 vues)
Vidéo 5: 👉 Depuis la démission du Premier ministre Sébastie... (37,400 vues)
Vidéo 6: 🔴 Les actus sont disponibles en intégralité sur YT... (380,700 vues)
Vidéo 7: Les actus du jour 🔴... (198,700 vues)
Vidéo 8: Attention, rien n'a été annoncé pour le moment.  C... (592,100 vues)
Vidéo 9: Le trafic aérien européen a dépassé son niveau de ... (906,000 vues)
Vidéo 10: En France, en principe un ministre quittant son po... (144,500 vues)
Vidéo 11: @David Guetta m’explique la différence entre DJ et... (37,300 vues)
Vidéo 12: 👉 Deux ans après l’att*que terr0riste du Hamas en ... (28,800 vues)
Vidéo 13: Utiliser ChatGPT lui aurait permis, selon lui, d’é... (233,200 vues)
Vidéo 14: @Yvick aka Mister V aka SeaWolf, à l’affiche de « ... (89,600 vues)
Vidéo 15: 🔴 Les actus sont disponibles en intégralité sur YT... (131,900 vues)
Vidéo 16: Les infos du 06/10 en quelques secondes ⬆️... (126,100 vues)
Vidéo 17: @David Guetta me raconte comment il a commencé à m... (76,100 vues)
Vidéo 18: Ces produits laitiers sont tous sans exception tro... (1,500,000 vues)
Vidéo 19: Les inondations et glissements de terrains de cett... (54,400 vues)
Vidéo 20: « L’IA, avant d’être un récit, est une projection ... (45,500 vues)

Limite de 20 vidéos atteinte, arrêt du scraping.

20 vidéos récupérées
20 vidéos sauvegardées dans tiktok_videos.csv
```

## Structure Docker

Le Dockerfile inclut :
- Python 3.11-slim comme base
- Chromium et ses dépendances
- Playwright pour l'automatisation du navigateur
- Toutes les dépendances Python nécessaires

## Limitations

- Le scraper respecte les limites de taux de TikTok pour éviter les blocages
- Par défaut, limite à 20 vidéos (modifiable)
- Nécessite une connexion Internet stable


## Dépendances principales

- `TikTokApi` : API Python pour TikTok
- `playwright` : Automatisation du navigateur
- `asyncio` : Gestion asynchrone

## Auteur
Marie-Grâce OKRY
