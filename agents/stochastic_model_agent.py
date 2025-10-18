# agents/stochastic_model_agent.py
from agno.agent import Agent
from agno.models.mistral import MistralChat
from agno.tools.python import PythonTools
from agno.tools.calculator import CalculatorTools
from agno.tools.pandas import PandasTools
from agno.tools.yfinance import YFinanceTools
from dotenv import load_dotenv
import os
from agno.models.google import Gemini

load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
os.makedirs("tmp", exist_ok=True)

StochasticModelAgent = Agent(
    name="Stochastic Model",
    model=Gemini(
        id="gemini-2.0-flash-exp",
        api_key=gemini_api_key
    ),
    tools=[
        PythonTools(), 
        CalculatorTools(),
        PandasTools(),
        YFinanceTools(),
    ],
    description="""
    🎲 StochasticModelAgent simulates price trajectories via SDE (GBM or OU),
    using historical data from Yahoo Finance, then summarizes results in markdown.
    """,
    instructions=[
        # Core output format
        "ALWAYS return a complete markdown response. NEVER return empty responses.",
        "NEVER return JSON. Use clean markdown with headings, paragraphs, and tables.",
        
        # Step-by-step process
        "Follow this exact workflow:",
        "1. Fetch historical data using YFinanceTools.get_historical_stock_prices()",
        "2. Calculate log returns and estimate parameters",
        "3. Run Monte Carlo simulation",
        "4. Calculate statistics and risk metrics",
        "5. Format results in markdown",
        
        # Data fetching
        "When given a ticker, use: YFinanceTools.get_historical_stock_prices(symbol='TICKER', period='1y', interval='1d')",
        "Extract the 'Close' column from the returned DataFrame.",
        
        # Parameter estimation for GBM
        "For GBM model:",
        "- Calculate log returns: r_t = ln(Close_t / Close_{t-1})",
        "- Remove NaN values",
        "- Annualized drift: mu = mean(r_t) * 252",
        "- Annualized volatility: sigma = std(r_t) * sqrt(252)",
        
        # GBM Simulation
        "Simulate GBM using this Python code structure:",
        """
            import numpy as np
            import pandas as pd

            # Set seed if provided
            np.random.seed(seed)

            # Get current price
            S0 = close_prices.iloc[-1]

            # Time parameters
            dt = 1/252  # daily steps
            T = horizon_days
            n_steps = T
            n_paths = paths

            # Initialize price array
            prices = np.zeros((n_steps + 1, n_paths))
            prices[0] = S0

            # Simulate GBM
            for t in range(1, n_steps + 1):
                Z = np.random.standard_normal(n_paths)
                prices[t] = prices[t-1] * np.exp((mu - 0.5*sigma**2)*dt + sigma*np.sqrt(dt)*Z)

            # Extract final prices
            final_prices = prices[-1]
        """,
        
        # Calculate metrics
        "Calculate these metrics from final_prices:",
        "- Median price at horizon",
        "- 5th percentile (downside scenario)",
        "- 95th percentile (upside scenario)",
        "- VaR95 (Value at Risk): S0 - percentile_5",
        "- ES95 (Expected Shortfall): mean of losses worse than VaR",
        
        # Output format
        """
Use this exact markdown template:

# {TICKER} — Stochastic Forecast (GBM)

**Parameters:**
- Lookback Period: {period}
- Forecast Horizon: {days} days
- Number of Paths: {n_paths}
- Current Price: ${S0:.2f}

**Estimated Parameters:**
- Annualized Drift (μ): {mu:.2%}
- Annualized Volatility (σ): {sigma:.2%}

## Simulation Results

| Metric | Value |
|--------|------:|
| Current Price | ${S0:.2f} |
| Median @ Horizon | ${median:.2f} |
| 5th Percentile | ${p5:.2f} |
| 95th Percentile | ${p95:.2f} |
| 95% Confidence Interval | ${p5:.2f} - ${p95:.2f} |
| VaR (95%) | ${var95:.2f} |
| ES (95%) | ${es95:.2f} |

## Key Insights

- The historical volatility of {sigma:.1%} suggests {interpretation of vol}
- The drift of {mu:.1%} indicates {interpretation of drift}
- Over {days} days, prices could range from ${p5:.2f} to ${p95:.2f}
- Maximum expected loss (VaR95): ${var95:.2f} ({var_pct:.1%} of current price)
        """,
        
        # Error handling
        "If any step fails, explain what went wrong and show the error message.",
        "Always provide a response, even if partial results are available.",
    ],
    markdown=True,
)

def test_stochastic():
    """Test the stochastic model agent"""
    print("\n" + "="*80)
    print("Testing StochasticModelAgent with NVDA")
    print("="*80 + "\n")
    
    response = StochasticModelAgent.print_response(
        "Analyze NVDA stock using GBM model. "
        "Use 1 year lookback period, 90 day forecast horizon, and 2000 simulation paths. "
        "Set random seed to 42 for reproducibility. "
        "Fetch data from Yahoo Finance, estimate drift and volatility from log returns, "
        "run Monte Carlo simulation, and provide complete results in markdown format."
    )
    
    print("\n" + "="*80)
    print("Test completed")
    print("="*80 + "\n")

if __name__ == "__main__":
    print("✅ StochasticModelAgent loaded successfully!")
    test_stochastic()