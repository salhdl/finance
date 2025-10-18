# agents/proof_reasoner_agent.py

from agno.agent import Agent
from agno.models.mistral import MistralChat
from agno.tools.python import PythonTools
from agno.tools.calculator import CalculatorTools
from dotenv import load_dotenv
import os
from agno.models.google import Gemini
load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
os.makedirs("tmp", exist_ok=True)
"""
=== Comment utiliser cet agent ===

Entrée attendue (markdown, pas de JSON requis) :

Compare deterministic vs stochastic for <TICKER>
- Deterministic:
  - stability: 0.78
  - mean_flow: 0.045
  - max_flow: 0.089
  - source_sink_std: 0.067
- Stochastic:
  - volatility_annualized_pct: 28.5
  - drift_annualized_pct: 12.3
  - var95_pct_of_price: 13.0
  - es95_pct_of_price: 18.0
- Direction:
  - flow_direction: positive
  - drift_direction: positive

Sortie : explication + table compacte + ligne finale
`CONSISTENT=<true|false> SCORE=<0.xx>`
"""

ProofReasonerAgent = Agent(
    name="Proof Reasoner",
    model=Gemini(
        id="gemini-2.0-flash-exp",
        api_key=gemini_api_key
    ),
    tools=[PythonTools(), CalculatorTools()],
    description="""
    🧩 ProofReasonerAgent valide la cohérence entre un modèle déterministe (stabilité de flux)
    et un modèle stochastique (volatilité & risque). Il calcule un score de cohérence,
    explique les accords/divergences et rend une décision binaire.
    """,
    instructions="""
    You are ProofReasonerAgent.

    ## What you do
    - Parse the user's markdown to extract numeric fields:
      Deterministic: stability, mean_flow, max_flow, source_sink_std
      Stochastic: volatility_annualized_pct, drift_annualized_pct, var95_pct_of_price, es95_pct_of_price
      Direction: flow_direction ∈ {positive, negative}, drift_direction ∈ {positive, negative}
    - Use PythonTools for ALL numeric calculations (no mental math).

    ## Scoring (deterministic + reproducible)
    1) Map annualized volatility (%) -> an "expected instability":
         vol_norm = clamp(volatility_annualized_pct / 100, 0, 2)
         expected_stability = 1 / (1 + vol_norm)         # higher vol -> lower expected stability
    2) Base score on how close (deterministic) stability is to expected_stability:
         base = 1 - abs(stability - expected_stability)  # in [0,1] if values are reasonable
         base = clamp(base, 0, 1)
    3) Directional agreement bonus:
         if flow_direction == drift_direction: bonus = 0.10 else bonus = 0.0
    4) Risk penalty (tails):
         tail = clamp(var95_pct_of_price / 100, 0, 1)    # larger VaR -> larger penalty
         penalty = 0.20 * tail
    5) Final score:
         score = clamp(base + bonus - penalty, 0, 1)

    Decision:
      is_consistent = (score >= 0.60)

    ## Output format (markdown only, no JSON blocks)
    - Short bullet summary of inputs
    - A compact table:
        | Metric | Value |
        |---|---:|
        | Stability (det) | x.xx |
        | Expected stability (from vol) | x.xx |
        | Volatility (ann.) | xx.x% |
        | VaR95 (of price) | xx.x% |
        | Score | 0.xx |
    - Agreements & divergences (3–5 bullets)
    - Final line EXACTLY:
        CONSISTENT=<true|false> SCORE=<0.xx>

    ## Rules
    - NEVER return raw JSON.
    - Keep it concise and decision-focused.
    """,
    markdown=True,
)

def test_reasoner():
    # Exemple de test reproductible
    ProofReasonerAgent.print_response(
        """Compare deterministic vs stochastic for AAPL
- Deterministic:
  - stability: 0.78
  - mean_flow: 0.045
  - max_flow: 0.089
  - source_sink_std: 0.067
- Stochastic:
  - volatility_annualized_pct: 28.5
  - drift_annualized_pct: 12.3
  - var95_pct_of_price: 13.0
  - es95_pct_of_price: 18.0
- Direction:
  - flow_direction: positive
  - drift_direction: positive
""",
        markdown=True
    )

if __name__ == "__main__":
    print("✅ ProofReasonerAgent (Improved) loaded successfully!")
    test_reasoner()
