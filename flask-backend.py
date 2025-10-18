# app.py - Flask Backend API
"""
🎯 API Backend pour Market AI - Multi-Agent Analysis System
"""

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import os
import time
import json
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

# Import des agents (à décommenter quand prêt)
# from stochastic_model_agent import StochasticModelAgent
# from deterministic_model_agent import FormatterAgent, MarketFlowTools
# from proof_reasoner_agent import ProofReasonerAgent
# from meta_decision_agent import MetaDecisionAgent
# from market_analyst_agent import MarketAnalystAgent
# from metric_evaluator_agent import MetricEvaluatorAgent

load_dotenv()

app = Flask(__name__, static_folder='frontend/build', static_url_path='')
CORS(app)

# Configuration
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# Créer les dossiers nécessaires
os.makedirs('tmp', exist_ok=True)
os.makedirs('logs', exist_ok=True)
os.makedirs('reports', exist_ok=True)


# ============================================================================
# MOCK DATA PROVIDERS
# ============================================================================

def get_mock_market_data(ticker):
    """Mock data for market analyst"""
    return {
        "ticker": ticker,
        "current_price": 178.50,
        "price_change_6mo": 23.4,
        "mean_daily_return": 0.18,
        "volatility_20d": 28.5,
        "timestamp": datetime.now().isoformat(),
        "news": [
            {"title": "Apple Announces New AI Features", "source": "Reuters", "impact": "Positive catalyst"},
            {"title": "Strong Q3 Earnings Beat Expectations", "source": "Bloomberg", "impact": "Revenue up 12% YoY"},
            {"title": "Supply Chain Improvements Noted", "source": "CNBC", "impact": "Production efficiency gains"},
            {"title": "Analyst Upgrades to Buy Rating", "source": "Morgan Stanley", "impact": "Price target raised to $195"}
        ]
    }


def get_mock_stochastic_results(ticker):
    """Mock data for stochastic model"""
    return {
        "ticker": ticker,
        "model": "GBM",
        "parameters": {
            "lookback": "1 year",
            "horizon_days": 90,
            "n_paths": 2000,
            "seed": 42
        },
        "current_price": 178.50,
        "drift": 0.152,
        "volatility": 0.285,
        "forecast": {
            "median": 191.30,
            "percentile_5": 152.80,
            "percentile_95": 234.60,
            "confidence_interval": [152.80, 234.60]
        },
        "risk_metrics": {
            "var_95": 25.70,
            "var_95_pct": 14.4,
            "es_95": 34.20,
            "es_95_pct": 19.2
        }
    }


def get_mock_deterministic_results(tickers):
    """Mock data for deterministic flow model"""
    return {
        "tickers": tickers,
        "parameters": {
            "period": "6mo",
            "signal_window": 20,
            "friction": 0.05,
            "iterations": 200
        },
        "metrics": {
            "mean_flow": 0.0423,
            "max_flow": 0.0856,
            "source_sink_std": 0.0634,
            "stability": 0.782
        },
        "flow_data": [
            {"ticker": tickers[0], "flow": 0.067, "signal": 0.021, "direction": "inflow"},
            {"ticker": tickers[1] if len(tickers) > 1 else "MSFT", "flow": 0.052, "signal": 0.018, "direction": "inflow"},
            {"ticker": tickers[2] if len(tickers) > 2 else "GOOGL", "flow": -0.018, "signal": -0.008, "direction": "outflow"},
        ],
        "interpretation": {
            "stability_level": "moderately_stable",
            "dominant_flow": "positive",
            "concentration": "balanced"
        }
    }


def get_mock_proof_reasoner_results(ticker):
    """Mock data for proof reasoner"""
    return {
        "ticker": ticker,
        "consistency_score": 0.72,
        "is_consistent": True,
        "comparison": {
            "stability_deterministic": 0.78,
            "expected_stability_from_vol": 0.74,
            "volatility_annualized": 28.5,
            "var_95_pct": 14.4
        },
        "agreements": [
            "Both models indicate positive directional bias",
            "Volatility level aligns with deterministic stability",
            "Risk metrics compatible with stable flow patterns",
            "Both suggest moderate risk environment"
        ],
        "divergences": [
            "Stochastic model shows wider confidence intervals",
            "Deterministic stability slightly higher than expected"
        ],
        "reasoning": "Strong agreement on market direction and risk levels"
    }


