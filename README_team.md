# 🚀 Équipe d'Intelligence de Marché

Système multi-agents coordonné pour l'analyse de marché complète utilisant Agno.

## 🧠 Composition de l'Équipe

L'équipe comprend 6 agents spécialisés :

1. **MarketAnalystAgent** - Collecte de données et actualités
2. **StochasticModelAgent** - Modélisation stochastique (GBM)
3. **DeterministicAgent** - Analyse des flux de capital
4. **MetricEvaluatorAgent** - Métriques de stabilité
5. **ProofReasonerAgent** - Validation de cohérence
6. **MetaDecisionAgent** - Décision finale

## 🚀 Installation et Configuration

### 1. Prérequis
```bash
pip install agno python-dotenv
```

### 2. Configuration des clés API
Créez un fichier `.env` :
```env
GEMINI_API_KEY=your_gemini_key_here
MISTRAL_API_KEY=your_mistral_key_here
FINANCIAL_DATASETS_API_KEY=your_financial_datasets_key_here
```

### 3. Vérifier la configuration
```bash
python config_team.py
```

## 📊 Utilisation

### Analyse complète d'un ticker
```bash
python main_team.py analyser NVDA
```

### Analyse comparative
```bash
python main_team.py comparer AAPL MSFT GOOGL
```

### Vérification rapide
```bash
python main_team.py rapide TSLA
```

### Démonstration complète
```bash
python main_team.py demo
```

## 🔧 Utilisation en Python

```python
from main_team import analyser_ticker, comparer_tickers, verification_rapide

# Analyse complète
rapport = analyser_ticker("NVDA", sauvegarder_rapport=True)

# Comparaison
comparaison = comparer_tickers(["AAPL", "MSFT", "GOOGL"])

# Vérification rapide
status = verification_rapide("TSLA")
```

## 📈 Workflow d'Analyse

1. **Collecte de Données** - Prix actuels, historique, actualités
2. **Modélisation Stochastique** - Simulation Monte Carlo (GBM)
3. **Modélisation Déterministe** - Analyse des flux de capital
4. **Calcul des Métriques** - Variance, entropie, stabilité
5. **Validation de Cohérence** - Vérification entre modèles
6. **Décision Meta** - Recommandation finale

## 📋 Format de Rapport

Le système génère des rapports markdown complets incluant :

- Résumé exécutif avec recommandation
- État actuel du marché
- Prévisions probabilistes
- Analyse des flux de capital
- Métriques statistiques
- Vérification de cohérence
- Décision meta
- Actions recommandées
- Facteurs de risque

## ⚙️ Configuration Avancée

Modifiez `config_team.py` pour ajuster :

- Périodes de lookback
- Horizons de prévision
- Nombre de chemins de simulation
- Seuils de classification
- Paramètres de diffusion

## 🐛 Dépannage

### Problèmes courants

1. **Erreur de clé API** : Vérifiez votre fichier `.env`
2. **Agent échoue** : Vérifiez la connectivité internet
3. **Données manquantes** : Certains tickers peuvent avoir des données limitées

### Logs
Les logs sont sauvegardés dans le dossier `logs/`

## 📁 Structure des Fichiers

```
finance/
├── main_team.py              # Orchestrateur principal
├── config_team.py            # Configuration
├── agents/                   # Agents spécialisés
│   ├── market_analyst_agent.py
│   ├── stochastic_model_agent.py
│   ├── deterministic_model_agent.py
│   ├── metric_evaluator_agent.py
│   ├── proof_reasoner_agent.py
│   └── meta_decision_agent.py
├── reports/                  # Rapports générés
├── tmp/                      # Fichiers temporaires
└── documents/market_data/    # Données de marché
```

## 🤝 Contribution

Pour ajouter de nouveaux agents :

1. Créez le fichier dans `agents/`
2. Importez l'agent dans `main_team.py`
3. Ajoutez l'agent à la liste `members` de `MarketIntelligenceTeam`
4. Mettez à jour les instructions de workflow

## ⚠️ Avertissement

Cette analyse est à des fins informatives uniquement et ne constitue pas un conseil financier. Toujours faire ses propres recherches avant d'investir.
