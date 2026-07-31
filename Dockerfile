# 1. Utiliser une image Python officielle et légère
FROM python:3.11-slim

# 2. Définir le repertoire de travail dans le conteneur 

WORKDIR /app

# Empecher python d'ecrire des fichiers .pyc et forcer l'affichage direct des logs
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 4. Copie les dépendances et les installer 
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copie le reste du code source

COPY . .

# Exposer  le port par defaut de streamlit

EXPOSE 8501

# Commande de lancement de l'application streamlit
CMD ["streamlit","run","app.py", "--server.port=8501", "--server.address=0.0.0.0"]  
