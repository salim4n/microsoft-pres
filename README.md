# 🤖 Agent IA avec Intégration Azure - Présentation Microsoft

## 📋 Description

Ce projet présente un agent IA intelligent développé avec **SmoLAgents** qui s'intègre parfaitement avec les services Azure. L'agent utilise le protocole **MCP (Model Context Protocol)** pour communiquer avec plusieurs services Azure et offre une interface utilisateur intuitive via **Gradio**.

### 🎯 Objectifs du Projet

- Démontrer l'intégration d'un agent IA avec les services Azure
- Utiliser le protocole MCP pour une communication standardisée
- Offrir une interface utilisateur conviviale pour interagir avec l'agent
- Présenter les capacités d'Azure AI Search et Azure Storage

## 🏗️ Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Interface     │    │     Agent IA     │    │   Services      │
│   Gradio UI     │◄──►│   SmoLAgents     │◄──►│     Azure       │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                │
                                ▼
                       ┌──────────────────┐
                       │  Protocole MCP   │
                       │  - Azure Search  │
                       │  - Azure Storage │
                       │  - HTTP Server   │
                       └──────────────────┘
```

## 🚀 Fonctionnalités

### 🔍 Intégrations MCP

1. **Azure AI Search** (`@ignitionai/azure-ai-search-mcp`)
   - Recherche intelligente dans vos données
   - Indexation et requêtes avancées
   - Récupération d'informations contextuelles

2. **Azure Storage** (`@ignitionai/azure-storage-mcp`)
   - Gestion des fichiers et documents
   - Stockage sécurisé dans le cloud
   - Accès aux blobs et conteneurs

3. **Serveur HTTP MCP** (Streamable)
   - Communication en temps réel
   - Intégration avec des services externes
   - Protocole de transport optimisé

### 🧠 Capacités de l'Agent

- **Planification intelligente** : L'agent planifie ses actions toutes les 3 étapes
- **Verbosité contrôlée** : Niveau de détail ajustable pour le débogage
- **Streaming en temps réel** : Réponses en continu pour une meilleure expérience
- **Gestion d'erreurs robuste** : Récupération automatique des outils et prompts

## 📦 Installation

### 🐳 Option 1 : Installation avec Docker (Recommandée)

**Idéal pour les utilisateurs qui ne connaissent pas Python !**

#### Prérequis
- **Docker** et **Docker Compose** installés
- **Compte Azure** avec les services activés
- **Clé API OpenAI**

#### Installation Rapide

```bash
# 1. Cloner le projet
git clone <url-du-repo>
cd microsoft-pres

# 2. Configurer les variables d'environnement
cp .env.example .env
# Éditez le fichier .env avec vos clés (voir section ci-dessous)

# 3. Lancer avec Docker Compose
docker-compose up --build
```

L'application sera accessible sur `http://localhost:7860` ! 🚀

#### Commandes Docker Utiles

```bash
# Lancer en arrière-plan
docker-compose up -d

# Voir les logs
docker-compose logs -f

# Arrêter l'application
docker-compose down

# Reconstruire l'image
docker-compose build --no-cache
```

### 🐍 Option 2 : Installation Python Native

#### Prérequis

- **Python 3.12+** (géré par `uv`)
- **Node.js** (pour les packages MCP)
- **Compte Azure** avec les services activés
- **Clé API OpenAI**

#### 1. Cloner le Projet

```bash
git clone <url-du-repo>
cd microsoft-pres
```

#### 2. Configuration de l'Environnement

```bash
# Installer uv si ce n'est pas déjà fait
curl -LsSf https://astral.sh/uv/install.sh | sh

# Installer les dépendances Python
uv sync
```

#### 3. Installation des Packages MCP

Les packages MCP sont installés automatiquement via `npx` lors du premier lancement.

### 🔑 Configuration des Variables d'Environnement

**Pour les deux options (Docker et Python), vous devez configurer vos clés :**

Copiez le fichier d'exemple et remplissez vos clés :

```bash
cp .env.example .env
```

Éditez le fichier `.env` avec vos informations :

```env
# Clé API OpenAI (obligatoire)
OPENAI_API_KEY=sk-your-openai-api-key

# Configuration Azure Search (obligatoire)
AZURE_SEARCH_ENDPOINT=https://your-search-service.search.windows.net
AZURE_SEARCH_API_KEY=your-azure-search-admin-key

# Configuration Azure Storage (obligatoire)
AZURE_STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=...;AccountKey=...;EndpointSuffix=core.windows.net"
AZURE_STORAGE_ACCOUNT_NAME=your-storage-account-name
```

## 🎮 Utilisation

### 🐳 Avec Docker (Simple)

```bash
# Lancer l'application
docker-compose up

# Ou en arrière-plan
docker-compose up -d
```

### 🐍 Avec Python (Traditionnel)

```bash
# Activer l'environnement virtuel
source .venv/bin/activate  # ou `uv shell`

# Lancer l'agent
python main.py
```

### Interface Gradio

1. L'application se lance automatiquement dans votre navigateur
2. Une interface de chat s'ouvre à l'adresse `http://localhost:7860`
3. Vous pouvez maintenant interagir avec l'agent IA

### Exemples d'Interactions