def get_mock_meta_decision_results(ticker):
    """Mock data for meta decision"""
    return {
        "ticker": ticker,
        "timestamp": datetime.now().isoformat(),
        "data_availability": {
            "stochastic": True,
            "deterministic": True,
            "consistency_check": True
        },
        "model_quality": {
            "stochastic_score": 8,
            "deterministic_score": 8,
            "consistency_score": 0.72
        },
        "risk_assessment": {
            "level": "MODERATE",
            "factors": [
                "VaR at 14.4% indicates manageable downside",
                "Volatility of 28.5% suggests normal fluctuations",
                "Stability of 0.78 confirms stable conditions"
            ]
        },
        "decision": {
            "recommended_model": "HYBRID",
            "confidence": 78,
            "confidence_level": "High",
            "rationale": "High consistency score (0.72) and strong agreement between models suggest hybrid approach provides most comprehensive insights.",
            "considerations": [
                "Use stochastic confidence intervals for risk management",
                "Leverage deterministic flow for timing confirmation",
                "Monitor consistency score weekly"
            ]
        },
        "action_items": [
            {"priority": "immediate", "action": "Enter positions within 90% confidence interval ($160-$220)"},
            {"priority": "short_term", "action": "Monitor flow stability - alert if drops below 0.70"},
            {"priority": "monitor", "action": "Track consistency score weekly, volatility regime changes"}
        ],
        "caveats": [
            "Analysis based on 6-12 month historical data",
            "Models assume relatively stable market conditions",
            "Extreme events may not be fully captured"
        ]
    }


def get_mock_metric_evaluator_results(ticker):
    """Mock data for metric evaluator"""
    return {
        "ticker": ticker,
        "metrics": {
            "variance": 0.000342,
            "entropy": 5.8234,
            "stability_ratio": 0.7446
        },
        "classification": "moderately_stable",
        "interpretation": "Variance indicates reasonable predictability with some uncertainty"
    }


# ============================================================================
# API ROUTES
# ============================================================================

@app.route('/')
def serve():
    """Serve React frontend"""
    return send_from_directory(app.static_folder, 'index.html')


@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    })


@app.route('/api/agents/status')
def agents_status():
    """Get status of all agents"""
    return jsonify({
        "agents": [
            {"id": "market_analyst", "name": "Market Analyst", "status": "ready", "icon": "📰"},
            {"id": "stochastic", "name": "Stochastic Model", "status": "ready", "icon": "🎲"},
            {"id": "deterministic", "name": "Deterministic Flow", "status": "ready", "icon": "🌊"},
            {"id": "proof_reasoner", "name": "Proof Reasoner", "status": "ready", "icon": "🧩"},
            {"id": "meta_decision", "name": "Meta Decision", "status": "ready", "icon": "🧠"},
            {"id": "metric_evaluator", "name": "Metric Evaluator", "status": "ready", "icon": "📏"}
        ]
    })


@app.route('/api/analysis/market', methods=['POST'])
def analyze_market():
    """Market analyst endpoint"""
    data = request.get_json()
    ticker = data.get('ticker', 'AAPL')
    
    # Simuler un délai de traitement
    time.sleep(2)
    
    result = get_mock_market_data(ticker)
    
    return jsonify({
        "success": True,
        "agent": "market_analyst",
        "data": result
    })


@app.route('/api/analysis/stochastic', methods=['POST'])
def analyze_stochastic():
    """Stochastic model endpoint"""
    data = request.get_json()
    ticker = data.get('ticker', 'AAPL')
    horizon_days = data.get('horizon_days', 90)
    n_paths = data.get('n_paths', 2000)
    
    # Simuler un délai de traitement
    time.sleep(3)
    
    result = get_mock_stochastic_results(ticker)
    result['parameters']['horizon_days'] = horizon_days
    result['parameters']['n_paths'] = n_paths
    
    return jsonify({
        "success": True,
        "agent": "stochastic",
        "data": result
    })


@app.route('/api/analysis/deterministic', methods=['POST'])
def analyze_deterministic():
    """Deterministic flow endpoint"""
    data = request.get_json()
    tickers = data.get('tickers', ['AAPL'])
    
    # Simuler un délai de traitement
    time.sleep(2.5)
    
    result = get_mock_deterministic_results(tickers)
    
    return jsonify({
        "success": True,
        "agent": "deterministic",
        "data": result
    })


@app.route('/api/analysis/proof', methods=['POST'])
def analyze_proof():
    """Proof reasoner endpoint"""
    data = request.get_json()
    ticker = data.get('ticker', 'AAPL')
    
    # Simuler un délai de traitement
    time.sleep(2)
    
    result = get_mock_proof_reasoner_results(ticker)
    
    return jsonify({
        "success": True,
        "agent": "proof_reasoner",
        "data": result
    })


@app.route('/api/analysis/meta', methods=['POST'])
def analyze_meta():
    """Meta decision endpoint"""
    data = request.get_json()
    ticker = data.get('ticker', 'AAPL')
    
    # Simuler un délai de traitement
    time.sleep(1.5)
    
    result = get_mock_meta_decision_results(ticker)
    
    return jsonify({
        "success": True,
        "agent": "meta_decision",
        "data": result
    })


@app.route('/api/analysis/metrics', methods=['POST'])
def analyze_metrics():
    """Metric evaluator endpoint"""
    data = request.get_json()
    ticker = data.get('ticker', 'AAPL')
    
    # Simuler un délai de traitement
    time.sleep(1.5)
    
    result = get_mock_metric_evaluator_results(ticker)
    
    return jsonify({
        "success": True,
        "agent": "metric_evaluator",
        "data": result
    })


