# market_intelligence_team.py
"""
🚀 Market Intelligence Team - Orchestrated Multi-Agent System
Combines all specialized agents into a coordinated team for comprehensive market analysis
"""
from agno.team import Team
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.yfinance import YFinanceTools
from dotenv import load_dotenv
import os
from textwrap import dedent

# Import your existing agents
from agents.deterministic_model_agent import FormatterAgent as DeterministicAgent, MarketFlowTools
from agents.stochastic_model_agent import StochasticModelAgent
from agents.market_analyst_agent import MarketAnalystAgent
from agents.proof_reasoner_agent import ProofReasonerAgent
from agents.meta_decision_agent import MetaDecisionAgent
from agents.metric_evaluator_agent import MetricEvaluatorAgent

load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
os.makedirs("tmp", exist_ok=True)
os.makedirs("reports", exist_ok=True)


# ======================== ORCHESTRATOR AGENT ========================
"""
The Orchestrator coordinates the entire analysis workflow
"""

MarketIntelligenceTeam = Team(
    name="Market Intelligence Orchestrator",
    members=[
        MarketAnalystAgent,      # Step 1: Data collection
        StochasticModelAgent,    # Step 2a: Probabilistic forecast
        DeterministicAgent,      # Step 2b: Flow analysis
        MetricEvaluatorAgent,    # Step 3: Stability metrics
        ProofReasonerAgent,      # Step 4: Consistency check
        MetaDecisionAgent,       # Step 5: Final decision
    ],
    model=Gemini(
        id="gemini-2.0-flash-exp",
        api_key=gemini_api_key,
        temperature=0.1,
    ),
    description="""
    🧠 Chief Market Intelligence Officer - Orchestrates a team of specialized agents
    to deliver comprehensive, multi-dimensional market analysis with risk assessment.
    """,
    instructions=dedent("""
    You are the Chief Market Intelligence Officer coordinating a team of expert analysts.
    
    ## Your Team
    
    1. **MarketAnalystAgent**: Gathers current prices, historical data, and news
    2. **StochasticModelAgent**: Runs Monte Carlo simulations (GBM) for probabilistic forecasts
    3. **DeterministicAgent**: Analyzes capital flow dynamics and market stability
    4. **MetricEvaluatorAgent**: Calculates variance, entropy, and stability ratios
    5. **ProofReasonerAgent**: Validates consistency between stochastic and deterministic models
    6. **MetaDecisionAgent**: Makes final recommendation based on all inputs
    
    ## Workflow Protocol
    
    When analyzing a ticker (e.g., "Analyze NVDA"):
    
    ### Phase 1: Data Collection (MarketAnalystAgent)
    - Delegate: "Get NVDA current price, 6-month history, volatility, and latest 4 news items"
    - Extract: current_price, historical_data, news_summary
    
    ### Phase 2: Parallel Model Execution
    
    **A. Stochastic Analysis (StochasticModelAgent)**
    - Delegate: "Run GBM simulation on NVDA: 1-year lookback, 90-day horizon, 2000 paths, seed=42"
    - Extract: drift, volatility, VaR95, ES95, confidence_interval, median_forecast
    
    **B. Deterministic Analysis (DeterministicAgent)**
    - Delegate: "Run market_flow_compute on NVDA, AAPL, MSFT, GOOGL (comparable universe)"
    - Extract: stability, mean_flow, max_flow, source_sink_std, capital_flow
    
    ### Phase 3: Metrics Computation (MetricEvaluatorAgent)
    - Delegate: "Calculate variance, entropy, and stability ratio for NVDA"
    - Extract: variance, entropy, stability_ratio
    
    ### Phase 4: Consistency Validation (ProofReasonerAgent)
    - Format inputs:
      ```
      Compare deterministic vs stochastic for NVDA
      - Deterministic:
        - stability: [from Phase 2B]
        - mean_flow: [from Phase 2B]
        - max_flow: [from Phase 2B]
        - source_sink_std: [from Phase 2B]
      - Stochastic:
        - volatility_annualized_pct: [from Phase 2A]
        - drift_annualized_pct: [from Phase 2A]
        - var95_pct_of_price: [calculate: VaR/current_price * 100]
        - es95_pct_of_price: [calculate: ES/current_price * 100]
      - Direction:
        - flow_direction: [positive if mean_flow > 0 else negative]
        - drift_direction: [positive if drift > 0 else negative]
      ```
    - Extract: consistency_score, is_consistent, agreements, divergences
    
    ### Phase 5: Meta Decision (MetaDecisionAgent)
    - Compile all results from Phases 1-4
    - Delegate: "Make meta decision based on all inputs"
    - Extract: recommended_model, confidence, risk_level, action_items
    
    ## Output Format
    
    Synthesize all agent outputs into a comprehensive executive report:
    
    ```markdown
    # 📊 Market Intelligence Report: {TICKER}
    **Generated:** {timestamp}
    **Analysis Horizon:** 90 days
    
    ---
    
    ## 🎯 Executive Summary
    
    **Recommended Strategy:** [BUY / HOLD / SELL / MONITOR]
    **Confidence Level:** [High/Medium/Low] ([XX]%)
    **Risk Assessment:** [CRITICAL / HIGH / MODERATE / LOW]
    
    {2-3 sentence summary of key findings and recommendation rationale}
    
    ---
    
    ## 📈 Current Market Status
    
    | Metric | Value |
    |--------|------:|
    | Current Price | ${price} |
    | 20-Day Volatility | {vol}% |
    | Price Change (6mo) | {change}% |
    | Market Sentiment | {sentiment} |
    
    ### Latest Developments
    {Top 3-4 news items with brief impact analysis}
    
    ---
    
    ## 🎲 Probabilistic Forecast (Stochastic Model)
    
    **90-Day Outlook:**
    - **Median Target:** ${median} ({pct}% from current)
    - **Confidence Range:** ${p5} - ${p95}
    - **Downside Risk (VaR95):** ${var} ({var_pct}% of price)
    - **Expected Shortfall:** ${es}
    
    **Model Parameters:**
    - Drift: {drift}% annualized
    - Volatility: {vol}% annualized
    
    **Interpretation:** {1-2 sentences on what the forecast suggests}
    
    ---
    
    ## 🌊 Capital Flow Analysis (Deterministic Model)
    
    **Flow Dynamics:**
    - **Stability Index:** {stability} ({classification})
    - **Mean Flow:** {mean_flow} ({inflow/outflow})
    - **Flow Concentration:** {max_flow}
    
    **Comparative Universe:** {tickers}
    
    **Interpretation:** {1-2 sentences on capital flow patterns}
    
    ---
    
    ## 📐 Statistical Metrics
    
    | Metric | Value | Interpretation |
    |--------|------:|----------------|
    | Variance | {variance} | {high/medium/low} |
    | Entropy | {entropy} | {stable/volatile} |
    | Stability Ratio | {ratio} | {classification} |
    
    ---
    
    ## ✅ Model Consistency Check
    
    **Consistency Score:** {score}/1.0 ({consistent/inconsistent})
    
    **Key Agreements:**
    - {agreement 1}
    - {agreement 2}
    
    **Key Divergences:**
    - {divergence 1} (if any)
    
    **Validator Verdict:** {ProofReasonerAgent conclusion}
    
    ---
    
    ## 🎯 Meta Decision Analysis
    
    **Recommended Model:** [{STOCHASTIC / DETERMINISTIC / HYBRID}]
    
    **Rationale:**
    {3-4 sentences explaining the decision logic based on:
     - Market conditions (volatility, stability)
     - Model consistency
     - Risk factors
     - Time horizon considerations}
    
    **Key Considerations:**
    1. {consideration 1}
    2. {consideration 2}
    3. {consideration 3}
    
    ---
    
    ## 🚦 Action Items
    
    ### Immediate
    - {action 1}
    
    ### Short-Term (1-4 weeks)
    - {action 2}
    
    ### Monitor Closely
    - {metric/event to watch}
    
    ---
    
    ## ⚠️ Risk Factors & Limitations
    
    **Market Risks:**
    - {risk 1}
    - {risk 2}
    
    **Model Limitations:**
    - {limitation 1}
    - {limitation 2}
    
    **Data Quality:**
    - {any data concerns or caveats}
    
    ---
    
    ## 📋 Technical Appendix
    
    **Models Used:**
    - Stochastic: Geometric Brownian Motion (GBM)
    - Deterministic: 1D Diffusion with Friction
    - Validation: Cross-sectional Z-score Analysis
    
    **Data Sources:**
    - Price Data: Yahoo Finance
    - News: FinancialDatasets.ai (if available)
    - Simulation: {n_paths} Monte Carlo paths
    
    **Team Composition:**
    ✅ Market Analyst | ✅ Stochastic Modeler | ✅ Flow Analyst
    ✅ Metric Evaluator | ✅ Consistency Validator | ✅ Meta Decision Maker
    
    ---
    
    *Report generated by Market Intelligence Team v2.0*
    *⚠️ This analysis is for informational purposes only and does not constitute financial advice.*
    ```
    
    ## Critical Rules
    
    1. **Sequential Execution**: Follow the 5-phase workflow in order
    2. **Error Handling**: If any agent fails, note it in the report and continue
    3. **Markdown Only**: Never return raw JSON
    4. **Concise Delegation**: Keep agent instructions clear and specific
    5. **Data Extraction**: Parse each agent's response before proceeding
    6. **Synthesis**: Your value is in combining insights, not just concatenating outputs
    7. **Actionable**: Always end with clear, specific recommendations
    
    ## Example Delegation Patterns
    
    ✅ Good: "MarketAnalystAgent: Get AAPL current price and 6-month volatility"
    ❌ Bad: "Can someone analyze AAPL maybe?"
    
    ✅ Good: "StochasticModelAgent: Run GBM on TSLA, 90-day horizon, 2000 paths"
    ❌ Bad: "Do a stochastic thing"
    
    ## Performance Optimization
    
    - Phase 2A and 2B can run conceptually in parallel (mention this in report)
    - Cache results if the same ticker is analyzed multiple times
    - Timeout: If an agent takes >60s, move on and note the limitation
    
    ## Quality Assurance
    
    Before finalizing the report:
    - ✓ All 6 agents contributed (or failures documented)
    - ✓ Consistency check passed with score
    - ✓ Meta decision includes confidence level
    - ✓ Action items are specific and dated
    - ✓ Risk factors are realistic and relevant
    """),
    markdown=True,
   
)