```
🧑 Utilisateur : "Recherche des documents sur l'intelligence artificielle"
🤖 Agent : [Utilise Azure AI Search pour trouver des documents pertinents]

🧑 Utilisateur : "Sauvegarde ce fichier dans Azure Storage"
🤖 Agent : [Utilise Azure Storage pour stocker le fichier]

🧑 Utilisateur : "Analyse les données de ce conteneur"
🤖 Agent : [Combine Azure Storage et AI Search pour analyser]
```

## 🔧 Configuration Avancée

### Personnalisation de l'Agent

Dans `main.py`, vous pouvez modifier :

```python
agent = CodeAgent(
    tools=mcp_tools,
    model=OpenAIServerModel(
        model_id="gpt-4.1-mini",  # Changez le modèle
        api_key=os.getenv("OPENAI_API_KEY")
    ),
    verbosity_level=1,      # 0-2 : niveau de détail
    planning_interval=3,    # Fréquence de planification
    stream_outputs=True,    # Streaming des réponses
)
```

### Ajout de Nouveaux Services MCP

Pour ajouter un nouveau service MCP :

```python
# Configuration du nouveau service
new_service_config = StdioServerParameters(
    command="npx",
    args=["-y", "@votre/package-mcp"],
    env={"API_KEY": os.getenv("VOTRE_API_KEY")},
)

# Intégration dans la boucle principale
try:
    new_mcp_client = MCPClient(new_service_config)
    new_tools = new_mcp_client.get_tools()
    all_mcp_tools.extend(new_tools)
except Exception as e:
    print(f"Erreur nouveau service: {e}")
```

## 🛠️ Développement

### Structure du Projet

```
microsoft-pres/
├── main.py              # Point d'entrée principal
├── pyproject.toml       # Configuration des dépendances
├── .env.example         # Template des variables d'environnement
├── .env                 # Variables d'environnement (non versionné)
├── .python-version      # Version Python requise
├── uv.lock             # Lock file des dépendances
├── Dockerfile          # Configuration Docker
├── docker-compose.yml  # Orchestration Docker
├── .dockerignore       # Fichiers ignorés par Docker
└── README.md           # Cette documentation
```

### Tests et Débogage

#### 🐳 Débogage avec Docker

```bash
# Voir les logs en temps réel
docker-compose logs -f

# Accéder au conteneur pour déboguer
docker-compose exec microsoft-pres bash

# Vérifier les variables d'environnement
docker-compose exec microsoft-pres env | grep AZURE

# Redémarrer uniquement le service
docker-compose restart microsoft-pres
```

#### 🐍 Débogage Python

Pour déboguer l'application :

1. **Augmentez la verbosité** : `verbosity_level=2`
2. **Vérifiez les logs** : Les erreurs MCP sont affichées dans la console
3. **Testez les connexions** : Vérifiez vos clés API Azure et OpenAI

### Contribution

1. Fork le projet
2. Créez une branche feature (`git checkout -b feature/nouvelle-fonctionnalite`)
3. Committez vos changements (`git commit -am 'Ajout nouvelle fonctionnalité'`)
4. Push vers la branche (`git push origin feature/nouvelle-fonctionnalite`)
5. Créez une Pull Request

## 🔍 Dépannage

### Problèmes Courants

#### 🐳 Problèmes Docker

##### ❌ Port déjà utilisé

```
Error: bind: address already in use
```

**Solution** : Changez le port dans `docker-compose.yml` ou arrêtez le service qui utilise le port 7860.

##### ❌ Variables d'environnement manquantes

```
KeyError: 'OPENAI_API_KEY'
```

**Solution** : Vérifiez que votre fichier `.env` est bien configuré et présent.

##### ❌ Problème de construction Docker

```
failed to solve: process "/bin/sh -c uv sync --frozen" did not complete successfully
```

**Solution** : Reconstruisez l'image sans cache : `docker-compose build --no-cache`

#### 🐍 Problèmes Python

##### ❌ Erreur de Connexion Azure

```
Erreur Azure AI Search: [SSL: CERTIFICATE_VERIFY_FAILED]
```

**Solution** : Vérifiez votre endpoint Azure et votre clé API.

##### ❌ Packages MCP Non Trouvés

```
Erreur serveur HTTP MCP: Command 'npx' not found
```

**Solution** : Installez Node.js et npm.

##### ❌ Modèle OpenAI Indisponible

```
Error: Model 'gpt-4.1-mini' not found
```

**Solution** : Vérifiez votre clé API OpenAI et le nom du modèle.

### Logs de Débogage

Le programme affiche des informations détaillées :

```
Outils Azure AI Search récupérés: ['search', 'index', 'query']
Outils Azure Storage récupérés: ['upload', 'download', 'list']
Outils HTTP MCP récupérés: ['http_request', 'webhook']

=== RÉSUMÉ ===
Total outils MCP récupérés: 6
Total prompts MCP récupérés: 0
```

## 📚 Ressources

- [Documentation SmoLAgents](https://github.com/huggingface/smolagents)
- [Protocole MCP](https://modelcontextprotocol.io/)
- [Azure AI Search](https://docs.microsoft.com/azure/search/)
- [Azure Storage](https://docs.microsoft.com/azure/storage/)
- [Gradio Documentation](https://gradio.app/docs/)

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 👥 Auteurs

- **Salim Laimeche** 

## 🙏 Remerciements

- Équipe HuggingFace pour SmoLAgents
- Microsoft Azure pour les services cloud
- Communauté MCP pour le protocole standardisé

---

**💡 Conseil** : Ce projet est parfait pour démontrer les capacités d'intégration d'IA avec les services Azure dans un contexte professionnel ou éducatif.