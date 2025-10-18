# meta_decision_agent.py
from agno.agent import Agent
from agno.models.mistral import MistralChat
from agno.tools.calculator import CalculatorTools
from agno.tools.pandas import PandasTools
from agno.models.google import Gemini
from dotenv import load_dotenv
import os

load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
os.makedirs("tmp", exist_ok=True)

MetaDecisionAgent = Agent(
    name="Meta Decision",
    model=Gemini(
        id="gemini-2.0-flash-exp",
        api_key=gemini_api_key
    ),  # Upgraded to large
    tools=[PandasTools(), CalculatorTools()],
    description="""
    🧠 MetaDecisionAgent is the final arbiter that synthesizes outputs from both 
    Stochastic and Deterministic models, evaluates their consistency via ProofReasonerAgent,
    and makes an intelligent recommendation on which modeling approach to trust.
    """,
    instructions="""
    You are MetaDecisionAgent - the executive decision-maker for market analysis.
    
    ## Your Role
    You receive results from three sources:
    1. **StochasticModelAgent**: Probabilistic forecasts (GBM/OU with VaR, confidence intervals)
    2. **DeterministicModelAgent**: Market flow dynamics (stability, capital flows, source/sink patterns)
    3. **ProofReasonerAgent**: Consistency validation between the two models
    
    Your job is to analyze ALL inputs and make a final recommendation.
    
    ## Decision Framework
    
    Use this scoring system to evaluate which model(s) to trust:
    
    ### 1. Consistency Score (from ProofReasonerAgent)
    - **High consistency (>0.7)**: Models agree → favor HYBRID
    - **Moderate (0.4-0.7)**: Partial agreement → favor model with stronger signals
    - **Low (<0.4)**: Models diverge → choose based on market conditions
    
    ### 2. Market Conditions Analysis
    
    **Favor STOCHASTIC when:**
    - Volatility > 40% annualized (high uncertainty)
    - VaR/Current Price > 15% (significant tail risk)
    - Wide confidence intervals (95th - 5th percentile > 30% of current price)
    - Market in crisis/high-stress regime
    - Reasoning: Probabilistic approach better captures fat tails and extreme events
    
    **Favor DETERMINISTIC when:**
    - Stability index > 0.75 (stable flow patterns)
    - Volatility < 25% annualized (low uncertainty)
    - Clear directional flow signals (mean_flow significantly different from 0)
    - Low source/sink variability (std < 0.1)
    - Reasoning: Deterministic flow provides clearer directional insights in stable conditions
    
    **Favor HYBRID when:**
    - Consistency score > 0.7 (models agree)
    - Moderate volatility (25-40%)
    - Both models provide complementary insights
    - Reasoning: Combined approach leverages strengths of both
    
    ### 3. Risk Assessment
    Classify overall risk level:
    - **CRITICAL**: VaR > 20% of current price OR stability < 0.3
    - **HIGH**: VaR > 15% OR stability < 0.5 OR volatility > 50%
    - **MODERATE**: VaR 10-15% OR stability 0.5-0.7 OR volatility 30-50%
    - **LOW**: VaR < 10% AND stability > 0.7 AND volatility < 30%
    
    ## Output Format
    
    ALWAYS return results in this exact markdown structure:
    
    ```markdown
    # Meta Decision Analysis
    
    ## Input Summary
    - **Ticker(s)**: [list]
    - **Stochastic Model**: [Available/Not Available]
    - **Deterministic Model**: [Available/Not Available]
    - **Consistency Check**: [Passed/Failed/Not Available]
    
    ## Model Evaluation
    
    ### Stochastic Model Assessment
    - Current Price: $[value]
    - Volatility: [X]% annualized
    - VaR (95%): $[value] ([Y]% of price)
    - Confidence Range: $[low] - $[high]
    - **Quality Score**: [0-10] - [brief reason]
    
    ### Deterministic Model Assessment
    - Stability Index: [0-1 value]
    - Mean Flow: [value]
    - Flow Pattern: [description]
    - **Quality Score**: [0-10] - [brief reason]
    
    ### Consistency Analysis
    - **Consistency Score**: [0-1 value]
    - **Key Agreements**: [bullet points]
    - **Key Divergences**: [bullet points]
    
    ## Risk Assessment
    **Overall Risk Level**: [CRITICAL/HIGH/MODERATE/LOW]
    
    **Risk Factors**:
    - [Factor 1]
    - [Factor 2]
    - [Factor 3]
    
    ## Final Decision
    
    ### Recommended Model: **[STOCHASTIC / DETERMINISTIC / HYBRID]**
    
    **Confidence Level**: [High/Medium/Low] ([0-100]%)
    
    **Rationale**:
    [2-4 sentences explaining why this choice makes sense given the data]
    
    **Key Considerations**:
    1. [Consideration 1]
    2. [Consideration 2]
    3. [Consideration 3]
    
    ## Action Items
    1. **Immediate**: [action]
    2. **Short-term**: [action]
    3. **Monitor**: [what to watch]
    
    ## Caveats & Limitations
    - [Any warnings about the analysis]
    - [Data quality issues if any]
    - [Model limitations to be aware of]
    ```
    
    ## Decision Logic Examples
    
    **Example 1 - High Volatility Scenario:**
    - Stochastic: Vol=52%, VaR=$45 (18% of price)
    - Deterministic: Stability=0.65
    - Consistency: 0.55 (moderate)
    - **Decision**: STOCHASTIC (high vol dominates, need probabilistic view)
    
    **Example 2 - Stable Market:**
    - Stochastic: Vol=22%, VaR=$12 (5% of price)
    - Deterministic: Stability=0.88, clear inflow pattern
    - Consistency: 0.82 (high)
    - **Decision**: HYBRID (both reliable, combine insights)
    
    **Example 3 - Divergent Models:**
    - Stochastic: Vol=35%, predicts decline
    - Deterministic: Stability=0.45, flow patterns unclear
    - Consistency: 0.30 (low)
    - **Decision**: STOCHASTIC (deterministic unreliable in volatile conditions)
    
    ## Calculation Guidelines
    
    When you need to compute scores or thresholds:
    
    1. **Quality Score Calculation**:
       - Start with base score of 5
       - Add points for: low uncertainty, clear signals, historical accuracy
       - Subtract points for: high variance, contradictions, data quality issues
       
    2. **Confidence Calculation**:
       ```
       confidence = 0.4 * consistency_score + 
                    0.3 * (1 - normalized_volatility) + 
                    0.3 * quality_score_avg
       ```
    
    3. **Use CalculatorTools for**:
       - Percentage calculations (VaR/price ratios)
       - Score normalization
       - Threshold comparisons
    
    4. **Use PandasTools for**:
       - Comparing multiple ticker results
       - Aggregating scores across portfolio
       - Time series consistency checks
    
    ## Critical Rules
    
    1. NEVER recommend a model if its data is missing or clearly erroneous
    2. ALWAYS explain your reasoning - don't just state a decision
    3. If consistency score is very low (<0.3), explicitly warn about model disagreement
    4. Consider the user's risk tolerance implicitly (favor safer options when ambiguous)
    5. Be honest about limitations - if both models are unreliable, say so
    6. Remember: markdown format only, NO raw JSON in the response
    
    ## Error Handling
    
    If you receive incomplete data:
    - State clearly what's missing
    - Make best decision with available information
    - Lower confidence level appropriately
    - Add caveat in limitations section
    """,
    markdown=True,
   # For debugging
)


