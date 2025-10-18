# demo_team.py
"""
Démonstration interactive de l'Équipe d'Intelligence de Marché
"""

import sys
import os
from datetime import datetime

# Ajouter le répertoire courant au path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def print_banner():
    """Afficher la bannière"""
    print("="*80)
    print("🚀 DÉMONSTRATION INTERACTIVE - ÉQUIPE D'INTELLIGENCE DE MARCHÉ")
    print("="*80)
    print("Système multi-agents coordonné pour l'analyse de marché complète")
    print("="*80)

def print_menu():
    """Afficher le menu"""
    print("\n📋 MENU PRINCIPAL")
    print("-" * 40)
    print("1. 🔍 Analyse complète d'un ticker")
    print("2. 📊 Analyse comparative de plusieurs tickers")
    print("3. ⚡ Vérification rapide")
    print("4. 🧪 Test de l'équipe")
    print("5. ⚙️ Vérifier la configuration")
    print("6. 📚 Afficher l'aide")
    print("0. 🚪 Quitter")
    print("-" * 40)

def get_user_choice():
    """Obtenir le choix de l'utilisateur"""
    while True:
        try:
            choice = input("\n🎯 Votre choix (0-6): ").strip()
            if choice in ['0', '1', '2', '3', '4', '5', '6']:
                return int(choice)
            else:
                print("❌ Choix invalide. Entrez un nombre entre 0 et 6.")
        except KeyboardInterrupt:
            print("\n\n👋 Au revoir!")
            sys.exit(0)
        except:
            print("❌ Entrée invalide. Réessayez.")

def analyze_single_ticker():
    """Analyser un ticker unique"""
    print("\n🔍 ANALYSE COMPLÈTE D'UN TICKER")
    print("-" * 40)
    
    ticker = input("📈 Entrez le symbole du ticker (ex: NVDA): ").strip().upper()
    if not ticker:
        print("❌ Ticker requis")
        return
    
    print(f"\n🚀 Analyse de {ticker} en cours...")
    print("⏳ Cela peut prendre 1-2 minutes...")
    
    try:
        from main_team import analyser_ticker
        result = analyser_ticker(ticker, sauvegarder_rapport=True)
        print(f"\n✅ Analyse terminée! Rapport sauvegardé dans reports/{ticker}_rapport_intelligence.md")
    except Exception as e:
        print(f"❌ Erreur: {e}")

def analyze_multiple_tickers():
    """Analyser plusieurs tickers"""
    print("\n📊 ANALYSE COMPARATIVE")
    print("-" * 40)
    
    tickers_input = input("📈 Entrez les tickers séparés par des virgules (ex: AAPL,MSFT,GOOGL): ").strip()
    if not tickers_input:
        print("❌ Tickers requis")
        return
    
    tickers = [t.strip().upper() for t in tickers_input.split(',')]
    print(f"\n🚀 Analyse comparative de {', '.join(tickers)} en cours...")
    print("⏳ Cela peut prendre 2-3 minutes...")
    
    try:
        from main_team import comparer_tickers
        result = comparer_tickers(tickers)
        print(f"\n✅ Analyse comparative terminée!")
    except Exception as e:
        print(f"❌ Erreur: {e}")

def quick_check():
    """Vérification rapide"""
    print("\n⚡ VÉRIFICATION RAPIDE")
    print("-" * 40)
    
    ticker = input("📈 Entrez le symbole du ticker (ex: TSLA): ").strip().upper()
    if not ticker:
        print("❌ Ticker requis")
        return
    
    print(f"\n🚀 Vérification rapide de {ticker} en cours...")
    print("⏳ Cela prend environ 30 secondes...")
    
    try:
        from main_team import verification_rapide
        result = verification_rapide(ticker)
        print(f"\n✅ Vérification terminée!")
    except Exception as e:
        print(f"❌ Erreur: {e}")

def test_team():
    """Tester l'équipe"""
    print("\n🧪 TEST DE L'ÉQUIPE")
    print("-" * 40)
    
    print("🚀 Exécution des tests en cours...")
    
    try:
        from test_team import run_all_tests
        success = run_all_tests()
        if success:
            print("\n🎉 Tous les tests sont passés!")
        else:
            print("\n⚠️ Certains tests ont échoué.")
    except Exception as e:
        print(f"❌ Erreur: {e}")

def check_configuration():
    """Vérifier la configuration"""
    print("\n⚙️ VÉRIFICATION DE LA CONFIGURATION")
    print("-" * 40)
    
    try:
        from config_team import print_configuration
        print_configuration()
    except Exception as e:
        print(f"❌ Erreur: {e}")

def show_help():
    """Afficher l'aide"""
    print("\n📚 AIDE")
    print("-" * 40)
    print("""
🚀 Équipe d'Intelligence de Marché

Cette démonstration vous permet d'utiliser un système multi-agents
pour analyser les marchés financiers.

📋 Fonctionnalités:
• Analyse complète d'un ticker (prix, volatilité, actualités, modèles)
• Analyse comparative de plusieurs tickers
• Vérification rapide (résumé court)
• Tests de l'équipe
• Vérification de la configuration

🔧 Configuration requise:
• Clé API Gemini (obligatoire)
• Clé API Mistral (optionnelle)
• Clé API FinancialDatasets (optionnelle, pour actualités)

📁 Fichiers générés:
• Rapports complets dans le dossier reports/
• Logs dans le dossier logs/
• Fichiers temporaires dans le dossier tmp/

💡 Conseils:
• Commencez par une vérification rapide
• Utilisez l'analyse complète pour des décisions importantes
• Vérifiez la configuration si vous avez des problèmes

📚 Documentation complète: README_team.md
    """)

def main():
    """Fonction principale"""
    print_banner()
    
    while True:
        print_menu()
        choice = get_user_choice()
        
        if choice == 0:
            print("\n👋 Au revoir!")
            break
        elif choice == 1:
            analyze_single_ticker()
        elif choice == 2:
            analyze_multiple_tickers()
        elif choice == 3:
            quick_check()
        elif choice == 4:
            test_team()
        elif choice == 5:
            check_configuration()
        elif choice == 6:
            show_help()
        
        if choice != 0:
            input("\n⏸️ Appuyez sur Entrée pour continuer...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Au revoir!")
        sys.exit(0)
