# src/core/report_writer.py
from jinja2 import Template
from pathlib import Path
import datetime

class ReportWriter:
    @staticmethod
    def write_html(data):
        template = Template("""
        <!DOCTYPE html><html><head><title>VIBE Report</title>
        <link rel="stylesheet" href="/static/css/style.css"></head>
        <body><div class="container">
            <h1 class="glitch">VIBE REPORT</h1>
            <p>Target: <strong>{{ target }}</strong> | {{ time }}</p>
            <h2>Findings ({{ findings|length }})</h2>
            {% for f in findings %}
            <div class="finding {{ f.level }}">
                <h3>{{ f.title }}</h3><pre>{{ f.details }}</pre>
            </div>
            {% endfor %}
        </div></body></html>
        """)
        html = template.render(
            target=data.get("target", "Unknown"),
            time=datetime.datetime.now().isoformat(),
            findings=data.get("findings", [])
        )
        path = Path("reports") / f"report_{int(datetime.datetime.now().timestamp())}.html"
        path.write_text(html)
        return str(path)