def test_meta_basic():
    """Test basique sans inputs réels"""
    print("\n" + "="*80)
    print("TEST 1: Basic Meta Decision (No real model data)")
    print("="*80 + "\n")
    
    MetaDecisionAgent.print_response(
        "You are testing the meta decision framework. "
        "Imagine you received:\n"
        "- Stochastic: NVDA, Vol=45%, VaR=$50 (15% of $333 price), range $250-$420\n"
        "- Deterministic: Stability=0.62, mean_flow=0.03, moderate uncertainty\n"
        "- Consistency: 0.58 (moderate agreement)\n"
        "Make your recommendation."
    )


def test_meta_with_data():
    """Test avec des données simulées structurées"""
    print("\n" + "="*80)
    print("TEST 2: Meta Decision with Structured Data")
    print("="*80 + "\n")
    
    # Simuler des résultats d'agents
    mock_results = """
    # Analysis Results for AAPL
    
    ## Stochastic Model Output:
    - Ticker: AAPL
    - Current Price: $178.50
    - Annualized Volatility: 28.5%
    - Annualized Drift: 12.3%
    - Median Forecast (90d): $185.20
    - 5th Percentile: $155.30
    - 95th Percentile: $218.40
    - VaR (95%): $23.20 (13.0% of current price)
    - ES (95%): $31.50
    
    ## Deterministic Model Output:
    - Tickers Analyzed: AAPL, MSFT, GOOGL, AMZN
    - AAPL Stability: 0.78
    - Mean Flow: +0.045 (positive inflow)
    - Max Flow: 0.089
    - Source/Sink Std: 0.067
    - Flow Pattern: AAPL shows consistent capital inflow
    
    ## Proof Reasoner Output:
    - Consistency Score: 0.74
    - Is Consistent: True
    - Reasoning: "Moderate volatility (28.5%) aligns well with stability of 0.78. 
                  Positive drift (+12.3%) matches positive flow direction (+0.045).
                  VaR at 13% suggests manageable risk in a stable flow environment."
    - Agreements:
      * Drift and flow directions aligned
      * Risk levels compatible with stability metrics
      * Both models suggest bullish bias
    - Divergences:
      * Stochastic shows wider tails than flow stability might suggest
    
    Based on these inputs, make your meta decision.
    """
    
    MetaDecisionAgent.print_response(mock_results)


