# src/utils/tool_runner.py
import os
import subprocess
import requests
import zipfile
import tarfile
from pathlib import Path
from src.config.settings import TOOLS_DIR, CACHE_DIR

TOOLS = {
    "nuclei": {
        "repo": "https://github.com/projectdiscovery/nuclei",
        "binary": "nuclei",
        "release_url": "https://github.com/projectdiscovery/nuclei/releases/latest/download/nuclei-linux-amd64.zip"
    },
    "ffuf": {
        "repo": "https://github.com/ffuf/ffuf",
        "binary": "ffuf",
        "release_url": "https://github.com/ffuf/ffuf/releases/latest/download/ffuf_linux_amd64.tar.gz"
    },
    "subfinder": {
        "repo": "https://github.com/projectdiscovery/subfinder",
        "binary": "subfinder",
        "release_url": "https://github.com/projectdiscovery/subfinder/releases/latest/download/subfinder-linux-amd64.zip"
    },
    "httpx": {
        "repo": "https://github.com/projectdiscovery/httpx",
        "binary": "httpx",
        "release_url": "https://github.com/projectdiscovery/httpx/releases/latest/download/httpx-linux-amd64.zip"
    },
    "katana": {
        "repo": "https://github.com/projectdiscovery/katana",
        "binary": "katana",
        "release_url": "https://github.com/projectdiscovery/katana/releases/latest/download/katana-linux-amd64.zip"
    },
    "sqlmap": {
        "repo": "https://github.com/sqlmapproject/sqlmap",
        "cmd": "python sqlmap.py"
    },
    "gospider": {
        "repo": "https://github.com/jaeles-project/gospider",
        "binary": "gospider"
    }
}

class ToolRunner:
    @staticmethod
    def ensure_tool(name: str):
        if name not in TOOLS:
            raise ValueError(f"Tool {name} not supported")

        tool = TOOLS[name]
        tool_dir = TOOLS_DIR / name
        binary_path = CACHE_DIR / tool["binary"] if "binary" in tool else None

        # 1. Fast path: Pre-compiled binary from GitHub Releases
        if "release_url" in tool and not (binary_path and binary_path.exists()):
            print(f"[+] Downloading {name} binary (fastest)...")
            r = requests.get(tool["release_url"], stream=True)
            fname = tool["release_url"].split("/")[-1]
            open(fname, "wb").write(r.content)

            if fname.endswith(".zip"):
                with zipfile.ZipFile(fname) as z:
                    z.extractall(CACHE_DIR)
            elif fname.endswith(".tar.gz"):
                with tarfile.open(fname) as t:
                    t.extractall(CACHE_DIR)
            os.chmod(list(CACHE_DIR.glob(f"*{tool['binary']}*"))[0], 0o755)
            os.unlink(fname)

        # 2. Fallback: Clone repo
        elif not tool_dir.exists():
            print(f"[+] Cloning {name} from GitHub...")
            subprocess.run(["git", "clone", "--depth", "1", tool["repo"], str(tool_dir)], check=True)

        # 3. Return executable
        if binary_path and binary_path.exists():
            return str(binary_path)
        elif (tool_dir / tool["binary"]).exists():
            return str(tool_dir / tool["binary"])
        elif "cmd" in tool:
            return f"python {tool_dir / tool['cmd'].split()[1]}"
        else:
            raise RuntimeError(f"Could not prepare {name}")
