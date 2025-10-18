# main.py
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn
import random
import datetime

app = FastAPI(title="AI Finance Agents Dashboard – Complete Edition")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# ======================================================
# 🧮 UTILITAIRES GÉNÉRIQUES
# ======================================================
def fake_chart_data():
    """Génère des séries temporelles simulées."""
    days = [f"J{d}" for d in range(1, 31)]
    base = random.uniform(280, 340)
    prices = [round(base + random.uniform(-5, 5) + d * random.uniform(-0.3, 0.4), 2) for d in range(30)]
    vols = [round(random.uniform(0.2, 0.5), 2) for _ in range(30)]
    flows = [round(random.uniform(-0.05, 0.08), 3) for _ in range(30)]
    return {"days": days, "prices": prices, "vols": vols, "flows": flows}

def risk_level(var, vol, stab):
    """Calcule un risque global."""
    score = var / 20 + vol / 50 + (1 - stab)
    if score < 1.3:
        return "🟢 Low"
    elif score < 1.8:
        return "🟡 Moderate"
    return "🔴 High"

def market_analysis_text(trend, vol, stab):
    if trend == "up":
        return f"📈 Marché haussier stable ({stab:.2f}) avec volatilité modérée ({vol:.1f}%)."
    elif trend == "down":
        return f"📉 Marché baissier : stabilité faible ({stab:.2f}), volatilité élevée ({vol:.1f}%)."
    return f"🔁 Marché latéral : stabilité moyenne ({stab:.2f}), volatilité {vol:.1f}%."


# ======================================================
# 🤖 AGENTS SIMULÉS
# ======================================================

def agent_market():
    now = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    price = round(random.uniform(170, 190), 2)
    vol = round(random.uniform(20, 35), 1)
    stab = round(random.uniform(0.7, 0.9), 2)
    var = round(random.uniform(10, 18), 1)
    trend = random.choice(["up", "down", "sideways"])
    risk = risk_level(var, vol, stab)

    markdown = f"""
# 📊 Market Analyst Report — AAPL
- **Latest price:** ${price} ({now})
- **Trend (6mo):** {trend}
- **Volatility (20D):** {vol}%
- **Stability:** {stab}
- **Risk Level:** {risk}

| Metric | Value |
|---|---:|
| Price Change (6mo) | +{round(random.uniform(4, 9), 1)}% |
| Mean Daily Return | +{round(random.uniform(0.1, 0.3), 2)}% |
| Annualized Volatility | {vol}% |

## Analysis
{market_analysis_text(trend, vol, stab)}

## News Highlights
- **Apple AI tools launch** — *Boosts ecosystem confidence.*
- **MacBook refresh pipeline confirmed** — *Supports steady demand outlook.*
"""
    return {
        "agent": "Market Analyst",
        "markdown": markdown,
        "price": price,
        "volatility": vol,
        "stability": stab,
        "var": var,
        "trend": trend,
        "risk": risk,
    }


def agent_stochastic():
    price = 333.0
    drift = round(random.uniform(0.05, 0.15), 2)
    sigma = round(random.uniform(0.25, 0.45), 2)
    p5 = round(random.uniform(250, 280), 2)
    p95 = round(random.uniform(460, 500), 2)
    var = round(price - p5, 2)

    markdown = f"""
# 🎲 Stochastic Model — NVDA (GBM Simulation)
**Parameters:**
- Drift (μ): {drift*100:.1f}%
- Volatility (σ): {sigma*100:.1f}%
- Paths: 2000 • Horizon: 90d

| Metric | Value |
|--------|------:|
| Current Price | ${price} |
| 5th Percentile | ${p5} |
| 95th Percentile | ${p95} |
| VaR (95%) | ${var} |

## Insights
- Wide confidence interval indicates uncertainty.
- Drift {drift*100:.1f}% shows moderate expected growth.
"""
    return {
        "agent": "Stochastic Model",
        "markdown": markdown,
        "price": price,
        "drift": drift,
        "volatility": sigma*100,
        "var": var,
        "risk": risk_level(var, sigma*100, 0.8),
    }


def agent_deterministic():
    stab = round(random.uniform(0.6, 0.9), 2)
    mean_flow = round(random.uniform(-0.03, 0.07), 3)
    max_flow = round(abs(mean_flow * random.uniform(1.5, 2.0)), 3)
    source_sink = round(abs(mean_flow) * random.uniform(0.4, 1.2), 3)

    markdown = f"""
# ⚙️ Deterministic Market-Flow Snapshot
- **Universe:** AAPL, AMZN, NVDA, MSFT
- **Stability:** {stab}
- **Mean Flow:** {mean_flow}
- **Max Flow:** {max_flow}
- **Source/Sink Std:** {source_sink}

## Interpretation
- {('Positive inflows detected → accumulation phase.' if mean_flow > 0 else 'Outflows detected → distribution phase.')}
- Market stability {stab} suggests {('coherent flows' if stab > 0.75 else 'instability between participants')}.
"""
    return {
        "agent": "Deterministic Model",
        "markdown": markdown,
        "stability": stab,
        "mean_flow": mean_flow,
        "max_flow": max_flow,
        "source_sink_std": source_sink,
        "risk": risk_level(15, 30, stab),
    }


def agent_proof():
    stab = 0.78
    vol = 28.5
    var = 13.0
    score = round(random.uniform(0.6, 0.85), 2)

    markdown = f"""
# 🧩 Proof Reasoner — Consistency Check
| Metric | Value |
|---|---:|
| Stability (det) | {stab} |
| Expected (from vol) | {round(1/(1+vol/100),2)} |
| Volatility | {vol}% |
| VaR95 | {var}% |
| Consistency Score | {score} |

**Agreements:**
- Drift ↔ Flow alignment.
- Stable volatility regime.

CONSISTENT={str(score>0.6).lower()} SCORE={score}
"""
    return {
        "agent": "Proof Reasoner",
        "markdown": markdown,
        "consistency_score": score,
        "consistent": score > 0.6,
    }


def agent_meta():
    decision = random.choice(["HYBRID", "STOCHASTIC", "DETERMINISTIC"])
    conf = random.choice(["High", "Medium", "Low"])
    score = round(random.uniform(0.5, 0.9), 2)

    markdown = f"""
# 🧠 Meta Decision Agent
- **Final Decision:** {decision}
- **Confidence:** {conf}
- **Consistency Score:** {score}

## Explanation
Combines probabilistic & flow-based reasoning.
Confidence {conf} based on recent consistency score ({score}).
"""
    return {
        "agent": "Meta Decision",
        "markdown": markdown,
        "decision": decision,
        "confidence": conf,
        "score": score,
    }


# ======================================================
# 🌐 ROUTES
# ======================================================
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/run-agent")
async def run_agent(agent_name: str = Form(...)):
    """Retourne markdown + indicateurs + graphes"""
    chart = fake_chart_data()

    if agent_name == "market":
        data = agent_market()
    elif agent_name == "stochastic":
        data = agent_stochastic()
    elif agent_name == "deterministic":
        data = agent_deterministic()
    elif agent_name == "proof":
        data = agent_proof()
    elif agent_name == "meta":
        data = agent_meta()
    else:
        return JSONResponse({"error": "Unknown agent"}, status_code=400)

    # Ajout du graphique et de la date
    data["chart"] = chart
    data["timestamp"] = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")

    return JSONResponse(data)


# ======================================================
# 🏁 Lancement
# ======================================================
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
