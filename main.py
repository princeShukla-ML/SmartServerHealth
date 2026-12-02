from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from datetime import datetime, timezone
from dotenv import load_dotenv
from html import escape
from metrics import get_metrics
from ai_service import get_ai_analysis

load_dotenv()

app = FastAPI(title="Smart Server Health Diagnostics")

def generate_report():
    metrics, status = get_metrics()
    ai = get_ai_analysis(metrics, status)

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "status": status,
        "metrics": metrics,
        "ai_analysis": ai
    }

@app.get("/", response_class=HTMLResponse)
def home():
    report = generate_report()
    metrics = report["metrics"]
    ai = report["ai_analysis"]
    status = report["status"]

    status_color = {
        "HEALTHY": "#16a34a",
        "WARNING": "#f59e0b",
        "CRITICAL": "#dc2626"
    }.get(status, "#64748b")

    page = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Smart Server Health Dashboard</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <meta http-equiv="refresh" content="30">
        <style>
            * {
                box-sizing: border-box;
            }
            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: #f1f5f9;
                color: #1e293b;
            }
            header {
                background: #0f172a;
                color: white;
                padding: 25px 20px;
                text-align: center;
            }
            header h1 {
                margin: 0 0 8px;
                font-size: 28px;
            }
            header p {
                color: #cbd5e1;
                margin: 0;
            }
            .container {
                max-width: 1000px;
                margin: 30px auto;
                padding: 0 18px;
            }
            .status-card {
                background: white;
                padding: 25px;
                border-radius: 14px;
                text-align: center;
                box-shadow: 0 3px 12px #0000000c;
                margin-bottom: 22px;
                border-top: 5px solid STATUSCOLOR;
            }
            .status {
                font-size: 28px;
                font-weight: bold;
                color: STATUSCOLOR;
                margin: 10px;
            }
            .grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
                gap: 18px;
            }
            .metric {
                background: white;
                padding: 22px;
                border-radius: 14px;
                box-shadow: 0 3px 12px #0000000c;
            }
            .metric h3 {
                color: #64748b;
                margin: 0 0 14px;
                font-size: 16px;
            }
            .value {
                font-size: 32px;
                font-weight: bold;
                color: #0f172a;
            }
            .bar {
                background: #e2e8f0;
                height: 10px;
                border-radius: 20px;
                margin-top: 16px;
                overflow: hidden;
            }
            .fill {
                height: 10px;
                border-radius: 20px;
                background: BARCOLOR;
                width: BARWIDTH;
            }
            .ai-card {
                background: white;
                margin-top: 22px;
                padding: 24px;
                border-radius: 14px;
                box-shadow: 0 3px 12px #0000000c;
            }
            .ai-card h2 {
                margin-top: 0;
                color: #0f172a;
            }
            .ai-card p {
                line-height: 1.7;
                color: #475569;
            }
            .buttons {
                display: flex;
                gap: 12px;
                flex-wrap: wrap;
                margin-top: 22px;
            }
            .button {
                display: inline-block;
                text-decoration: none;
                background: #2563eb;
                color: white;
                padding: 12px 18px;
                border-radius: 8px;
                font-weight: bold;
            }
            .button.secondary {
                background: #0f172a;
            }
            footer {
                text-align: center;
                color: #64748b;
                font-size: 13px;
                padding: 25px;
            }
        </style>
    </head>
    <body>
        <header>
            <h1>Smart Server Health Dashboard</h1>
            <p>Real-time system monitoring and AI diagnostics</p>
        </header>

        <div class="container">
            <div class="status-card">
                <h2>Overall System Status</h2>
                <div class="status">STATUSVALUE</div>
                <p>Current health of your system</p>
            </div>

            <div class="grid">
                <div class="metric">
                    <h3>CPU Usage</h3>
                    <div class="value">CPUVALUE%</div>
                    <div class="bar"><div class="fill" style="width: CPUWIDTH%;"></div></div>
                </div>

                <div class="metric">
                    <h3>Memory Usage</h3>
                    <div class="value">MEMORYVALUE%</div>
                    <div class="bar"><div class="fill" style="width: MEMORYWIDTH%;"></div></div>
                </div>

                <div class="metric">
                    <h3>Disk Usage</h3>
                    <div class="value">DISKVALUE%</div>
                    <div class="bar"><div class="fill" style="width: DISKWIDTH%;"></div></div>
                </div>
            </div>

            <div class="ai-card">
                <h2>AI Health Analysis</h2>
                <p><strong>Summary:</strong> AISUMMARY</p>
                <p><strong>Recommendation:</strong> AIRECOMMENDATION</p>
            </div>

            <div class="buttons">
                <a class="button" href="/">Refresh Dashboard</a>
                <a class="button secondary" href="/api/health-report">View JSON API</a>
                <a class="button secondary" href="/docs">API Documentation</a>
            </div>
        </div>

        <footer>
            Smart Server Health Diagnostics API | Auto-refreshes every 30 seconds
        </footer>
    </body>
    </html>
    """

    replacements = {
        "STATUSVALUE": escape(status),
        "STATUSCOLOR": status_color,
        "CPUVALUE": str(metrics["cpu_percent"]),
        "CPUWIDTH": str(min(metrics["cpu_percent"], 100)),
        "MEMORYVALUE": str(metrics["memory_percent"]),
        "MEMORYWIDTH": str(min(metrics["memory_percent"], 100)),
        "DISKVALUE": str(metrics["disk_percent"]),
        "DISKWIDTH": str(min(metrics["disk_percent"], 100)),
        "BARCOLOR": status_color,
        "AISUMMARY": escape(str(ai.get("summary", "No summary available."))),
        "AIRECOMMENDATION": escape(str(ai.get("recommendation", "No recommendation available.")))
    }

    for key, value in replacements.items():
        page = page.replace(key, value)

    return HTMLResponse(content=page)

@app.get("/api/health-report")
def health_report():
    return generate_report()