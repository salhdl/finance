# config_team.py
"""
Configuration pour l'équipe d'intelligence de marché
"""

import os
from dotenv import load_dotenv

load_dotenv()

# Configuration des clés API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
FINANCIAL_DATASETS_KEY = os.getenv("FINANCIAL_DATASETS_API_KEY")

# Configuration des dossiers
TMP_DIR = "tmp"
REPORTS_DIR = "reports"
DOCUMENTS_DIR = "documents/market_data"

# Créer les dossiers nécessaires
os.makedirs(TMP_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)
os.makedirs(DOCUMENTS_DIR, exist_ok=True)

# Configuration des modèles
DEFAULT_MODEL = "gemini-2.0-flash-exp"
TEMPERATURE = 0.1
MAX_OUTPUT_TOKENS = 2048

# Configuration des simulations
DEFAULT_LOOKBACK_PERIOD = "1y"
DEFAULT_FORECAST_HORIZON = 90  # jours
DEFAULT_SIMULATION_PATHS = 2000
DEFAULT_RANDOM_SEED = 42

# Configuration des métriques
DEFAULT_SIGNAL_WINDOW = 20  # jours pour calcul volatilité
DEFAULT_DIFFUSION_DT = 0.1
DEFAULT_FRICTION = 0.05
DEFAULT_ITERATIONS = 200

# Tickers par défaut pour analyse comparative
DEFAULT_TICKERS = ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA"]

# Seuils de classification
VOLATILITY_THRESHOLDS = {
    "LOW": 25,
    "MODERATE": 40,
    "HIGH": 50
}

STABILITY_THRESHOLDS = {
    "VERY_STABLE": 0.8,
    "STABLE": 0.6,
    "UNSTABLE": 0.4
}

RISK_THRESHOLDS = {
    "LOW": 10,      # VaR % du prix
    "MODERATE": 15,
    "HIGH": 20,
    "CRITICAL": 25
}

# Messages d'erreur
ERROR_MESSAGES = {
    "NO_API_KEY": "Aucune clé API configurée. Définissez GEMINI_API_KEY ou MISTRAL_API_KEY dans .env",
    "AGENT_FAILED": "Agent a échoué: {agent_name}",
    "DATA_FETCH_FAILED": "Échec récupération données pour {ticker}",
    "SIMULATION_FAILED": "Échec simulation pour {ticker}",
    "ANALYSIS_INCOMPLETE": "Analyse incomplète - certains agents ont échoué"
}

# Configuration du logging
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

def check_configuration():
    """Vérifier que la configuration est correcte"""
    issues = []
    
    if not GEMINI_API_KEY and not MISTRAL_API_KEY:
        issues.append("Aucune clé API LLM configurée")
    
    if not os.path.exists(".env"):
        issues.append("Fichier .env manquant")
    
    return issues

def print_configuration():
    """Afficher la configuration actuelle"""
    print("="*60)
    print("CONFIGURATION ÉQUIPE D'INTELLIGENCE DE MARCHÉ")
    print("="*60)
    print(f"✅ Modèle par défaut: {DEFAULT_MODEL}")
    print(f"✅ Température: {TEMPERATURE}")
    print(f"✅ Clé Gemini: {'✓' if GEMINI_API_KEY else '✗'}")
    print(f"✅ Clé Mistral: {'✓' if MISTRAL_API_KEY else '✗'}")
    print(f"✅ Clé FinancialDatasets: {'✓' if FINANCIAL_DATASETS_KEY else '✗'}")
    print(f"✅ Dossier temporaire: {TMP_DIR}")
    print(f"✅ Dossier rapports: {REPORTS_DIR}")
    print(f"✅ Horizon prévision: {DEFAULT_FORECAST_HORIZON} jours")
    print(f"✅ Chemins simulation: {DEFAULT_SIMULATION_PATHS}")
    print("="*60)
    
    issues = check_configuration()
    if issues:
        print("\n⚠️ PROBLÈMES DE CONFIGURATION:")
        for issue in issues:
            print(f"   - {issue}")
        print("\n💡 Solutions:")
        print("   1. Créer fichier .env avec vos clés API")
        print("   2. Exemple .env:")
        print("      GEMINI_API_KEY=your_key_here")
        print("      MISTRAL_API_KEY=your_key_here")
        print("      FINANCIAL_DATASETS_API_KEY=your_key_here")
    else:
        print("\n✅ Configuration OK - Prêt à analyser!")

if __name__ == "__main__":
    print_configuration()
