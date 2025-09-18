from smolagents import CodeAgent, GradioUI, OpenAIServerModel
from smolagents.mcp_client import MCPClient
import os
from dotenv import load_dotenv

load_dotenv()

from mcp import StdioServerParameters

azure_ai_search_config = StdioServerParameters(
    command="npx",
    args=["-y", "@ignitionai/azure-ai-search-mcp"],
    env={
        "AZURE_SEARCH_ENDPOINT": os.getenv("AZURE_SEARCH_ENDPOINT"), 
        "AZURE_SEARCH_API_KEY": os.getenv("AZURE_SEARCH_API_KEY")
    },
)

azure_storage_config = StdioServerParameters(
    command="npx",
    args=["-y", "@ignitionai/azure-storage-mcp"],
    env={
        "AZURE_STORAGE_CONNECTION_STRING": os.getenv("AZURE_STORAGE_CONNECTION_STRING"),
        "AZURE_STORAGE_ACCOUNT_NAME": os.getenv("AZURE_STORAGE_ACCOUNT_NAME")
    },
)

# Configuration MCP pour serveur HTTP streamable
http_mcp_config = {
    "url": "https://first-next-mcp.vercel.app/api/mcp",
    "transport": "streamable-http"
}

# Récupération des outils MCP (plusieurs serveurs)
all_mcp_tools = []

# Recuperation des prompts MCP
all_mcp_prompts = []

# Serveur Azure AI Search
try:
    azure_mcp_client = MCPClient(azure_ai_search_config)
    azure_tools = azure_mcp_client.get_tools()
    all_mcp_tools.extend(azure_tools)
    print(f"Outils Azure AI Search récupérés: {[tool.name for tool in azure_tools]}")
    
    # Récupération des prompts Azure AI Search
    try:
        # Essayer différentes méthodes pour récupérer les prompts
        if hasattr(azure_mcp_client, 'get_prompts'):
            azure_prompts = azure_mcp_client.get_prompts()
            all_mcp_prompts.extend(azure_prompts)
            print(f"Prompts Azure AI Search récupérés: {[prompt.name for prompt in azure_prompts]}")
        elif hasattr(azure_mcp_client._adapter, 'list_prompts'):
            azure_prompts = azure_mcp_client._adapter.list_prompts()
            all_mcp_prompts.extend(azure_prompts)
            print(f"Prompts Azure AI Search récupérés: {[prompt.name for prompt in azure_prompts]}")
        else:
            print("Aucune méthode de récupération de prompts trouvée pour Azure AI Search")
    except Exception as prompt_error:
        print(f"Erreur lors de la récupération des prompts Azure AI Search: {prompt_error}")
except Exception as e:
    print(f"Erreur Azure AI Search: {e}")

# Serveur Azure Storage
try:
    azure_storage_mcp_client = MCPClient(azure_storage_config)
    azure_storage_tools = azure_storage_mcp_client.get_tools()
    all_mcp_tools.extend(azure_storage_tools)
    print(f"Outils Azure Storage récupérés: {[tool.name for tool in azure_storage_tools]}")
    
    # Récupération des prompts Azure Storage
    try:
        if hasattr(azure_storage_mcp_client, 'get_prompts'):
            azure_storage_prompts = azure_storage_mcp_client.get_prompts()
            all_mcp_prompts.extend(azure_storage_prompts)
            print(f"Prompts Azure Storage récupérés: {[prompt.name for prompt in azure_storage_prompts]}")
        elif hasattr(azure_storage_mcp_client._adapter, 'list_prompts'):
            azure_storage_prompts = azure_storage_mcp_client._adapter.list_prompts()
            all_mcp_prompts.extend(azure_storage_prompts)
            print(f"Prompts Azure Storage récupérés: {[prompt.name for prompt in azure_storage_prompts]}")
        else:
            print("Aucune méthode de récupération de prompts trouvée pour Azure Storage")
    except Exception as prompt_error:
        print(f"Erreur lors de la récupération des prompts Azure Storage: {prompt_error}")
