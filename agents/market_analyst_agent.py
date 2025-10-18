# agents/market_analyst_agent.py
from agno.agent import Agent
from agno.models.mistral import MistralChat

# Gemini (Google) – utilisé si disponible, sinon fallback Mistral
try:
    from agno.models.google.gemini import Gemini
    HAS_GEMINI = True
except Exception:
    HAS_GEMINI = False

from agno.tools.pandas import PandasTools
from agno.tools.yfinance import YFinanceTools
from agno.tools.file import FileTools
from agno.tools.financial_datasets import FinancialDatasetsTools

from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv()

# Assure le dossier pour SQLite/mémoires
os.makedirs("tmp", exist_ok=True)
os.makedirs("documents/market_data", exist_ok=True)

# 🔑 Récupère les clés d'API
gemini_api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
mistral_api_key = os.getenv("MISTRAL_API_KEY")
financial_datasets_key = os.getenv("FINANCIAL_DATASETS_API_KEY")

# 🧠 Modèle principal: Gemini si dispo, sinon Mistral
if HAS_GEMINI and gemini_api_key:
    primary_model = Gemini(
        id="gemini-2.0-flash-exp",
        api_key=gemini_api_key,
        temperature=0.2,
        max_output_tokens=2048,
    )
elif mistral_api_key:
    primary_model = MistralChat(
        id="mistral-small-latest",
        api_key=mistral_api_key
    )
else:
    raise RuntimeError("Aucun LLM configuré. Définis MISTRAL_API_KEY ou GOOGLE_API_KEY/GEMINI_API_KEY dans .env")

# 🔍 Configure tools
tools_list = [
    FileTools(base_dir=Path("documents/market_data")),
    YFinanceTools(),
    PandasTools(),
]

# Add FinancialDatasetsTools if API key available
if financial_datasets_key:
    tools_list.append(FinancialDatasetsTools(api_key=financial_datasets_key))
    print("✅ FinancialDatasetsTools configured (includes news)")
else:
    print("⚠️ FINANCIAL_DATASETS_API_KEY not found - news and advanced features unavailable")
    print("   Sign up at: https://financialdatasets.ai")

