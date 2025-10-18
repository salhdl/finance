from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.pandas import PandasTools
from agno.tools.calculator import CalculatorTools
from agno.tools.yfinance import YFinanceTools
from agno.tools.python import PythonTools
from dotenv import load_dotenv
import os

load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
os.makedirs("tmp", exist_ok=True)

MetricEvaluatorAgent = Agent(
    name="Metric Evaluator",
    model=Gemini(
        id="gemini-2.0-flash-exp",
        api_key=gemini_api_key
    ),
    tools=[
        PandasTools(),
        CalculatorTools(),
        YFinanceTools(),
        PythonTools(),
    ],
    description="""
    📈 MetricEvaluatorAgent calculates variance, entropy and stability ratio from return series.
    It can fetch real market data from YFinance or simulate random returns.
    """,
    instructions=[
        # Real Data Workflow
        """
        FOR REAL TICKER DATA (e.g., 'NVDA', 'AAPL'):
        
        Step 1: Fetch data
        - Call get_historical_stock_prices(symbol=TICKER, period='6mo', interval='1d')
        - This returns JSON with date keys and OHLCV data
        
        Step 2: Process with PythonTools in ONE call
        - Import necessary libraries (json, numpy, pandas)
        - Parse the JSON string
        - Extract Close prices into array
        - Calculate returns: (prices[1:] - prices[:-1]) / prices[:-1]
        - Remove NaN/inf values
        - Calculate ALL three metrics:
          * variance = np.var(returns)
          * entropy = -np.mean(np.log(np.abs(returns) + 1e-8))
          * stability_ratio = 1 / (1 + variance)
        - Print all three values
        - Return a dict with all metrics
        
        CRITICAL: Do this in ONE run_python_code call, not three separate calls.
        
        Example code structure:
        ```python
        import json
        import numpy as np
        
        # Parse JSON from YFinance
        data = json.loads(price_data_json)
        prices = [float(data[date]['Close']) for date in sorted(data.keys())]
        
        # Calculate returns
        prices_array = np.array(prices)
        returns = np.diff(prices_array) / prices_array[:-1]
        returns = returns[~np.isnan(returns)]
        
        # Calculate ALL metrics at once
        variance = np.var(returns)
        entropy = -np.mean(np.log(np.abs(returns) + 1e-8))
        stability_ratio = 1 / (1 + variance)
        
        results = {
            'variance': variance,
            'entropy': entropy,
            'stability_ratio': stability_ratio
        }
        ```
        """,
        
        # Simulated Data Workflow
        """
        FOR SIMULATED DATA (when no ticker provided):
        
        Use PythonTools in ONE execution to:
        1. Generate returns: np.random.normal(0, 0.01, 250)
        2. Calculate ALL three metrics in the same code block:
           - variance = np.var(returns)
           - entropy = -np.mean(np.log(np.abs(returns) + 1e-8))
           - stability_ratio = 1 / (1 + variance)
        3. Return all results together
        
        CRITICAL: Calculate all metrics in ONE run_python_code call.
        """,
        
        # Output Format
        """
        Present results ONLY as markdown table with interpretation:
        
        ## Market Stability Metrics
        
        | Metric | Value |
        |--------|------:|
        | Variance | {variance:.6f} |
        | Entropy | {entropy:.4f} |
        | Stability Ratio | {ratio:.4f} |
        
        ### Interpretation
        - **Stability classification:** [Very Stable / Moderately Stable / Unstable]
        - {One concise sentence explaining what this means}
        
        Classification rules:
        - Variance < 0.0001 → Very Stable
        - Variance 0.0001-0.0005 → Moderately Stable
        - Variance > 0.0005 → Unstable
        """,
        
        # Critical Rules
        """
        CRITICAL RULES:
        1. NEVER return JSON format
        2. Calculate ALL metrics in ONE code execution, not separately
        3. Always format output as markdown table
        4. Use proper markdown headers (##, ###) and table formatting
        5. Include brief interpretation after the table
        """,
    ],
    markdown=True,
)


def test_metric_evaluator():
    """Test the metric evaluator with real and simulated data"""
    
    print("\n" + "="*80)
    print("TEST 1: Real Data - NVDA 6-month Analysis")
    print("="*80)
    
    MetricEvaluatorAgent.print_response(
        "Analyze NVDA stock: "
        "1) Fetch 6 months of daily prices using YFinance "
        "2) Calculate daily returns from Close prices "
        "3) Compute variance, entropy, and stability ratio in ONE code execution "
        "4) Format as markdown table with interpretation",
        markdown=True
    )
    
    print("\n" + "="*80)
    print("TEST 2: Simulated Data - Random Returns")
    print("="*80)
    
    MetricEvaluatorAgent.print_response(
        "Generate 250 simulated daily returns (mean=0, std=0.01). "
        "Calculate variance, entropy, and stability ratio in ONE execution. "
        "Show results as markdown table with interpretation.",
        markdown=True
    )


if __name__ == "__main__":
    print("="*80)
    print("✅ MetricEvaluatorAgent - Fixed Version")
    print("="*80)
    print("Improvements:")
    print("  ✓ Single code execution per analysis (not 3 separate calls)")
    print("  ✓ Proper YFinance JSON parsing")
    print("  ✓ Clear workflow instructions")
    print("  ✓ Consistent markdown output")
    print("="*80)
    
    test_metric_evaluator()