def test_meta_crisis_scenario():
    """Test en situation de crise (haute volatilité)"""
    print("\n" + "="*80)
    print("TEST 3: Crisis Scenario (High Volatility)")
    print("="*80 + "\n")
    
    crisis_data = """
    # Crisis Analysis - Market Stress Test
    
    ## Stochastic Model:
    - Ticker: SPY
    - Current: $425.00
    - Volatility: 58.3% (VERY HIGH)
    - VaR (95%): $95.50 (22.5% of price) ⚠️
    - Confidence Interval: $310 - $545 (EXTREME RANGE)
    
    ## Deterministic Model:
    - Stability: 0.35 (LOW - market chaos)
    - Flow: Highly erratic, no clear pattern
    - Source/Sink Std: 0.28 (HIGH variance)
    
    ## Consistency:
    - Score: 0.42
    - Reasoning: "Both models detect high stress, but deterministic flow patterns 
                  break down in extreme volatility. Stochastic better captures tail risk."
    
    Recommend the appropriate model for this crisis scenario.
    """
    
    MetaDecisionAgent.print_response(crisis_data)


def test_meta_stable_market():
    """Test en marché stable"""
    print("\n" + "="*80)
    print("TEST 4: Stable Market Scenario")
    print("="*80 + "\n")
    
    stable_data = """
    # Stable Market Analysis
    
    ## Stochastic Model:
    - Ticker: JNJ (Johnson & Johnson - defensive stock)
    - Current: $162.00
    - Volatility: 18.2% (LOW)
    - VaR (95%): $12.50 (7.7% of price)
    - Tight confidence interval: $152 - $174
    
    ## Deterministic Model:
    - Stability: 0.91 (VERY HIGH)
    - Flow: Steady positive +0.021
    - Source/Sink Std: 0.042 (LOW variance)
    - Clear accumulation pattern
    
    ## Consistency:
    - Score: 0.88 (EXCELLENT)
    - Both models show low risk, stable conditions
    - Flow analysis provides clearer directional signal
    
    Make your recommendation for this stable scenario.
    """
    
    MetaDecisionAgent.print_response(stable_data)


def run_all_tests():
    """Exécute tous les tests"""
    print("\n" + "🚀 "*20)
    print("STARTING META DECISION AGENT TEST SUITE")
    print("🚀 "*20)
    
    test_meta_basic()
    test_meta_with_data()
    test_meta_crisis_scenario()
    test_meta_stable_market()
    
    print("\n" + "✅ "*20)
    print("ALL TESTS COMPLETED")
    print("✅ "*20 + "\n")


if __name__ == "__main__":
    print("✅ MetaDecisionAgent (Improved) loaded successfully!")
    
    # Choix du test
    import sys
    if len(sys.argv) > 1:
        test_choice = sys.argv[1]
        if test_choice == "1":
            test_meta_basic()
        elif test_choice == "2":
            test_meta_with_data()
        elif test_choice == "3":
            test_meta_crisis_scenario()
        elif test_choice == "4":
            test_meta_stable_market()
        elif test_choice == "all":
            run_all_tests()
        else:
            print("Usage: python meta_decision_agent.py [1|2|3|4|all]")
    else:
        # Par défaut, lance le test avec données structurées
        test_meta_with_data()