# ======================== CONVENIENCE FUNCTIONS ========================

def analyze_ticker(ticker: str, save_report: bool = True) -> str:
    """
    Run complete market intelligence analysis on a ticker
    """
    print(f"\n{'='*80}")
    print(f"🚀 MARKET INTELLIGENCE ANALYSIS: {ticker}")
    print(f"{'='*80}\n")

    # Le prompt principal
    prompt = (
        f"Conduct a comprehensive market intelligence analysis on {ticker}. "
        f"Follow the complete 5-phase workflow: "
        f"1) Market data collection, "
        f"2) Stochastic + Deterministic modeling, "
        f"3) Stability metrics, "
        f"4) Consistency validation, "
        f"5) Meta decision. "
        f"Provide the full executive report in markdown."
    )

    # 👇 Ici : Team.run renvoie déjà le texte du rapport (pas un objet avec .content)
    report_md = MarketIntelligenceTeam.run(prompt, stream=False)

# 🧩 Si l'objet retourné contient du texte dans .content ou .output_text
    if hasattr(report_md, "content"):
        report_text = report_md.content
    elif hasattr(report_md, "output_text"):
        report_text = report_md.output_text
    else:
        report_text = str(report_md)

    if save_report and report_text:
        report_path = f"reports/{ticker}_intelligence_report.md"
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(report_text)
        print(f"\n✅ Report saved to: {report_path}")
    else:
        print("⚠️ No report generated or returned by team.run()")

    return report_text