MarketAnalystAgent = Agent(
    name="Market Analyst",
    model=primary_model,
    tools=tools_list,
    description="""
    🧠 MarketAnalystAgent : collecte et prépare des insights marché en markdown (sans JSON).
    Utilise Yahoo Finance pour l'historique, calcule rendements & vol 20j, et peut résumer l'actualité.
    """,
    instructions=[
        # 🔒 Rendu
        "NEVER return JSON. Do not wrap results in code blocks containing JSON.",
        "Use clear markdown only: headings, short paragraphs, bullet points, and at most two compact tables.",
        
        # 📈 YFinance orchestration for price data
        "When given a ticker, first call get_current_stock_price to get the latest price.",
        "Then call get_historical_stock_prices with period='6mo' and interval='1d'.",
        "Compute daily returns using pandas: df['Close'].pct_change(), then dropna().",
        "Compute 20-day rolling volatility: df['returns'].rolling(20).std().",
        "Annualize volatility by multiplying by sqrt(252).",
        
        # 🛡️ Pandas hygiene (évite bugs)
        "Do not use pd.read_json on literal strings.",
        "Do not call df.index() with parentheses; use df.index directly.",
        "Do not use DataFrame.shift(columns=...); operate on Series directly.",
        "Always handle missing data with dropna() after computing returns.",
        
        # 📰 News handling with FinancialDatasetsTools
        "For company news: use get_news with the ticker symbol (e.g., get_news(ticker='AAPL', limit=5)).",
        "For sector/market news: use get_news without ticker filter (e.g., get_news(limit=10)) and filter by relevance.",
        "When presenting news:",
        "  - Deduplicate by title if needed",
        "  - Select top 4 most relevant items",
        "  - Format as: **Title** — Source — [Link if available] — *one-line impact summary*",
        "If get_news is unavailable, acknowledge and focus on financial metrics.",
        
        # 💰 Financial metrics (if FinancialDatasetsTools available)
        "For deeper analysis, you can use:",
        "  - get_financial_metrics: key ratios, P/E, margins, ROE",
        "  - get_earnings: EPS estimates vs actuals",
        "  - get_company_info: sector, industry, business description",
        "  - get_insider_trades: recent insider activity signals",
        
        # 📋 Contenu minimal toujours présent
        "Always provide: latest price (with timestamp), a brief trend comment, and 1–3 key metrics.",
        "Calculate and present:",
        "  - Mean daily return over lookback period",
        "  - 20-day rolling volatility (annualized)",
        "  - Total price change % over lookback period",
        
        # 🧩 Modèle d'output
        """
        Output template (markdown only):

        # <TICKER> — Market Snapshot
        - **Latest price:** $X.XX (YYYY-MM-DD HH:MM)
        - **Trend (6mo):** [up/down/sideways] X.X%
        - **Highlights:** • volatility: X.X% • mean return: +/-X.XX% • [other key metric]

        | Metric | Value |
        |---|---:|
        | Current Price | $X.XX |
        | Price Change (6mo) | +/-X.XX% |
        | Mean Daily Return | +/-X.XX% |
        | Volatility (20D, annualized) | X.XX% |

        ## Analysis
        - Brief interpretation of price action and volatility
        - Note any significant patterns or trends
        - 2-3 sentences maximum

        ## Latest News (if available)
        - **Headline** — Source — *Why it matters: brief impact explanation*
        - **Headline** — Source — *Why it matters: brief impact explanation*
        - (max 4 items)
        
        ## Financial Metrics (if requested)
        [Optional deeper metrics from get_financial_metrics or get_earnings]
        """
    ],
    markdown=True,
    debug_mode=True,
)


def test_market_analyst():
    """Test the market analyst agent with various queries"""
    
    print("\n" + "="*80)
    print("TEST 1: AAPL Complete Analysis (Price + News)")
    print("="*80)
    
    MarketAnalystAgent.print_response(
        "Analyze AAPL: get current price, 6 months of daily history, "
        "compute returns and volatility, and get the latest 4 news items. "
        "Provide a complete market snapshot in markdown.",
        markdown=True
    )
    
    print("\n" + "="*80)
    print("TEST 2: Semiconductor Sector News & Context")
    print("="*80)
    
    MarketAnalystAgent.print_response(
        "Semiconductor sector analysis: Get latest news about semiconductors, "
        "chip manufacturers, and policy updates. Focus on NVDA as a representative stock. "
        "Include price data and recent news in markdown format.",
        markdown=True
    )
    
    print("\n" + "="*80)
    print("TEST 3: Quick Price Check (No News)")
    print("="*80)
    
    MarketAnalystAgent.print_response(
        "Quick TSLA snapshot: current price and 3-month volatility. Markdown table only.",
        markdown=True
    )


if __name__ == "__main__":
    print("="*80)
    print("🚀 MarketAnalystAgent with FinancialDatasetsTools")
    print("="*80)
    print(f"✅ Model: {primary_model.id}")
    print(f"✅ Tools loaded: {len(tools_list)}")
    print(f"   - FileTools: ✓")
    print(f"   - YFinanceTools: ✓")
    print(f"   - PandasTools: ✓")
    print(f"   - FinancialDatasetsTools: {'✓ (news available)' if financial_datasets_key else '✗ (set FINANCIAL_DATASETS_API_KEY)'}")
    print("="*80)
    
    if not financial_datasets_key:
        print("\n⚠️  To enable news and advanced features:")
        print("   1. Sign up at: https://financialdatasets.ai")
        print("   2. Add to .env: FINANCIAL_DATASETS_API_KEY=your_key_here")
        print("   3. Agent will still work with price data only\n")
    
    test_market_analyst()