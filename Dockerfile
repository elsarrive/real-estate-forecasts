# syntax=docker/dockerfile:1
FROM python:3.10-slim

# 1) Définir le répertoire de travail
WORKDIR /app

# 2) Copier les fichiers de requirements et installer
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 3) Copier le code de votre app
COPY . .

# 4) Exposer le port Streamlit
EXPOSE 8501

# 5) Commande de démarrage
ENTRYPOINT ["streamlit", "run", "app.py", "--server.enableCORS=false", "--server.port=8501"]