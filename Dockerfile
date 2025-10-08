# Utiliser une image Python légère
FROM python:3.11-slim

# Installer les dépendances nécessaires pour Chromium
RUN apt-get update && apt-get install -y --no-install-recommends \
    chromium \
    libnss3 \
    libatk-bridge2.0-0 \
    libdrm2 \
    libxkbcommon0 \
    libgbm1 \
    libasound2 \
    libxshmfence1 \
    fonts-dejavu \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Définir l'environnement pour Playwright
ENV PLAYWRIGHT_BROWSERS_PATH=/ms-playwright
ENV PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=0
ENV CHROME_BIN=/usr/bin/chromium

# Créer le répertoire de travail
WORKDIR /app

# Copier le fichier requirements.txt
COPY requirements.txt .

# Installer les dépendances Python
RUN pip install --no-cache-dir -r requirements.txt

# Installer Chromium via Playwright
RUN playwright install chromium --with-deps

# Copier le script
COPY . .

# Commande de lancement
CMD ["python", "scraper.py"]