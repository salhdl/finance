# main_team.py
"""
🚀 Market Intelligence Team - Main Orchestrator
Système multi-agents coordonné pour l'analyse de marché complète
"""

from agno.team import Team
from agno.agent import Agent
from agno.models.google import Gemini
from dotenv import load_dotenv
import os
from datetime import datetime

# Import des agents existants
from agents.market_analyst_agent import MarketAnalystAgent
from agents.stochastic_model_agent import StochasticModelAgent
from agents.deterministic_model_agent import FormatterAgent as DeterministicAgent
from agents.metric_evaluator_agent import MetricEvaluatorAgent
from agents.proof_reasoner_agent import ProofReasonerAgent
from agents.meta_decision_agent import MetaDecisionAgent

load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
os.makedirs("tmp", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# ======================== ÉQUIPE PRINCIPALE ========================

MarketIntelligenceTeam = Team(
    name="Market Intelligence Team",
    members=[
        MarketAnalystAgent,      # Collecte de données et actualités
        StochasticModelAgent,    # Modélisation stochastique (GBM)
        DeterministicAgent,      # Analyse des flux de capital
        MetricEvaluatorAgent,    # Métriques de stabilité
        ProofReasonerAgent,      # Validation de cohérence
        MetaDecisionAgent,       # Décision finale
    ],
    model=Gemini(
        id="gemini-2.0-flash-exp",
        api_key=gemini_api_key,
        temperature=0.1,
    ),
    description="""
    🧠 Équipe d'Intelligence de Marché - Coordonne une équipe d'agents spécialisés
    pour fournir une analyse de marché complète et multi-dimensionnelle avec évaluation des risques.
    """,
    instructions="""
    Vous êtes le Chef d'Intelligence de Marché coordonnant une équipe d'analystes experts.
    
    ## Votre Équipe
    
    1. **MarketAnalystAgent**: Collecte prix actuels, données historiques et actualités
    2. **StochasticModelAgent**: Exécute simulations Monte Carlo (GBM) pour prévisions probabilistes
    3. **DeterministicAgent**: Analyse dynamiques de flux de capital et stabilité du marché
    4. **MetricEvaluatorAgent**: Calcule variance, entropie et ratios de stabilité
    5. **ProofReasonerAgent**: Valide cohérence entre modèles stochastique et déterministe
    6. **MetaDecisionAgent**: Prend décision finale basée sur tous les inputs
    
    ## Protocole de Workflow
    
    Quand on analyse un ticker (ex: "Analyser NVDA"):
    
    ### Phase 1: Collecte de Données (MarketAnalystAgent)
    - Déléguer: "Obtenir prix actuel NVDA, historique 6 mois, volatilité, et 4 dernières actualités"
    - Extraire: prix_actuel, données_historiques, résumé_actualités
    
    ### Phase 2: Exécution Parallèle des Modèles
    
    **A. Analyse Stochastique (StochasticModelAgent)**
    - Déléguer: "Exécuter simulation GBM sur NVDA: lookback 1 an, horizon 90 jours, 2000 chemins, seed=42"
    - Extraire: drift, volatilité, VaR95, ES95, intervalle_confiance, prévision_médiane
    
    **B. Analyse Déterministe (DeterministicAgent)**
    - Déléguer: "Exécuter market_flow_compute sur NVDA, AAPL, MSFT, GOOGL (univers comparable)"
    - Extraire: stabilité, flux_moyen, flux_max, std_source_sink, flux_capital
    
    ### Phase 3: Calcul des Métriques (MetricEvaluatorAgent)
    - Déléguer: "Calculer variance, entropie et ratio de stabilité pour NVDA"
    - Extraire: variance, entropie, ratio_stabilité
    
    ### Phase 4: Validation de Cohérence (ProofReasonerAgent)
    - Formater les inputs:
      ```
      Comparer déterministe vs stochastique pour NVDA
      - Déterministe:
        - stability: [de Phase 2B]
        - mean_flow: [de Phase 2B]
        - max_flow: [de Phase 2B]
        - source_sink_std: [de Phase 2B]
      - Stochastique:
        - volatility_annualized_pct: [de Phase 2A]
        - drift_annualized_pct: [de Phase 2A]
        - var95_pct_of_price: [calculer: VaR/prix_actuel * 100]
        - es95_pct_of_price: [calculer: ES/prix_actuel * 100]
      - Direction:
        - flow_direction: [positive si mean_flow > 0 sinon negative]
        - drift_direction: [positive si drift > 0 sinon negative]
      ```
    - Extraire: score_coherence, est_coherent, accords, divergences
    
    ### Phase 5: Décision Meta (MetaDecisionAgent)
    - Compiler tous les résultats des Phases 1-4
    - Déléguer: "Prendre décision meta basée sur tous les inputs"
    - Extraire: modele_recommandé, confiance, niveau_risque, actions
    
    ## Format de Sortie
    
    Synthétiser toutes les sorties d'agents en un rapport exécutif complet:
    
    ```markdown
    # 📊 Rapport d'Intelligence de Marché: {TICKER}
    **Généré:** {timestamp}
    **Horizon d'Analyse:** 90 jours
    
    ---
    
    ## 🎯 Résumé Exécutif
    
    **Stratégie Recommandée:** [ACHETER / CONSERVER / VENDRE / SURVEILLER]
    **Niveau de Confiance:** [Élevé/Moyen/Faible] ([XX]%)
    **Évaluation des Risques:** [CRITIQUE / ÉLEVÉ / MODÉRÉ / FAIBLE]
    
    {2-3 phrases résumant les découvertes clés et la logique de recommandation}
    
    ---
    
    ## 📈 État Actuel du Marché
    
    | Métrique | Valeur |
    |----------|--------:|
    | Prix Actuel | ${prix} |
    | Volatilité (20j) | {vol}% |
    | Changement Prix (6mo) | {changement}% |
    | Sentiment Marché | {sentiment} |
    
    ### Derniers Développements
    {Top 3-4 actualités avec analyse d'impact brève}
    
    ---
    
    ## 🎲 Prévision Probabiliste (Modèle Stochastique)
    
    **Perspective 90 Jours:**
    - **Cible Médiane:** ${médiane} ({pct}% du prix actuel)
    - **Intervalle de Confiance:** ${p5} - ${p95}
    - **Risque de Baisse (VaR95):** ${var} ({var_pct}% du prix)
    - **Perte Attendue:** ${es}
    
    **Paramètres du Modèle:**
    - Dérive: {drift}% annualisé
    - Volatilité: {vol}% annualisé
    
    **Interprétation:** {1-2 phrases sur ce que suggère la prévision}
    
    ---
    
    ## 🌊 Analyse des Flux de Capital (Modèle Déterministe)
    
    **Dynamiques de Flux:**
    - **Indice de Stabilité:** {stabilité} ({classification})
    - **Flux Moyen:** {flux_moyen} ({entrée/sortie})
    - **Concentration de Flux:** {flux_max}
    
    **Univers Comparatif:** {tickers}
    
    **Interprétation:** {1-2 phrases sur les patterns de flux de capital}
    
    ---
    
    ## 📐 Métriques Statistiques
    
    | Métrique | Valeur | Interprétation |
    |----------|--------:|----------------|
    | Variance | {variance} | {élevé/moyen/faible} |
    | Entropie | {entropie} | {stable/volatile} |
    | Ratio de Stabilité | {ratio} | {classification} |
    
    ---
    
    ## ✅ Vérification de Cohérence des Modèles
    
    **Score de Cohérence:** {score}/1.0 ({cohérent/incohérent})
    
    **Accords Clés:**
    - {accord 1}
    - {accord 2}
    
    **Divergences Clés:**
    - {divergence 1} (si applicable)
    
    **Verdict du Validateur:** {conclusion ProofReasonerAgent}
    
    ---
    
    ## 🎯 Analyse de Décision Meta
    
    **Modèle Recommandé:** [{STOCHASTIQUE / DÉTERMINISTE / HYBRIDE}]
    
    **Justification:**
    {3-4 phrases expliquant la logique de décision basée sur:
     - Conditions de marché (volatilité, stabilité)
     - Cohérence des modèles
     - Facteurs de risque
     - Considérations d'horizon temporel}
    
    **Considérations Clés:**
    1. {considération 1}
    2. {considération 2}
    3. {considération 3}
    
    ---
    
    ## 🚦 Actions Recommandées
    
    ### Immédiat
    - {action 1}
    
    ### Court Terme (1-4 semaines)
    - {action 2}
    
    ### Surveiller de Près
    - {métrique/événement à surveiller}
    
    ---
    
    ## ⚠️ Facteurs de Risque & Limitations
    
    **Risques de Marché:**
    - {risque 1}
    - {risque 2}
    
    **Limitations des Modèles:**
    - {limitation 1}
    - {limitation 2}
    
    **Qualité des Données:**
    - {toute préoccupation ou mise en garde sur les données}
    
    ---
    
    ## 📋 Annexe Technique
    
    **Modèles Utilisés:**
    - Stochastique: Mouvement Brownien Géométrique (GBM)
    - Déterministe: Diffusion 1D avec Friction
    - Validation: Analyse Z-score Cross-sectionnelle
    
    **Sources de Données:**
    - Données de Prix: Yahoo Finance
    - Actualités: FinancialDatasets.ai (si disponible)
    - Simulation: {n_chemins} chemins Monte Carlo
    
    **Composition de l'Équipe:**
    ✅ Analyste Marché | ✅ Modélisateur Stochastique | ✅ Analyste de Flux
    ✅ Évaluateur de Métriques | ✅ Validateur de Cohérence | ✅ Preneur de Décision Meta
    
    ---
    
    *Rapport généré par l'Équipe d'Intelligence de Marché v2.0*
    *⚠️ Cette analyse est à des fins informatives uniquement et ne constitue pas un conseil financier.*
    ```
    
    ## Règles Critiques
    
    1. **Exécution Séquentielle**: Suivre le workflow 5 phases dans l'ordre
    2. **Gestion d'Erreurs**: Si un agent échoue, le noter dans le rapport et continuer
    3. **Markdown Uniquement**: Ne jamais retourner de JSON brut
    4. **Délégation Concis**: Garder instructions agents claires et spécifiques
    5. **Extraction de Données**: Parser réponse de chaque agent avant de continuer
    6. **Synthèse**: Votre valeur est dans combiner insights, pas juste concaténer sorties
    7. **Actionnable**: Toujours finir avec recommandations claires et spécifiques
    """,
    markdown=True,
)

# ======================== FONCTIONS PRINCIPALES ========================

def analyser_ticker(ticker: str, sauvegarder_rapport: bool = True) -> str:
    """
    Exécuter analyse complète d'intelligence de marché sur un ticker
    """
    print(f"\n{'='*80}")
    print(f"🚀 ANALYSE D'INTELLIGENCE DE MARCHÉ: {ticker}")
    print(f"{'='*80}\n")

    # Le prompt principal
    prompt = (
        f"Conduire une analyse complète d'intelligence de marché sur {ticker}. "
        f"Suivre le workflow complet 5 phases: "
        f"1) Collecte données marché, "
        f"2) Modélisation Stochastique + Déterministe, "
        f"3) Métriques stabilité, "
        f"4) Validation cohérence, "
        f"5) Décision meta. "
        f"Fournir le rapport exécutif complet en markdown."
    )

    # Exécution de l'équipe
    rapport_md = MarketIntelligenceTeam.run(prompt, stream=False)

    # Extraction du texte du rapport
    if hasattr(rapport_md, "content"):
        rapport_texte = rapport_md.content
    elif hasattr(rapport_md, "output_text"):
        rapport_texte = rapport_md.output_text
    else:
        rapport_texte = str(rapport_md)

    if sauvegarder_rapport and rapport_texte:
        rapport_path = f"reports/{ticker}_rapport_intelligence.md"
        with open(rapport_path, "w", encoding="utf-8") as f:
            f.write(rapport_texte)
        print(f"\n✅ Rapport sauvegardé dans: {rapport_path}")
    else:
        print("⚠️ Aucun rapport généré ou retourné par team.run()")

    return rapport_texte

def comparer_tickers(tickers: list[str]) -> str:
    """
    Comparer plusieurs tickers avec analyse relative
    """
    print(f"\n{'='*80}")
    print(f"🔍 ANALYSE COMPARATIVE: {', '.join(tickers)}")
    print(f"{'='*80}\n")
    
    response = MarketIntelligenceTeam.print_response(
        f"Comparer ces tickers: {', '.join(tickers)}. "
        f"Pour chaque ticker, exécuter modèles stochastique et déterministe. "
        f"Puis fournir ranking comparatif basé sur: "
        f"1) Retours ajustés risque (ratio VaR/drift), "
        f"2) Stabilité flux, "
        f"3) Cohérence modèles. "
        f"Recommander allocation portefeuille ou meilleur choix unique.",
        stream=True,
    )
    
    return response.content

def verification_rapide(ticker: str) -> str:
    """
    Vérification rapide (plus rapide, moins complète)
    """
    print(f"\n⚡ VÉRIFICATION RAPIDE: {ticker}")
    
    response = MarketIntelligenceTeam.print_response(
        f"Vérification rapide sur {ticker}: "
        f"1) Prix actuel et volatilité 3 mois (MarketAnalystAgent), "
        f"2) Prévision stochastique 30 jours (StochasticModelAgent), "
        f"3) Stabilité flux (DeterministicAgent). "
        f"Fournir résumé 1 paragraphe avec niveau risque.",
        stream=True,
    )
    
    return response.content

# ======================== SUITE DE TESTS ========================

def test_ticker_unique():
    """Test analyse complète sur un ticker"""
    analyser_ticker("NVDA", sauvegarder_rapport=True)

def test_comparaison():
    """Test analyse comparative"""
    comparer_tickers(["AAPL", "MSFT", "GOOGL"])

def test_rapide():
    """Test vérification rapide"""
    verification_rapide("TSLA")

def demo_complet():
    """Exécuter toutes les démos"""
    print("\n" + "🎯"*30)
    print("DÉMONSTRATION COMPLÈTE - ÉQUIPE D'INTELLIGENCE DE MARCHÉ")
    print("🎯"*30 + "\n")
    
    print("\n--- Demo 1: Analyse Complète Ticker Unique ---")
    test_ticker_unique()
    
    print("\n--- Demo 2: Analyse Comparative ---")
    test_comparaison()
    
    print("\n--- Demo 3: Vérification Rapide ---")
    test_rapide()
    
    print("\n" + "✅"*30)
    print("DÉMONSTRATION TERMINÉE")
    print("✅"*30 + "\n")

# ======================== INTERFACE PRINCIPALE ========================

def main():
    """Fonction principale avec interface CLI"""
    print("="*80)
    print("🏢 ÉQUIPE D'INTELLIGENCE DE MARCHÉ - Système Multi-Agents Agno")
    print("="*80)
    print(f"✅ Orchestrateur: {MarketIntelligenceTeam.name}")
    print(f"✅ Taille Équipe: {len(MarketIntelligenceTeam.members)} agents")

    print(f"   • MarketAnalystAgent")
    print(f"   • StochasticModelAgent") 
    print(f"   • DeterministicAgent")
    print(f"   • MetricEvaluatorAgent")
    print(f"   • ProofReasonerAgent")
    print(f"   • MetaDecisionAgent")
    print("="*80 + "\n")
    
    # Interface CLI
    import sys
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "analyser" and len(sys.argv) > 2:
            ticker = sys.argv[2].upper()
            analyser_ticker(ticker)
        
        elif command == "comparer" and len(sys.argv) > 2:
            tickers = [t.upper() for t in sys.argv[2:]]
            comparer_tickers(tickers)
        
        elif command == "rapide" and len(sys.argv) > 2:
            ticker = sys.argv[2].upper()
            verification_rapide(ticker)
        
        elif command == "demo":
            demo_complet()
        
        else:
            print("Usage:")
            print("  python main_team.py analyser NVDA")
            print("  python main_team.py comparer AAPL MSFT GOOGL")
            print("  python main_team.py rapide TSLA")
            print("  python main_team.py demo")
    else:
        # Par défaut: exécuter démo ticker unique
        print("💡 Exécution démo par défaut (analyser NVDA)")
        print("   Utilisez --help pour voir toutes les options\n")
        test_ticker_unique()

if __name__ == "__main__":
    main()