@app.route('/api/analysis/full', methods=['POST'])
def analyze_full():
    """Run full analysis with all agents"""
    data = request.get_json()
    ticker = data.get('ticker', 'AAPL')
    additional_tickers = data.get('additional_tickers', [])
    horizon_days = data.get('horizon_days', 90)
    n_paths = data.get('n_paths', 2000)
    
    all_tickers = [ticker] + additional_tickers
    
    # Exécuter tous les agents
    results = {
        "ticker": ticker,
        "timestamp": datetime.now().isoformat(),
        "configuration": {
            "tickers": all_tickers,
            "horizon_days": horizon_days,
            "n_paths": n_paths
        },
        "agents": {}
    }
    
    # Market Analyst
    time.sleep(2)
    results["agents"]["market_analyst"] = get_mock_market_data(ticker)
    
    # Stochastic Model
    time.sleep(3)
    results["agents"]["stochastic"] = get_mock_stochastic_results(ticker)
    
    # Deterministic Flow
    time.sleep(2.5)
    results["agents"]["deterministic"] = get_mock_deterministic_results(all_tickers)
    
    # Proof Reasoner
    time.sleep(2)
    results["agents"]["proof_reasoner"] = get_mock_proof_reasoner_results(ticker)
    
    # Meta Decision
    time.sleep(1.5)
    results["agents"]["meta_decision"] = get_mock_meta_decision_results(ticker)
    
    # Metric Evaluator
    time.sleep(1.5)
    results["agents"]["metric_evaluator"] = get_mock_metric_evaluator_results(ticker)
    
    # Résumé exécutif
    results["executive_summary"] = {
        "current_price": 178.50,
        "price_change": "+23.4%",
        "volatility": "28.5%",
        "stability": 0.78,
        "consistency": 0.72,
        "risk_level": "MODERATE",
        "recommendation": "HYBRID",
        "confidence": 78
    }
    
    return jsonify({
        "success": True,
        "data": results
    })


@app.route('/api/export/report', methods=['POST'])
def export_report():
    """Export analysis report"""
    data = request.get_json()
    ticker = data.get('ticker', 'AAPL')
    format_type = data.get('format', 'markdown')
    
    # Générer le rapport
    report_data = {
        "ticker": ticker,
        "timestamp": datetime.now().isoformat(),
        "format": format_type,
        "content": f"# Market Analysis Report: {ticker}\n\nGenerated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    }
    
    return jsonify({
        "success": True,
        "report": report_data,
        "download_url": f"/api/download/report/{ticker}_{datetime.now().strftime('%Y%m%d')}.{format_type}"
    })


@app.route('/api/tickers/search')
def search_tickers():
    """Search for ticker symbols"""
    query = request.args.get('q', '').upper()
    
    # Liste de tickers populaires
    popular_tickers = [
        {"symbol": "AAPL", "name": "Apple Inc.", "sector": "Technology"},
        {"symbol": "MSFT", "name": "Microsoft Corporation", "sector": "Technology"},
        {"symbol": "GOOGL", "name": "Alphabet Inc.", "sector": "Technology"},
        {"symbol": "AMZN", "name": "Amazon.com Inc.", "sector": "Consumer Cyclical"},
        {"symbol": "NVDA", "name": "NVIDIA Corporation", "sector": "Technology"},
        {"symbol": "TSLA", "name": "Tesla Inc.", "sector": "Automotive"},
        {"symbol": "META", "name": "Meta Platforms Inc.", "sector": "Technology"},
        {"symbol": "AMD", "name": "Advanced Micro Devices", "sector": "Technology"},
        {"symbol": "NFLX", "name": "Netflix Inc.", "sector": "Communication Services"},
        {"symbol": "JPM", "name": "JPMorgan Chase & Co.", "sector": "Financial"},
    ]
    
    if query:
        results = [t for t in popular_tickers if query in t['symbol'] or query in t['name'].upper()]
    else:
        results = popular_tickers
    
    return jsonify({
        "success": True,
        "results": results
    })


@app.errorhandler(404)
def not_found(e):
    return send_from_directory(app.static_folder, 'index.html')


@app.errorhandler(500)
def server_error(e):
    return jsonify({
        "success": False,
        "error": "Internal server error",
        "message": str(e)
    }), 500


# ============================================================================
# WEBSOCKET SUPPORT (Optional - pour streaming en temps réel)
# ============================================================================

# from flask_socketio import SocketIO, emit
# socketio = SocketIO(app, cors_allowed_origins="*")
#
# @socketio.on('start_analysis')
# def handle_analysis(data):
#     ticker = data.get('ticker')
#     # Émettre des mises à jour de progression
#     emit('progress', {'agent': 'market_analyst', 'progress': 0})
#     # ... etc


# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    print("=" * 80)
    print("🚀 Market AI - Flask Backend API")
    print("=" * 80)
    print(f"✅ Server starting on http://localhost:5000")
    print(f"✅ API endpoints available at http://localhost:5000/api")
    print(f"✅ Health check: http://localhost:5000/api/health")
    print("=" * 80)
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        threaded=True
    )