except Exception as e:
    print(f"Erreur Azure Storage: {e}")

# Serveur HTTP streamable
try:
    http_mcp_client = MCPClient(http_mcp_config)
    http_tools = http_mcp_client.get_tools()
    all_mcp_tools.extend(http_tools)
    print(f"Outils HTTP MCP récupérés: {[tool.name for tool in http_tools]}")
    
    # Récupération des prompts HTTP MCP (fit-mcp)
    try:
        # Essayer plusieurs méthodes pour accéder aux prompts
        print("Inspection des méthodes disponibles sur http_mcp_client:")
        print(f"Attributs du client: {[attr for attr in dir(http_mcp_client) if not attr.startswith('_')]}")
        
        if hasattr(http_mcp_client, 'get_prompts'):
            http_prompts = http_mcp_client.get_prompts()
            all_mcp_prompts.extend(http_prompts)
            print(f"Prompts HTTP MCP récupérés: {[prompt.name for prompt in http_prompts]}")
        elif hasattr(http_mcp_client._adapter, 'list_prompts'):
            http_prompts = http_mcp_client._adapter.list_prompts()
            all_mcp_prompts.extend(http_prompts)
            print(f"Prompts HTTP MCP récupérés: {[prompt.name for prompt in http_prompts]}")
        elif hasattr(http_mcp_client._adapter, 'get_prompts'):
            http_prompts = http_mcp_client._adapter.get_prompts()
            all_mcp_prompts.extend(http_prompts)
            print(f"Prompts HTTP MCP récupérés: {[prompt.name for prompt in http_prompts]}")
        else:
            # Essayer d'accéder directement à l'adaptateur
            print("Inspection de l'adaptateur:")
            if hasattr(http_mcp_client, '_adapter'):
                adapter = http_mcp_client._adapter
                print(f"Attributs de l'adaptateur: {[attr for attr in dir(adapter) if not attr.startswith('_')]}")
                
                # Essayer d'accéder aux prompts via les sessions
                if hasattr(adapter, 'sessions') and adapter.sessions:
                    print(f"Sessions disponibles: {len(adapter.sessions)}")
                    # Les sessions sont une liste, pas un dictionnaire
                    for i, session in enumerate(adapter.sessions):
                        print(f"Session {i}: {[attr for attr in dir(session) if not attr.startswith('_')]}")
                        
                        # Essayer d'accéder aux prompts via la session
                        if hasattr(session, 'list_prompts'):
                            print("✅ Session MCP avec list_prompts détectée")
                            # Note: Les prompts du serveur fit-mcp sont disponibles mais l'appel asynchrone
                            # cause des blocages dans l'environnement actuel. Une implémentation future
                            # pourrait utiliser une approche différente pour les récupérer.
                            break
            
            print("Aucune méthode de récupération de prompts trouvée pour HTTP MCP")
    except Exception as prompt_error:
        print(f"Erreur lors de la récupération des prompts HTTP MCP: {prompt_error}")
        import traceback
        traceback.print_exc()
except Exception as e:
    print(f"Erreur serveur HTTP MCP: {e}")

mcp_tools = all_mcp_tools

# Affichage du résumé des prompts récupérés
print(f"\n=== RÉSUMÉ ===")
print(f"Total outils MCP récupérés: {len(all_mcp_tools)}")
print(f"Total prompts MCP récupérés: {len(all_mcp_prompts)}")
if all_mcp_prompts:
    print(f"Noms des prompts: {[prompt.name if hasattr(prompt, 'name') else str(prompt) for prompt in all_mcp_prompts]}")

agent = CodeAgent(
    tools=mcp_tools,
    model=OpenAIServerModel(model_id="gpt-4.1-mini", api_key=os.getenv("OPENAI_API_KEY")),
    verbosity_level=1,
    planning_interval=3,
    step_callbacks=[],
    stream_outputs=True,
)

GradioUI(agent).launch()