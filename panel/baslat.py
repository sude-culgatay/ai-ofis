"""
AI Ofisi — Yerel 2D Piksel Sanal Ofis ve Denetim Paneli Sunucusu.
Yalnizca 127.0.0.1 uzerinde calisir, dis aga acilmaz, salt okuma modundadir.
"""
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import json
import os
import re
import socket
import sys

ROOT = Path(__file__).resolve().parent.parent
PANEL_DIR = Path(__file__).resolve().parent
PROJELER_DIR = ROOT / "projeler"
SKILLS_DIR = ROOT / ".agents" / "skills"


def read_text_safe(path: Path, max_chars: int = 20000) -> str:
    if not path.is_file():
        return ""
    try:
        return path.read_text(encoding="utf-8", errors="replace")[:max_chars]
    except OSError:
        return ""


def parse_checklist_counts(md: str) -> dict:
    done = len(re.findall(r"(?m)^\s*-\s*\[x\]", md, flags=re.IGNORECASE))
    todo = len(re.findall(r"(?m)^\s*-\s*\[\s\]", md))
    return {"done": done, "todo": todo}


def scan_skills() -> list:
    items = []
    if not SKILLS_DIR.is_dir():
        return items
    for d in sorted(SKILLS_DIR.iterdir()):
        sk = d / "SKILL.md"
        if d.is_dir() and sk.is_file():
            raw = read_text_safe(sk, 4000)
            desc = ""
            m = re.search(r"description:\s*>?-?\s*\n((?:\s+.+\n?)+)", raw)
            if m:
                desc = " ".join(line.strip() for line in m.group(1).splitlines())
            else:
                m2 = re.search(r"description:\s*(.+)", raw)
                if m2:
                    desc = m2.group(1).strip().strip('"')
            items.append({
                "id": d.name,
                "path": f".agents/skills/{d.name}/SKILL.md",
                "description": desc,
            })
    return items


def scan_projects() -> list:
    projects = []
    if not PROJELER_DIR.is_dir():
        return projects
    for d in sorted(PROJELER_DIR.iterdir()):
        if not d.is_dir() or d.name.startswith("_") or d.name.startswith("."):
            continue
        plan = read_text_safe(d / "PLAN.md")
        durum = read_text_safe(d / "DURUM.md")
        denetim = read_text_safe(d / "DENETIM.md")
        toplanti = read_text_safe(d / "TOPLANTI.md")
        kararlar = read_text_safe(d / "KARARLAR.md")
        has_git = (d / ".git").exists()
        projects.append({
            "id": d.name,
            "has_git": has_git,
            "plan": plan,
            "durum": durum,
            "denetim": denetim,
            "toplanti": toplanti,
            "kararlar": kararlar,
            "plan_counts": parse_checklist_counts(plan),
            "denetim_counts": parse_checklist_counts(denetim),
        })
    return projects


def build_payload() -> dict:
    return {
        "office_name": "AI Ofisi",
        "office_git": (ROOT / ".git").exists(),
        "skills": scan_skills(),
        "projects": scan_projects(),
    }


class OfficeHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PANEL_DIR), **kwargs)

    def _is_local_host(self) -> bool:
        host = (self.headers.get("Host") or "").split(":")[0].lower()
        return host in ("127.0.0.1", "localhost", "")

    def do_GET(self):
        if not self._is_local_host():
            self.send_error(403, "Forbidden")
            return
        if self.path.split("?")[0] == "/api/ofis":
            data = json.dumps(build_payload(), ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        super().do_GET()

    def log_message(self, fmt, *args):
        pass


def pick_port(start: int = 8787) -> int:
    for p in range(start, start + 30):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("127.0.0.1", p)) != 0:
                return p
    return start


def main():
    port = int(os.environ.get("OFIS_PORT", pick_port(8787)))
    server = HTTPServer(("127.0.0.1", port), OfficeHandler)
    url = f"http://127.0.0.1:{port}"
    print(f"AI Ofisi Paneli hazir: {url}")
    print("Kapatmak icin Ctrl+C")
    if "--once" in sys.argv:
        server.server_close()
        return
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nPanel kapatildi.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
