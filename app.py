# app.py
"""
🌐 Market Intelligence Web Application
Flask frontend for the multi-agent market analysis system
"""

from flask import Flask, render_template, request, jsonify, Response, stream_with_context
from flask_cors import CORS
import json
import os
from datetime import datetime
import markdown
from pathlib import Path

# Import the agent team
from team_market_model import (
    MarketIntelligenceTeam,
    analyze_ticker,
    compare_tickers,
    quick_check
)

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configuration
app.config['SECRET_KEY'] = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload

# Ensure directories exist
os.makedirs("reports", exist_ok=True)
os.makedirs("static/css", exist_ok=True)
os.makedirs("templates", exist_ok=True)


# ======================== ROUTES ========================

@app.route('/')
def index():
    """Main dashboard"""
    return render_template('index.html')


@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """
    Analyze a single ticker
    
    Request JSON:
    {
        "ticker": "NVDA",
        "analysis_type": "comprehensive",  // or "quick"
        "save_report": true
    }
    
    Returns:
    {
        "status": "success",
        "ticker": "NVDA",
        "report_markdown": "...",
        "report_html": "...",
        "timestamp": "2025-10-13T10:30:00",
        "report_path": "reports/NVDA_intelligence_report.md"
    }
    """
    try:
        data = request.get_json()
        ticker = data.get('ticker', '').upper().strip()
        analysis_type = data.get('analysis_type', 'comprehensive')
        save_report = data.get('save_report', True)
        
        if not ticker:
            return jsonify({
                'status': 'error',
                'message': 'Ticker symbol is required'
            }), 400
        
        # Run analysis
        if analysis_type == 'quick':
            report_md = quick_check(ticker)
        else:
            report_md = analyze_ticker(ticker, save_report=save_report)
        
        # Convert markdown to HTML
        report_html = markdown.markdown(
            report_md,
            extensions=['tables', 'fenced_code', 'codehilite']
        )
        
        # Prepare response
        result = {
            'status': 'success',
            'ticker': ticker,
            'report_markdown': report_md,
            'report_html': report_html,
            'timestamp': datetime.now().isoformat(),
            'analysis_type': analysis_type
        }
        
        if save_report:
            result['report_path'] = f"reports/{ticker}_intelligence_report.md"
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/compare', methods=['POST'])
def api_compare():
    """
    Compare multiple tickers
    
    Request JSON:
    {
        "tickers": ["AAPL", "MSFT", "GOOGL"]
    }
    
    Returns comparative analysis
    """
    try:
        data = request.get_json()
        tickers = data.get('tickers', [])
        
        if not tickers or len(tickers) < 2:
            return jsonify({
                'status': 'error',
                'message': 'At least 2 tickers are required for comparison'
            }), 400
        
        # Clean and validate tickers
        tickers = [t.upper().strip() for t in tickers if t.strip()]
        
        # Run comparison
        report_md = compare_tickers(tickers)
        
        # Convert to HTML
        report_html = markdown.markdown(
            report_md,
            extensions=['tables', 'fenced_code', 'codehilite']
        )
        
        return jsonify({
            'status': 'success',
            'tickers': tickers,
            'report_markdown': report_md,
            'report_html': report_html,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/stream/analyze', methods=['POST'])
def api_stream_analyze():
    """
    Stream analysis results in real-time (Server-Sent Events)
    
    Request JSON:
    {
        "ticker": "NVDA"
    }
    """
    data = request.get_json()
    ticker = data.get('ticker', '').upper().strip()
    
    if not ticker:
        return jsonify({
            'status': 'error',
            'message': 'Ticker symbol is required'
        }), 400
    
    def generate():
        """Generate SSE stream"""
        try:
            # Send start event
            yield f"data: {json.dumps({'type': 'start', 'ticker': ticker})}\n\n"
            
            # Run analysis with streaming
            prompt = (
                f"Conduct a comprehensive market intelligence analysis on {ticker}. "
                f"Follow the complete 5-phase workflow."
            )
            
            # Stream response chunks
            response = MarketIntelligenceTeam.print_response(
                prompt,
                stream=True
            )
            
            # Send chunks
            for chunk in response:
                if chunk:
                    yield f"data: {json.dumps({'type': 'chunk', 'content': chunk})}\n\n"
            
            # Send completion
            yield f"data: {json.dumps({'type': 'complete'})}\n\n"
        
        except Exception as e:
            yield f"data: {json.dumps({'type': 'error', 'message': str(e)})}\n\n"
    
    return Response(
        stream_with_context(generate()),
        mimetype='text/event-stream',
        headers={
            'Cache-Control': 'no-cache',
            'X-Accel-Buffering': 'no'
        }
    )


@app.route('/api/reports')
def api_list_reports():
    """
    List all saved reports
    
    Returns:
    {
        "reports": [
            {
                "filename": "NVDA_intelligence_report.md",
                "ticker": "NVDA",
                "timestamp": "2025-10-13T10:30:00",
                "size": 12345
            },
            ...
        ]
    }
    """
    try:
        reports_dir = Path("reports")
        reports = []
        
        if reports_dir.exists():
            for report_file in reports_dir.glob("*_intelligence_report.md"):
                stat = report_file.stat()
                ticker = report_file.stem.replace("_intelligence_report", "")
                
                reports.append({
                    'filename': report_file.name,
                    'ticker': ticker,
                    'timestamp': datetime.fromtimestamp(stat.st_mtime).isoformat(),
                    'size': stat.st_size,
                    'path': str(report_file)
                })
        
        # Sort by timestamp (newest first)
        reports.sort(key=lambda x: x['timestamp'], reverse=True)
        
        return jsonify({
            'status': 'success',
            'reports': reports,
            'count': len(reports)
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/api/report/<ticker>')
def api_get_report(ticker):
    """
    Get a specific saved report
    
    Returns the markdown and HTML version of the report
    """
    try:
        ticker = ticker.upper()
        report_path = Path(f"reports/{ticker}_intelligence_report.md")
        
        if not report_path.exists():
            return jsonify({
                'status': 'error',
                'message': f'Report not found for {ticker}'
            }), 404
        
        with open(report_path, 'r') as f:
            report_md = f.read()
        
        report_html = markdown.markdown(
            report_md,
            extensions=['tables', 'fenced_code', 'codehilite']
        )
        
        return jsonify({
            'status': 'success',
            'ticker': ticker,
            'report_markdown': report_md,
            'report_html': report_html,
            'timestamp': datetime.fromtimestamp(report_path.stat().st_mtime).isoformat()
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'agents': {
            'market_analyst': True,
            'stochastic_model': True,
            'deterministic_model': True,
            'metric_evaluator': True,
            'proof_reasoner': True,
            'meta_decision': True
        }
    })


# ======================== ERROR HANDLERS ========================

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'status': 'error',
        'message': 'Resource not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'status': 'error',
        'message': 'Internal server error'
    }), 500


# ======================== CLI COMMANDS ========================

@app.cli.command()
def init():
    """Initialize the application"""
    print("🚀 Initializing Market Intelligence System...")
    
    # Create directories
    os.makedirs("reports", exist_ok=True)
    os.makedirs("static/css", exist_ok=True)
    os.makedirs("templates", exist_ok=True)
    os.makedirs("tmp", exist_ok=True)
    
    print("✅ Directories created")
    print("✅ System ready!")


if __name__ == '__main__':
    print("="*80)
    print("🌐 MARKET INTELLIGENCE WEB APPLICATION")
    print("="*80)
    print("📊 Multi-Agent System: ACTIVE")
    print("🔧 Flask Server: STARTING")
    print("="*80 + "\n")
    
    # Development server
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        threaded=True
    )