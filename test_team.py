# test_team.py
"""
Script de test pour l'équipe d'intelligence de marché
"""

import sys
import os
from datetime import datetime

# Ajouter le répertoire courant au path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config_team import print_configuration, check_configuration
from main_team import (
    MarketIntelligenceTeam,
    analyser_ticker,
    comparer_tickers,
    verification_rapide
)

def test_configuration():
    """Test de la configuration"""
    print("🔧 Test de Configuration")
    print("-" * 40)
    
    issues = check_configuration()
    if issues:
        print("❌ Problèmes de configuration détectés:")
        for issue in issues:
            print(f"   - {issue}")
        return False
    else:
        print("✅ Configuration OK")
        return True

def test_team_creation():
    """Test de création de l'équipe"""
    print("\n🏢 Test de Création d'Équipe")
    print("-" * 40)
    
    try:
        print(f"✅ Équipe créée: {MarketIntelligenceTeam.name}")
        print(f"✅ Nombre d'agents: {len(MarketIntelligenceTeam.members)}")
        print("✅ Agents chargés:")
        for i, agent in enumerate(MarketIntelligenceTeam.members, 1):
            print(f"   {i}. {agent.name}")
        return True
    except Exception as e:
        print(f"❌ Erreur création équipe: {e}")
        return False

def test_simple_analysis():
    """Test d'analyse simple"""
    print("\n📊 Test d'Analyse Simple")
    print("-" * 40)
    
    try:
        print("Test avec AAPL...")
        response = MarketIntelligenceTeam.run(
            "Analyse rapide AAPL: prix actuel et volatilité 20 jours. Format markdown simple.",
            stream=False
        )
        
        if response:
            print("✅ Analyse simple réussie")
            print(f"✅ Réponse reçue: {len(str(response))} caractères")
            return True
        else:
            print("❌ Aucune réponse reçue")
            return False
            
    except Exception as e:
        print(f"❌ Erreur analyse simple: {e}")
        return False

def test_quick_check():
    """Test de vérification rapide"""
    print("\n⚡ Test Vérification Rapide")
    print("-" * 40)
    
    try:
        print("Test vérification rapide MSFT...")
        result = verification_rapide("MSFT")
        
        if result:
            print("✅ Vérification rapide réussie")
            return True
        else:
            print("❌ Vérification rapide échouée")
            return False
            
    except Exception as e:
        print(f"❌ Erreur vérification rapide: {e}")
        return False

def test_comparison():
    """Test d'analyse comparative"""
    print("\n🔍 Test Analyse Comparative")
    print("-" * 40)
    
    try:
        print("Test comparaison AAPL vs MSFT...")
        result = comparer_tickers(["AAPL", "MSFT"])
        
        if result:
            print("✅ Analyse comparative réussie")
            return True
        else:
            print("❌ Analyse comparative échouée")
            return False
            
    except Exception as e:
        print(f"❌ Erreur analyse comparative: {e}")
        return False

def run_all_tests():
    """Exécuter tous les tests"""
    print("="*60)
    print("🧪 SUITE DE TESTS - ÉQUIPE D'INTELLIGENCE DE MARCHÉ")
    print("="*60)
    print(f"⏰ Début: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)
    
    tests = [
        ("Configuration", test_configuration),
        ("Création Équipe", test_team_creation),
        ("Analyse Simple", test_simple_analysis),
        ("Vérification Rapide", test_quick_check),
        ("Analyse Comparative", test_comparison),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Erreur inattendue dans {test_name}: {e}")
            results.append((test_name, False))
    
    # Résumé des résultats
    print("\n" + "="*60)
    print("📋 RÉSUMÉ DES TESTS")
    print("="*60)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
        if result:
            passed += 1
    
    print("-" * 60)
    print(f"Résultat: {passed}/{total} tests réussis ({passed/total*100:.1f}%)")
    
    if passed == total:
        print("🎉 Tous les tests sont passés! L'équipe est prête.")
    else:
        print("⚠️ Certains tests ont échoué. Vérifiez la configuration.")
    
    print("="*60)
    print(f"⏰ Fin: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)
    
    return passed == total

def main():
    """Fonction principale"""
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "config":
            print_configuration()
        elif command == "team":
            test_team_creation()
        elif command == "simple":
            test_simple_analysis()
        elif command == "quick":
            test_quick_check()
        elif command == "compare":
            test_comparison()
        elif command == "all":
            run_all_tests()
        else:
            print("Usage:")
            print("  python test_team.py config    - Vérifier configuration")
            print("  python test_team.py team      - Test création équipe")
            print("  python test_team.py simple    - Test analyse simple")
            print("  python test_team.py quick     - Test vérification rapide")
            print("  python test_team.py compare   - Test analyse comparative")
            print("  python test_team.py all       - Tous les tests")
    else:
        # Par défaut: exécuter tous les tests
        run_all_tests()

if __name__ == "__main__":
    main()
