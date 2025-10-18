# app.py - Market Analysis Multi-Agent System
"""
🎯 Application web complète pour l'analyse de marché multi-agents
Orchestration de 5 agents spécialisés avec interface moderne
"""

import streamlit as st
import json
import time
from datetime import datetime
from pathlib import Path
import sys

# Configuration de la page
st.set_page_config(
    page_title="Market AI - Multi-Agent Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé pour un design moderne
st.markdown("""
<style>
    /* Theme principal */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Cards */
    .stCard {
        background: white;
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-bottom: 20px;
    }
    
    /* Headers */
    h1 {
        color: #1e3a8a;
        font-weight: 800;
        text-align: center;
        padding: 20px 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    h2 {
        color: #3b82f6;
        border-bottom: 3px solid #60a5fa;
        padding-bottom: 10px;
        margin-top: 30px;
    }
    
    h3 {
        color: #6366f1;
        margin-top: 20px;
    }
    
    /* Metrics */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        padding: 15px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .metric-value {
        font-size: 2em;
        font-weight: bold;
        margin: 10px 0;
    }
    
    .metric-label {
        font-size: 0.9em;
        opacity: 0.9;
    }
    
    /* Status badges */
    .status-running {
        background: #fbbf24;
        color: #92400e;
        padding: 5px 15px;
        border-radius: 20px;
        font-weight: bold;
        display: inline-block;
    }
    
    .status-complete {
        background: #34d399;
        color: #065f46;
        padding: 5px 15px;
        border-radius: 20px;
        font-weight: bold;
        display: inline-block;
    }
    
    .status-error {
        background: #f87171;
        color: #7f1d1d;
        padding: 5px 15px;
        border-radius: 20px;
        font-weight: bold;
        display: inline-block;
    }
    
    /* Progress bars */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 15px 30px;
        font-weight: bold;
        font-size: 1.1em;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 8px rgba(0, 0, 0, 0.15);
    }
    
    /* Sidebar */
    .css-1d391kg {
        background: #f8fafc;
    }
    
    /* Tables */
    table {
        border-collapse: separate;
        border-spacing: 0;
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    th {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: bold;
        padding: 12px;
    }
    
    td {
        padding: 10px;
        border-bottom: 1px solid #e5e7eb;
    }
    
    /* Agent cards */
    .agent-card {
        background: white;
        border-left: 4px solid #667eea;
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    }
    
    .agent-name {
        font-weight: bold;
        color: #1e3a8a;
        font-size: 1.1em;
        margin-bottom: 5px;
    }
    
    .agent-status {
        font-size: 0.9em;
        color: #6b7280;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================================
# MOCK DATA & SIMULATED AGENT RESPONSES
# ============================================================================

def get_mock_market_analyst_response(ticker):
    """Simule la réponse du MarketAnalystAgent"""
    return f"""# {ticker} — Market Snapshot

**Latest price:** $178.50 (2025-10-14 16:00 ET)  
**Trend (6mo):** up 23.4%  
**Highlights:** • volatility: 28.5% • mean return: +0.18% • strong momentum

| Metric | Value |
|--------|------:|
| Current Price | $178.50 |
| Price Change (6mo) | +23.4% |
| Mean Daily Return | +0.18% |
| Volatility (20D, annualized) | 28.5% |

## Analysis
The stock has shown strong upward momentum over the past 6 months with moderate volatility. 
The consistent positive daily returns suggest sustained buying interest. Current volatility 
levels indicate normal market conditions with manageable risk.

## Latest News
- **Apple Announces New AI Features** — Reuters — *Positive catalyst for tech sector growth*
- **Strong Q3 Earnings Beat Expectations** — Bloomberg — *Revenue up 12% YoY, driving confidence*
- **Supply Chain Improvements Noted** — CNBC — *Production efficiency gains support margins*
- **Analyst Upgrades to Buy Rating** — Morgan Stanley — *Price target raised to $195*
"""


def get_mock_stochastic_response(ticker):
    """Simule la réponse du StochasticModelAgent"""
    return f"""# {ticker} — Stochastic Forecast (GBM)

**Parameters:**
- Lookback Period: 1 year
- Forecast Horizon: 90 days
- Number of Paths: 2000
- Current Price: $178.50

**Estimated Parameters:**
- Annualized Drift (μ): 15.2%
- Annualized Volatility (σ): 28.5%

## Simulation Results

| Metric | Value |
|--------|------:|
| Current Price | $178.50 |
| Median @ Horizon | $191.30 |
| 5th Percentile | $152.80 |
| 95th Percentile | $234.60 |
| 95% Confidence Interval | $152.80 - $234.60 |
| VaR (95%) | $25.70 |
| ES (95%) | $34.20 |

## Key Insights

- The historical volatility of 28.5% suggests moderate uncertainty with manageable risk
- The drift of 15.2% indicates strong positive momentum and bullish trend
- Over 90 days, prices could range from $152.80 to $234.60
- Maximum expected loss (VaR95): $25.70 (14.4% of current price)
"""


def get_mock_deterministic_response(tickers):
    """Simule la réponse du DeterministicModelAgent"""
    tickers_str = ", ".join(tickers)
    return f"""# Deterministic Market-Flow — Snapshot

- **Universe:** {tickers_str}
- **Lookback:** 6 months • **Signal:** 20d mean • **Friction:** 0.05 • **Iterations:** 200

| Metric | Value |
|---|---:|
| Mean capital flow | 0.0423 |
| Max capital flow | 0.0856 |
| Liquidity source/sink (std) | 0.0634 |
| Market flow stability | 0.782 |

## Interpretation

- **Capital Attraction:** AAPL and MSFT show positive flow (+0.067, +0.052), indicating strong capital inflow
- **Capital Provision:** AMZN shows slight negative flow (-0.018), acting as liquidity source
- **Stability Assessment:** 0.782 indicates moderately stable market conditions (>0.7 = stable)
- **Flow Concentration:** Capital flows are relatively balanced across the universe with no extreme concentration

The positive mean flow and high stability suggest a constructive market environment with clear directional signals.
"""


def get_mock_proof_reasoner_response(ticker):
    """Simule la réponse du ProofReasonerAgent"""
    return f"""# Proof Reasoner Analysis — {ticker}

## Input Summary
- **Deterministic:** stability=0.782, mean_flow=0.045, flow_direction=positive
- **Stochastic:** volatility=28.5%, drift=15.2%, VaR95=14.4%, drift_direction=positive

| Metric | Value |
|---|---:|
| Stability (det) | 0.78 |
| Expected stability (from vol) | 0.74 |
| Volatility (ann.) | 28.5% |
| VaR95 (of price) | 14.4% |
| **Consistency Score** | **0.72** |

## Agreements ✅
- Both models indicate positive directional bias (flow +0.045, drift +15.2%)
- Volatility level (28.5%) aligns well with deterministic stability (0.78)
- Risk metrics (VaR 14.4%) are compatible with stable flow patterns
- Both suggest moderate risk environment with manageable uncertainty

## Divergences ⚠️
- Stochastic model shows slightly wider confidence intervals than flow stability suggests
- Deterministic stability slightly higher than expected from volatility (0.78 vs 0.74)

## Final Decision

**CONSISTENT=true SCORE=0.72**

The models show strong agreement on market direction and risk levels. The consistency score 
of 0.72 indicates reliable alignment between probabilistic and deterministic approaches.
"""


def get_mock_meta_decision_response(ticker):
    """Simule la réponse du MetaDecisionAgent"""
    return f"""# Meta Decision Analysis

## Input Summary
- **Ticker(s)**: {ticker}
- **Stochastic Model**: Available ✅
- **Deterministic Model**: Available ✅
- **Consistency Check**: Passed ✅ (Score: 0.72)

## Model Evaluation

### Stochastic Model Assessment
- Current Price: $178.50
- Volatility: 28.5% annualized
- VaR (95%): $25.70 (14.4% of price)
- Confidence Range: $152.80 - $234.60
- **Quality Score**: 8/10 - Strong signals with reasonable uncertainty bounds

### Deterministic Model Assessment
- Stability Index: 0.78
- Mean Flow: +0.045 (positive inflow)
- Flow Pattern: Consistent capital attraction with balanced dynamics
- **Quality Score**: 8/10 - Clear directional signals in stable environment

### Consistency Analysis
- **Consistency Score**: 0.72 (High)
- **Key Agreements**:
  * Both models show positive bias (upward trend)
  * Risk levels are compatible (moderate uncertainty)
  * Volatility aligns with stability metrics
- **Key Divergences**:
  * Stochastic shows slightly wider tails than stability suggests

## Risk Assessment
**Overall Risk Level**: MODERATE

**Risk Factors**:
- VaR at 14.4% indicates manageable downside exposure
- Volatility of 28.5% suggests normal market fluctuations
- Stability of 0.78 confirms relatively stable conditions

## Final Decision

### Recommended Model: **HYBRID**

**Confidence Level**: High (78%)

**Rationale**:
The high consistency score (0.72) and strong agreement between both models suggest that a 
hybrid approach will provide the most comprehensive insights. Both models are reliable in 
current market conditions, and combining their strengths offers balanced risk assessment 
with clear directional guidance.

**Key Considerations**:
1. Use stochastic confidence intervals for risk management and position sizing
2. Leverage deterministic flow analysis for timing and directional confirmation
3. Monitor consistency score - if it drops below 0.5, reassess model weights

## Action Items
1. **Immediate**: Enter positions within 90% confidence interval ($160-$220)
2. **Short-term**: Monitor flow stability - alert if drops below 0.70
3. **Monitor**: Track consistency score weekly, volatility regime changes

## Caveats & Limitations
- Analysis based on 6-12 month historical data - regime changes may alter dynamics
- Both models assume relatively stable market conditions
- Extreme events (black swans) may not be fully captured by either approach
"""


def get_mock_metric_evaluator_response(ticker):
    """Simule la réponse du MetricEvaluatorAgent"""
    return f"""## Market Stability Metrics — {ticker}

| Metric | Value |
|--------|------:|
| Variance | 0.000342 |
| Entropy | 5.8234 |
| Stability Ratio | 0.7446 |

### Interpretation
- **Stability classification:** Moderately Stable
- The variance of 0.000342 falls in the moderate range, indicating reasonable predictability with some uncertainty.
"""


# ============================================================================
# AGENT EXECUTION SIMULATOR
# ============================================================================

class AgentOrchestrator:
    """Simule l'exécution des agents avec progression"""
    
    def __init__(self):
        self.agents = {
            "market_analyst": {
                "name": "📰 Market Analyst",
                "description": "Collecte données de marché et actualités",
                "duration": 3,
                "icon": "📊"
            },
            "stochastic": {
                "name": "🎲 Stochastic Model",
                "description": "Simulations Monte Carlo (GBM)",
                "duration": 5,
                "icon": "📈"
            },
            "deterministic": {
                "name": "🌊 Deterministic Flow",
                "description": "Analyse des flux de capitaux",
                "duration": 4,
                "icon": "🔄"
            },
            "proof_reasoner": {
                "name": "🧩 Proof Reasoner",
                "description": "Validation de cohérence",
                "duration": 3,
                "icon": "✓"
            },
            "meta_decision": {
                "name": "🧠 Meta Decision",
                "description": "Décision finale et recommandation",
                "duration": 2,
                "icon": "🎯"
            },
            "metric_evaluator": {
                "name": "📏 Metric Evaluator",
                "description": "Calcul de stabilité et variance",
                "duration": 2,
                "icon": "📊"
            }
        }
        
    def run_analysis(self, ticker, additional_tickers, progress_callback=None):
        """Exécute tous les agents dans l'ordre"""
        results = {}
        total_duration = sum(agent["duration"] for agent in self.agents.values())
        current_progress = 0
        
        all_tickers = [ticker] + (additional_tickers if additional_tickers else [])
        
        # 1. Market Analyst
        if progress_callback:
            progress_callback("market_analyst", 0)
        time.sleep(self.agents["market_analyst"]["duration"])
        results["market_analyst"] = get_mock_market_analyst_response(ticker)
        current_progress += self.agents["market_analyst"]["duration"]
        if progress_callback:
            progress_callback("market_analyst", current_progress / total_duration)
        
        # 2. Stochastic Model
        if progress_callback:
            progress_callback("stochastic", current_progress / total_duration)
        time.sleep(self.agents["stochastic"]["duration"])
        results["stochastic"] = get_mock_stochastic_response(ticker)
        current_progress += self.agents["stochastic"]["duration"]
        if progress_callback:
            progress_callback("stochastic", current_progress / total_duration)
        
        # 3. Deterministic Model
        if progress_callback:
            progress_callback("deterministic", current_progress / total_duration)
        time.sleep(self.agents["deterministic"]["duration"])
        results["deterministic"] = get_mock_deterministic_response(all_tickers)
        current_progress += self.agents["deterministic"]["duration"]
        if progress_callback:
            progress_callback("deterministic", current_progress / total_duration)
        
        # 4. Proof Reasoner
        if progress_callback:
            progress_callback("proof_reasoner", current_progress / total_duration)
        time.sleep(self.agents["proof_reasoner"]["duration"])
        results["proof_reasoner"] = get_mock_proof_reasoner_response(ticker)
        current_progress += self.agents["proof_reasoner"]["duration"]
        if progress_callback:
            progress_callback("proof_reasoner", current_progress / total_duration)
        
        # 5. Meta Decision
        if progress_callback:
            progress_callback("meta_decision", current_progress / total_duration)
        time.sleep(self.agents["meta_decision"]["duration"])
        results["meta_decision"] = get_mock_meta_decision_response(ticker)
        current_progress += self.agents["meta_decision"]["duration"]
        if progress_callback:
            progress_callback("meta_decision", current_progress / total_duration)
        
        # 6. Metric Evaluator
        if progress_callback:
            progress_callback("metric_evaluator", current_progress / total_duration)
        time.sleep(self.agents["metric_evaluator"]["duration"])
        results["metric_evaluator"] = get_mock_metric_evaluator_response(ticker)
        current_progress += self.agents["metric_evaluator"]["duration"]
        if progress_callback:
            progress_callback("metric_evaluator", 1.0)
        
        return results


# ============================================================================
# STREAMLIT APP
# ============================================================================

def main():
    # Header
    st.markdown("""
    <h1>🎯 Market AI - Multi-Agent Analysis System</h1>
    <p style='text-align: center; color: #6b7280; font-size: 1.1em;'>
        Analyse de marché sophistiquée utilisant 6 agents IA spécialisés
    </p>
    """, unsafe_allow_html=True)
    
    # Sidebar - Configuration
    with st.sidebar:
        st.image("https://img.icons8.com/fluency/96/000000/artificial-intelligence.png", width=80)
        st.markdown("## ⚙️ Configuration")
        
        ticker = st.text_input(
            "Ticker Principal",
            value="AAPL",
            help="Symbole de l'action à analyser (ex: AAPL, NVDA, TSLA)"
        ).upper()
        
        additional_tickers = st.multiselect(
            "Tickers Additionnels (optionnel)",
            options=["MSFT", "GOOGL", "AMZN", "NVDA", "TSLA", "META", "AMD"],
            default=["MSFT", "GOOGL"],
            help="Tickers pour l'analyse de flux relative"
        )
        
        st.markdown("---")
        
        horizon_days = st.slider(
            "Horizon de Prévision (jours)",
            min_value=30,
            max_value=180,
            value=90,
            step=30
        )
        
        n_paths = st.select_slider(
            "Nombre de Simulations",
            options=[500, 1000, 1500, 2000, 5000],
            value=2000
        )
        
        st.markdown("---")
        
        st.markdown("### 🤖 Agents Actifs")
        orchestrator = AgentOrchestrator()
        for agent_id, agent_info in orchestrator.agents.items():
            st.markdown(f"**{agent_info['icon']} {agent_info['name']}**")
            st.caption(agent_info['description'])
        
        st.markdown("---")
        st.markdown("### 📚 À Propos")
        st.caption("""
        Cette application utilise une architecture multi-agents pour fournir 
        une analyse complète du marché combinant approches stochastiques et 
        déterministes.
        """)
    
    # Main content
    tabs = st.tabs([
        "🏠 Dashboard",
        "📊 Analyse Complète",
        "📈 Modèle Stochastique",
        "🌊 Flux Déterministe",
        "🧩 Validation",
        "📋 Export"
    ])
    
    # Tab 1: Dashboard
    with tabs[0]:
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-label">Ticker Analysé</div>
                <div class="metric-value">{}</div>
            </div>
            """.format(ticker), unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-label">Horizon</div>
                <div class="metric-value">{} jours</div>
            </div>
            """.format(horizon_days), unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-label">Simulations</div>
                <div class="metric-value">{:,}</div>
            </div>
            """.format(n_paths), unsafe_allow_html=True)
        
        st.markdown("---")
        
        if st.button("🚀 Lancer l'Analyse Complète", use_container_width=True):
            run_full_analysis(ticker, additional_tickers, orchestrator)
    
    # Tab 2: Analyse Complète
    with tabs[1]:
        st.markdown("## 📊 Analyse Multi-Agents Complète")
        
        if st.button("▶️ Exécuter Tous les Agents", key="run_all", use_container_width=True):
            results = run_full_analysis(ticker, additional_tickers, orchestrator)
            
            if results:
                # Afficher tous les résultats
                for agent_id, content in results.items():
                    agent_info = orchestrator.agents[agent_id]
                    with st.expander(f"{agent_info['icon']} {agent_info['name']}", expanded=True):
                        st.markdown(content)
    
    # Tab 3: Stochastic Model
    with tabs[2]:
        st.markdown("## 🎲 Modèle Stochastique (Monte Carlo)")
        st.info("Simulations de trajectoires de prix via Geometric Brownian Motion")
        
        if st.button("▶️ Lancer Simulation Stochastique", key="run_stoch"):
            with st.spinner("Calcul des trajectoires Monte Carlo..."):
                time.sleep(3)
                st.success("✅ Simulation terminée!")
                st.markdown(get_mock_stochastic_response(ticker))
    
    # Tab 4: Deterministic Flow
    with tabs[3]:
        st.markdown("## 🌊 Analyse des Flux Déterministes")
        st.info("Modélisation des flux de capitaux entre actifs")
        
        if st.button("▶️ Analyser les Flux", key="run_det"):
            all_tickers = [ticker] + (additional_tickers if additional_tickers else [])
            with st.spinner("Calcul des flux de marché..."):
                time.sleep(3)
                st.success("✅ Analyse des flux terminée!")
                st.markdown(get_mock_deterministic_response(all_tickers))
    
    # Tab 5: Validation
    with tabs[4]:
        st.markdown("## 🧩 Validation de Cohérence")
        st.info("Comparaison et validation des deux modèles")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("▶️ Proof Reasoner", key="run_proof", use_container_width=True):
                with st.spinner("Validation en cours..."):
                    time.sleep(2)
                    st.success("✅ Validation terminée!")
                    st.markdown(get_mock_proof_reasoner_response(ticker))
        
        with col2:
            if st.button("▶️ Meta Decision", key="run_meta", use_container_width=True):
                with st.spinner("Décision finale en cours..."):
                    time.sleep(2)
                    st.success("✅ Décision finalisée!")
                    st.markdown(get_mock_meta_decision_response(ticker))
    
    # Tab 6: Export
    with tabs[5]:
        st.markdown("## 📋 Export des Résultats")
        
        export_format = st.radio(
            "Format d'export",
            options=["Markdown", "JSON", "PDF"],
            horizontal=True
        )
        
        if st.button("📥 Télécharger le Rapport", use_container_width=True):
            st.success("✅ Rapport généré avec succès!")
            st.download_button(
                label="💾 Télécharger",
                data="Rapport d'analyse complet...",
                file_name=f"market_analysis_{ticker}_{datetime.now().strftime('%Y%m%d')}.md",
                mime="text/markdown"
            )


def run_full_analysis(ticker, additional_tickers, orchestrator):
    """Exécute l'analyse complète avec affichage de progression"""
    
    # Conteneur pour la progression
    progress_container = st.container()
    status_container = st.container()
    results_container = st.container()
    
    with progress_container:
        progress_bar = st.progress(0)
        status_text = st.empty()
    
    with status_container:
        agent_status = {}
        for agent_id in orchestrator.agents.keys():
            agent_status[agent_id] = st.empty()
    
    # Callback de progression
    def update_progress(agent_id, progress):
        progress_bar.progress(progress)
        agent_info = orchestrator.agents[agent_id]
        status_text.text(f"⚙️ {agent_info['name']} en cours...")
        
        # Mettre à jour le statut de cet agent
        if progress < 1.0 or agent_id == list(orchestrator.agents.keys())[-1]:
            agent_status[agent_id].markdown(
                f"<span class='status-running'>⏳ En cours</span> {agent_info['name']}",
                unsafe_allow_html=True
            )
        else:
            agent_status[agent_id].markdown(
                f"<span class='status-complete'>✅ Terminé</span> {agent_info['name']}",
                unsafe_allow_html=True
            )
    
    # Lancer l'analyse
    results = orchestrator.run_analysis(ticker, additional_tickers, update_progress)
    
    # Afficher résultats finaux
    with results_container:
        st.success("🎉 Analyse complète terminée!")
        
        # Résumé exécutif
        st.markdown("## 📊 Résumé Exécutif")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Prix Actuel", "$178.50", "+23.4%")
        
        with col2:
            st.metric("Volatilité", "28.5%", "-2.1%")
        
        with col3:
            st.metric("Stabilité", "0.78", "+0.05")
        
        with col4:
            st.metric("Cohérence", "0.72", "Élevée")
        
        # Recommandation finale
        st.markdown("### 🎯 Recommandation Finale")
        st.success("""
        **Modèle Recommandé: HYBRID**  
        **Confiance: 78%**  
        
        Les deux modèles montrent une forte cohérence (0.72). Utiliser l'approche hybride 
        pour combiner les prévisions probabilistes avec l'analyse des flux.
        """)
    
    return results


if __name__ == "__main__":
    main()
