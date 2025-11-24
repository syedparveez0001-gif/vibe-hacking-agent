# src/core/handler.py
import subprocess
from src.utils.tool_runner import ToolRunner
from src.core.report_writer import ReportWriter

class Handler:
    def __init__(self):
        self.report = {"target": "", "findings": []}

    def run_assessment(self, target: str):
        self.report["target"] = target
        print(f"[+] Starting VIBE assessment on {target}")

        # Subdomain enumeration
        subfinder = ToolRunner.ensure_tool("subfinder")
        subs = subprocess.check_output([subfinder, "-d", target, "-silent"]).decode()

        # HTTP probing
        httpx = ToolRunner.ensure_tool("httpx")
        live = subprocess.check_output([httpx, "-l", "-", "-silent"], input=subs.encode()).decode()

        # Vulnerability scanning
        nuclei = ToolRunner.ensure_tool("nuclei")
        result = subprocess.check_output([nuclei, "-l", "-", "-silent"], input=live.encode()).decode()

        self.report["findings"].append({
            "title": "Nuclei Findings",
            "level": "high",
            "details": result or "No vulnerabilities found."
        })

        ReportWriter.write_html(self.report)
        return self.report