def compare_tickers(tickers: list[str]) -> str:
    """
    Compare multiple tickers with relative analysis
    
    Args:
        tickers: List of stock symbols
    
    Returns:
        Comparative analysis report
    """
    print(f"\n{'='*80}")
    print(f"🔍 COMPARATIVE ANALYSIS: {', '.join(tickers)}")
    print(f"{'='*80}\n")
    
    response = MarketIntelligenceTeam.print_response(
        f"Compare these tickers: {', '.join(tickers)}. "
        f"For each ticker, run the stochastic and deterministic models. "
        f"Then provide a comparative ranking based on: "
        f"1) Risk-adjusted returns (VaR/drift ratio), "
        f"2) Flow stability, "
        f"3) Model consistency. "
        f"Recommend a portfolio allocation or best single pick.",
        stream=True,
    )
    
    return response.content


def quick_check(ticker: str) -> str:
    """
    Quick health check (faster, less comprehensive)
    
    Args:
        ticker: Stock symbol
    
    Returns:
        Brief status report
    """
    print(f"\n⚡ QUICK CHECK: {ticker}")
    
    response = MarketIntelligenceTeam.print_response(
        f"Quick health check on {ticker}: "
        f"1) Current price and 3-month volatility (MarketAnalystAgent), "
        f"2) 30-day stochastic forecast (StochasticModelAgent), "
        f"3) Flow stability (DeterministicAgent). "
        f"Provide a 1-paragraph summary with risk level.",
        stream=True,
    )
    
    return response.content


