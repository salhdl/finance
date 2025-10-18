# agents/deterministic_model_agent_v2.py
# Hybrid: the tool calcule, l'agent formate (markdown only)

from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.yfinance import YFinanceTools
from agno.tools import Toolkit
from dotenv import load_dotenv
import os
import json
import numpy as np

load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
os.makedirs("tmp", exist_ok=True)


# --------------------------- Custom TOOLKIT --------------------------- #
class MarketFlowTools(Toolkit):
    """
    Toolkit exposant un outil 'market_flow_compute' que l'agent peut appeler.
    Il télécharge 6 mois de prix (1d) via YFinanceTools et calcule :
      - signal 20j (moyenne des rendements)
      - z-score cross-sectionnel (potentiel d'imbalance)
      - diffusion 1D avec friction
      - métriques: mean_flow, max_flow, source_sink_std, stability
    Retourne un dict (interne à l'agent); l'agent formate ensuite en markdown.
    """

    def __init__(self):
        super().__init__(name="market_flow_tools", tools=[self.market_flow_compute])

    # <- outil exposé
    def market_flow_compute(
        self,
        tickers: list[str] | None = None,
        period: str = "6mo",
        interval: str = "1d",
        signal_window: int = 20,
        dt: float = 0.1,
        friction: float = 0.05,
        iterations: int = 200,
    ) -> dict:
        """
        Compute deterministic market-flow on a ticker universe.

        Args:
            tickers: liste de tickers (par défaut: ['AAPL','AMZN','MSFT','NVDA'])
            period, interval: paramètres Yahoo Finance
            signal_window: nb de jours pour la moyenne des rendements
            dt, friction, iterations: paramètres du schéma de diffusion

        Returns:
            dict avec:
              - tickers (ordonnés alpha)
              - mean_flow, max_flow, source_sink_std, stability (floats)
              - capital_flow (liste de floats)
              - signals (liste de floats)
              - imbalance (liste de floats, z-scores)
        """
        if not tickers or len(tickers) == 0:
            tickers = ["AAPL", "AMZN", "MSFT", "NVDA"]

        # ordre stable: grille 1D
        tickers = sorted(list(set(tickers)))

        yf = YFinanceTools()
        all_data = []
        for t in tickers:
            # Appel direct au toolkit Yahoo Finance
            raw = yf.get_historical_stock_prices(symbol=t, period=period, interval=interval)
            data = json.loads(raw)
            all_data.append(data)

        # calcul du signal: moyenne des rendements des 'signal_window' derniers jours
        signals = []
        for data in all_data:
            if not data:
                signals.append(0.0)
                continue
            # les clés sont des timestamps ms -> tri numérique
            dates = sorted(data.keys(), key=lambda x: int(x))
            closes = np.array([float(data[d]["Close"]) for d in dates], dtype=float)
            # besoin d'au moins signal_window + 1 points
            if closes.size < signal_window + 1:
                signals.append(0.0)
                continue
            rets = np.diff(closes) / closes[:-1]
            # si moins de 'signal_window' rendements: on prend ce qu'on a
            last = rets[-signal_window:] if rets.size >= signal_window else rets
            signals.append(float(np.mean(last)))

        # z-score manuel (évite SciPy)
        sig = np.array(signals, dtype=float)
        mu = float(np.mean(sig)) if sig.size else 0.0
        sd = float(np.std(sig)) if sig.size else 1.0
        if sd == 0.0:
            imbalance = np.zeros_like(sig)
        else:
            imbalance = (sig - mu) / sd

        # diffusion simple sur une grille 1D (indices de tickers)
        n = len(tickers)
        flow = np.zeros(n, dtype=float)

        for _ in range(int(iterations)):
            # gradient du potentiel d'imbalance
            grad = np.zeros(n, dtype=float)
            if n >= 2:
                grad[0] = imbalance[1] - imbalance[0]
                grad[-1] = imbalance[-1] - imbalance[-2]
            for i in range(1, n - 1):
                grad[i] = 0.5 * (imbalance[i + 1] - imbalance[i - 1])

            # laplacien (diffusion) avec bords réfléchissants
            lap = np.zeros(n, dtype=float)
            if n >= 2:
                lap[0] = flow[1] - flow[0]
                lap[-1] = flow[-2] - flow[-1]
            for i in range(1, n - 1):
                lap[i] = flow[i + 1] - 2 * flow[i] + flow[i - 1]

            # update explicite
            flow += dt * (-grad + friction * lap)

        # métriques
        mean_flow = float(np.mean(np.abs(flow))) if n else 0.0
        max_flow = float(np.max(np.abs(flow))) if n else 0.0
        divergence = np.diff(flow) if n >= 2 else np.array([0.0])
        source_sink_std = float(np.std(divergence))
        stability = float(1.0 / (1.0 + source_sink_std + max_flow))

        return {
            "tickers": tickers,
            "mean_flow": mean_flow,
            "max_flow": max_flow,
            "source_sink_std": source_sink_std,
            "stability": stability,
            "capital_flow": flow.tolist(),
            "signals": sig.tolist(),
            "imbalance": imbalance.tolist(),
            "params": {
                "period": period,
                "interval": interval,
                "signal_window": signal_window,
                "dt": dt,
                "friction": friction,
                "iterations": iterations,
            },
        }


# --------------------------- Formatter Agent --------------------------- #
FormatterAgent = Agent(
    name="Market Flow Formatter",
    model=Gemini(id="gemini-2.5-flash", api_key=gemini_api_key),
    tools=[
        MarketFlowTools(),   # <- notre toolkit custom
        YFinanceTools(),     # utile si tu veux aussi récupérer un prix courant ensuite
    ],
    description="Formats market-flow results in clean markdown (no JSON).",
    instructions=[
        # Pas de JSON dans la réponse finale
        "Do NOT return JSON. Write plain markdown only.",
        "If you call tools, format their outputs into a single concise markdown snapshot.",
        "Avoid ASCII boxes. Use headings, bullets, and one compact table.",
        # Template
        "# Deterministic Market-Flow — Snapshot",
        "- **Universe:** <tickers ordered alphabetically>",
        "- **Lookback:** 6 months • **Signal:** 20d mean • **Friction:** 0.05 • **Iterations:** 200",
        "",
        "| Metric | Value |",
        "|---|---:|",
        "| Mean capital flow | <mean_flow> |",
        "| Max capital flow | <max_flow> |",
        "| Liquidity source/sink (std) | <source_sink_std> |",
        "| Market flow stability | <stability> |",
        "",
        "## Interpretation",
        "- Identify which names attract capital (positive flow) vs provide capital (negative).",
        "- Comment on stability: >0.9 = stable, <0.5 = volatile.",
        "- Note any flow concentration.",
    ],
    markdown=True,
)


def test_deterministic_v2():
    print("=" * 80)
    print("✅ Agent will call the tool and then format the results (markdown only)")
    print("=" * 80)

    # On laisse l'agent appeler l'outil lui-même :
    FormatterAgent.print_response(
        "Run market_flow_compute on tickers: AAPL, AMZN, MSFT, NVDA. "
        "Then format the results using the template. Markdown only, no JSON."
    )


if __name__ == "__main__":
    print("=" * 80)
    print("🚀 Deterministic Market Flow - Agent + Tool")
    print("=" * 80)
    test_deterministic_v2()
