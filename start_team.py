#!/usr/bin/env python3
# start_team.py
"""
Script de démarrage rapide pour l'Équipe d'Intelligence de Marché
"""

import sys
import os
from pathlib import Path

def check_requirements():
    """Vérifier les prérequis"""
    print("🔍 Vérification des prérequis...")
    
    # Vérifier Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ requis")
        return False
    
    # Vérifier fichiers requis
    required_files = [
        "main_team.py",
        "config_team.py", 
        "agents/market_analyst_agent.py",
        "agents/stochastic_model_agent.py",
        "agents/deterministic_model_agent.py",
        "agents/metric_evaluator_agent.py",
        "agents/proof_reasoner_agent.py",
        "agents/meta_decision_agent.py"
    ]
    
    missing_files = []
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)
    
    if missing_files:
        print("❌ Fichiers manquants:")
        for file in missing_files:
            print(f"   - {file}")
        return False
    
    print("✅ Tous les fichiers requis présents")
    return True

def check_dependencies():
    """Vérifier les dépendances Python"""
    print("🔍 Vérification des dépendances...")
    
    required_packages = [
        "agno",
        "python-dotenv",
        "numpy",
        "pandas",
        "yfinance"
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace("-", "_"))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Packages manquants:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n💡 Installation:")
        print(f"   pip install {' '.join(missing_packages)}")
        return False
    
    print("✅ Toutes les dépendances installées")
    return True

def check_config():
    """Vérifier la configuration"""
    print("🔍 Vérification de la configuration...")
    
    if not Path(".env").exists():
        print("⚠️ Fichier .env manquant")
        print("💡 Copiez env_example.txt vers .env et configurez vos clés API")
        return False
    
    # Vérifier contenu .env
    with open(".env", "r") as f:
        content = f.read()
        if "your_gemini_api_key_here" in content:
            print("⚠️ Clés API non configurées dans .env")
            print("💡 Remplacez les valeurs d'exemple par vos vraies clés API")
            return False
    
    print("✅ Configuration OK")
    return True

def run_quick_test():
    """Exécuter un test rapide"""
    print("🧪 Test rapide...")
    
    try:
        from test_team import test_configuration, test_team_creation
        return test_configuration() and test_team_creation()
    except Exception as e:
        print(f"❌ Erreur test: {e}")
        return False

def main():
    """Fonction principale"""
    print("="*60)
    print("🚀 DÉMARRAGE ÉQUIPE D'INTELLIGENCE DE MARCHÉ")
    print("="*60)
    
    # Vérifications
    checks = [
        ("Prérequis", check_requirements),
        ("Dépendances", check_dependencies),
        ("Configuration", check_config),
    ]
    
    all_passed = True
    for check_name, check_func in checks:
        if not check_func():
            all_passed = False
            print(f"\n❌ {check_name} échoué")
        else:
            print(f"✅ {check_name} OK")
        print()
    
    if not all_passed:
        print("⚠️ Certaines vérifications ont échoué.")
        print("💡 Corrigez les problèmes et relancez le script.")
        return False
    
    # Test rapide
    print("🧪 Exécution test rapide...")
    if run_quick_test():
        print("✅ Test rapide réussi!")
    else:
        print("⚠️ Test rapide échoué, mais vous pouvez essayer quand même")
    
    print("\n" + "="*60)
    print("🎉 PRÊT À ANALYSER!")
    print("="*60)
    print("\n💡 Commandes disponibles:")
    print("   python main_team.py analyser NVDA")
    print("   python main_team.py comparer AAPL MSFT")
    print("   python main_team.py rapide TSLA")
    print("   python main_team.py demo")
    print("\n📚 Documentation: README_team.md")
    print("🧪 Tests: python test_team.py all")
    print("="*60)
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