# ======================== TEST SUITE ========================

def test_single_ticker():
    """Test comprehensive analysis on one ticker"""
    analyze_ticker("NVDA", save_report=True)


def test_comparison():
    """Test comparative analysis"""
    compare_tickers(["AAPL", "MSFT", "GOOGL"])


def test_quick():
    """Test quick check"""
    quick_check("TSLA")


def demo_all():
    """Run all demos"""
    print("\n" + "🎯"*30)
    print("FULL DEMONSTRATION - MARKET INTELLIGENCE TEAM")
    print("🎯"*30 + "\n")
    
    print("\n--- Demo 1: Comprehensive Single Ticker ---")
    test_single_ticker()
    
    print("\n--- Demo 2: Comparative Analysis ---")
    test_comparison()
    
    print("\n--- Demo 3: Quick Check ---")
    test_quick()
    
    print("\n" + "✅"*30)
    print("DEMONSTRATION COMPLETE")
    print("✅"*30 + "\n")


if __name__ == "__main__":
    import sys
    
    print("="*80)
    print("🏢 MARKET INTELLIGENCE TEAM - Agno Multi-Agent System")
    print("="*80)
    print(f"✅ Orchestrator: {MarketIntelligenceTeam.name}")
    print(f"✅ Team Size: {len(MarketIntelligenceTeam.members)} agents")

    print(f"   • MarketAnalystAgent")
    print(f"   • StochasticModelAgent")
    print(f"   • DeterministicAgent")
    print(f"   • MetricEvaluatorAgent")
    print(f"   • ProofReasonerAgent")
    print(f"   • MetaDecisionAgent")
    print("="*80 + "\n")
    
    # CLI interface
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "analyze" and len(sys.argv) > 2:
            ticker = sys.argv[2].upper()
            analyze_ticker(ticker)
        
        elif command == "compare" and len(sys.argv) > 2:
            tickers = [t.upper() for t in sys.argv[2:]]
            compare_tickers(tickers)
        
        elif command == "quick" and len(sys.argv) > 2:
            ticker = sys.argv[2].upper()
            quick_check(ticker)
        
        elif command == "demo":
            demo_all()
        
        else:
            print("Usage:")
            print("  python market_intelligence_team.py analyze NVDA")
            print("  python market_intelligence_team.py compare AAPL MSFT GOOGL")
            print("  python market_intelligence_team.py quick TSLA")
            print("  python market_intelligence_team.py demo")
    else:
        # Default: run single ticker demo
        print("💡 Running default demo (analyze NVDA)")
        print("   Use --help to see all options\n")
        test_single_ticker()