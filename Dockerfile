# Utilise une image Python officielle avec uv pré-installé
FROM ghcr.io/astral-sh/uv:python3.12-slim

# Définit le répertoire de travail
WORKDIR /app

# Installe Node.js pour les packages MCP
RUN apt-get update && apt-get install -y \
    nodejs \
    npm \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copie les fichiers de configuration des dépendances
COPY pyproject.toml uv.lock ./

# Installe les dépendances Python avec uv
RUN uv sync --frozen

# Copie le code source
COPY main.py ./
COPY .env.example ./

# Expose le port Gradio par défaut
EXPOSE 7860

# Variables d'environnement par défaut
ENV GRADIO_SERVER_NAME=0.0.0.0
ENV GRADIO_SERVER_PORT=7860

# Commande par défaut
CMD ["uv", "run", "python", "main.py"]
