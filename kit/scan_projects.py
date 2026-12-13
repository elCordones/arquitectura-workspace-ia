#!/usr/bin/env python3
"""
Coordinador i Indexador de Projectes (Arquitectura de Workspace IA).
Escaneja tots els projectes del workspace, extreu l'estat dels PROJECT_STATUS.md
i genera WORKSPACE_INDEX.json, WORKSPACE_DASHBOARD.md i WORKSPACE_DASHBOARD.html.
Compatible amb Windows (PC/Portàtil) i Linux / NAS domèstic, sense dependències externes.
"""

import argparse
import html
import json
import os
import re
import subprocess
import urllib.parse
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


KIT_VERSION = "1.4.0"
EXCLUDED_DIRS = {"workspace-config", ".git", ".vscode", ".idea", "node_modules"}
CATEGORIES = ("EDU", "JOC", "NAS", "PERS")
MAX_STATUS_WORDS = 2000
MAX_DASHBOARD_WORDS = 1900


def detect_workspace_root(cli_root: Optional[str] = None) -> Path:
    if cli_root:
        return Path(cli_root).resolve()
    # Aquest script viu a <root>/workspace-config/scripts/scan_projects.py
    script_path = Path(__file__).resolve()
    candidate = script_path.parent.parent.parent
    if (candidate / "workspace-config").is_dir():
        return candidate
    nas_projects = Path(os.environ.get("WORKSPACE_PROJECTS_DIR", ""))
    if str(nas_projects) and nas_projects.is_dir():
        return nas_projects
    return Path.cwd()


def load_projects_map(root: Path) -> Tuple[Dict[str, str], bool]:
    """Retorna ({nom_carpeta: github_url}, existeix_fitxer) des de projects-map.json."""
    map_candidates = [
        root / "workspace-config" / "config" / "projects-map.json",
        root.parent / "workspace-config" / "config" / "projects-map.json",
    ]
    for map_path in map_candidates:
        if map_path.is_file():
            try:
                raw = map_path.read_text(encoding="utf-8-sig")
                data = json.loads(raw)
                return {folder: url for url, folder in data.items()}, True
            except Exception:
                return {}, True
    return {}, False


def load_extra_projects(root: Path) -> List[Dict[str, Any]]:
    """Carrega projectes externs opcionals des de config/extra-projects.json."""
    candidates = [
        root / "workspace-config" / "config" / "extra-projects.json",
        root.parent / "workspace-config" / "config" / "extra-projects.json",
    ]
    for path in candidates:
        if path.is_file():
            try:
                raw = path.read_text(encoding="utf-8-sig")
                data = json.loads(raw)
                if isinstance(data, list):
                    return [item for item in data if isinstance(item, dict) and item.get("path")]
            except Exception:
                return []
    return []


def get_category(folder_name: str) -> str:
    for cat in CATEGORIES:
        if folder_name.startswith(f"{cat} -"):
            return cat
    return "ALTRE"


def find_status_file(project_dir: Path) -> Tuple[Optional[Path], bool]:
    """Cerca PROJECT_STATUS.md (o fallback a README.md). Retorna (path, has_project_status)."""
    candidates = [
        project_dir / "PROJECT_STATUS.md",
        project_dir / "docs" / "PROJECT_STATUS.md",
        project_dir / "3_DOCUMENTACIO" / "PROJECT_STATUS.md",
        project_dir / "_privada" / "PROJECT_STATUS.md",
    ]
    for c in candidates:
        if c.is_file():
            return c, True
    readme = project_dir / "README.md"
    if readme.is_file():
        return readme, False
    return None, False


def get_git_info(project_dir: Path) -> Dict[str, Any]:
    info: Dict[str, Any] = {
        "last_date": None,
        "dirty_count": 0,
        "ahead": 0,
        "behind": 0,
        "recent_commits": [],
        "git_error": None,
    }
    if not (project_dir / ".git").exists():
        return info
    try:
        res = subprocess.run(
            ["git", "-C", str(project_dir), "log", "-1", "--format=%cs"],
            capture_output=True,
            text=True,
            timeout=3,
        )
        if res.returncode == 0 and res.stdout.strip():
            info["last_date"] = res.stdout.strip()
    except subprocess.TimeoutExpired:
        info["git_error"] = "timeout"
    except Exception:
        pass
    try:
        rc = subprocess.run(
            ["git", "-C", str(project_dir), "log", "--since=14 days ago", "-n", "3", "--format=%cs|%s"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=3,
        )
        if rc.returncode == 0 and rc.stdout.strip():
            for ln in rc.stdout.splitlines():
                if "|" in ln:
                    dt, msg = ln.split("|", 1)
                    info["recent_commits"].append({"date": dt.strip(), "msg": msg.strip()})
    except subprocess.TimeoutExpired:
        info["git_error"] = info["git_error"] or "timeout"
    except Exception:
        pass
    try:
        st = subprocess.run(
            ["git", "-C", str(project_dir), "status", "--porcelain"],
            capture_output=True,
            text=True,
            timeout=3,
        )
        if st.returncode == 0:
            if st.stdout.strip():
                info["dirty_count"] = len([ln for ln in st.stdout.splitlines() if ln.strip()])
        else:
            info["git_error"] = "error"
    except subprocess.TimeoutExpired:
        info["git_error"] = "timeout"
    except Exception:
        info["git_error"] = "error"
    try:
        ab = subprocess.run(
            ["git", "-C", str(project_dir), "rev-list", "--left-right", "--count", "@{u}...HEAD"],
            capture_output=True,
            text=True,
            timeout=3,
        )
        if ab.returncode == 0 and ab.stdout.strip():
            parts = ab.stdout.strip().split()
            if len(parts) == 2:
                info["behind"] = int(parts[0])
                info["ahead"] = int(parts[1])
    except Exception:
        pass
    return info


def compute_health_issues(
    project_dir: Path,
    has_ps: bool,
    parsed: Dict[str, Any],
    github_url: str,
    local_only: bool = False,
    has_projects_map: bool = True,
    git_error: Optional[str] = None,
    git_date: Optional[str] = None,
    last_session: Optional[str] = None,
) -> List[str]:
    """Comprova el compliment de les directrius GEMINI.md i de sincronització."""
    issues: List[str] = []
    if not has_ps:
        issues.append("Sense PROJECT_STATUS.md")
    else:
        if not parsed.get("estat_general"):
            issues.append("Falta Estat General")
        if not parsed.get("checkpoint"):
            issues.append("Falta Punt de Control / Checkpoint")
        word_count = parsed.get("word_count", 0)
        if word_count > MAX_STATUS_WORDS:
            issues.append(
                f"PROJECT_STATUS massa llarg ({word_count} paraules > {MAX_STATUS_WORDS}; arxivar històric a HISTORIC_SESSIONS.md)"
            )
        if last_session and git_date and git_date > last_session:
            issues.append(
                f"Commits posteriors ({git_date}) a la darrera sessió anotada ({last_session})"
            )
    if not (project_dir / "README.md").is_file():
        issues.append("Sense README.md")
    if git_error:
        issues.append(f"No s'ha pogut consultar Git ({git_error})")
    if has_projects_map and not local_only:
        if not (project_dir / ".git").exists():
            issues.append("Sense repositori Git")
        if not github_url:
            issues.append("Sense entrada a projects-map.json")
    return issues


def strip_md_links(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[`*_]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_status_markdown(md_path: Path, is_project_status: bool) -> Dict[str, Any]:
    try:
        content = md_path.read_text(encoding="utf-8-sig", errors="replace")
    except Exception:
        return {}

    lines = content.splitlines()
    title = ""
    for line in lines[:10]:
        if line.startswith("# "):
            title = strip_md_links(line[2:])
            break

    last_session = None
    date_match = re.search(
        r"(?:Darrera sessió|Data del checkpoint|Última actualització|"
        r"Última sesión|Fecha del checkpoint|Última actualización|"
        r"Data do checkpoint|"
        r"Azken saioa|Kontrol-puntuaren data|Azken eguneratzea|"
        r"Latest session|Last session|Checkpoint date|Last updated)"
        r"\s*\*?\*?\s*:\s*\*?\*?\s*(\d{4}-\d{2}-\d{2})",
        content,
        re.IGNORECASE,
    )
    if date_match:
        last_session = date_match.group(1)

    estat_general = ""
    estat_match = re.search(
        r"-\s*\*\*(?:Estat\s+general|Estado\s+general|Estado\s+xeral|"
        r"Egoera\s+orokorra|Overall\s+status|General\s+status)\s*:?\*\*\s*:?\s*(.+)",
        content,
        re.IGNORECASE,
    )
    if not estat_match:
        estat_match = re.search(
            r"-\s*\*\*(?:Objectiu|Objetivo|Obxectivo|Helburua|Objective|Goal)\s*:?\*\*\s*:?\s*(.+)",
            content,
            re.IGNORECASE,
        )
    if estat_match:
        estat_general = strip_md_links(estat_match.group(1))
    elif not is_project_status:
        # Fallback: primer paràgraf útil del README
        for line in lines:
            s = line.strip()
            if s and not s.startswith("#") and not s.startswith(">") and not s.startswith("---"):
                estat_general = strip_md_links(s)[:220]
                break

    checkpoint_lines: List[str] = []
    cp_match = re.search(
        r"-\s*\*\*(?:Punt exacte on ens hem quedat|Següent objectiu immediat|Pròxim pas immediat|Checkpoint|"
        r"Punto exacto donde nos quedamos|Punto exacto en el que nos quedamos|Siguiente objetivo inmediato|"
        r"Punto exacto onde quedamos|Seguinte obxectivo inmediato|"
        r"Gelditu garen puntu zehatza|Hurrengo helburu berehalakoa|Kontrol-puntua|"
        r"Exact checkpoint where we stopped|Exact point where we left off|Where we left off|Next immediate step)"
        r"(?:\s*\([^)]*\))?\s*:?\*\*\s*:?\s*(.*?)(?=\n-\s*\*\*|\n##|\Z)",
        content,
        re.IGNORECASE | re.DOTALL,
    )
    if cp_match:
        raw_cp = cp_match.group(1).strip()
        for cl in raw_cp.splitlines()[:4]:
            cleaned = strip_md_links(cl.lstrip(" -*•"))
            if cleaned:
                checkpoint_lines.append(cleaned)

    done_count = len(re.findall(r"^\s*(?:[-*]|\d+\.)\s*\[[xX]\]", content, re.MULTILINE))
    pending_raw = re.findall(r"^\s*(?:[-*]|\d+\.)\s*\[\s\]\s+(.+)$", content, re.MULTILINE)
    pending_tasks = [strip_md_links(t) for t in pending_raw if strip_md_links(t)]
    word_count = len(content.split()) if is_project_status else 0

    return {
        "title": title,
        "last_session": last_session,
        "estat_general": estat_general,
        "checkpoint": " · ".join(checkpoint_lines),
        "done_count": done_count,
        "pending_count": len(pending_tasks),
        "pending_tasks": pending_tasks,
        "word_count": word_count,
    }


def classify_activity(date_str: Optional[str], today: datetime) -> str:
    if not date_str:
        return "paused"
    try:
        dt = datetime.strptime(date_str[:10], "%Y-%m-%d")
        days = (today - dt).days
        if days <= 14:
            return "recent"
        if days <= 60:
            return "active"
        return "paused"
    except Exception:
        return "paused"


def scan_workspace(root: Path) -> Dict[str, Any]:
    today = datetime.now()
    projects_map, has_projects_map = load_projects_map(root)
    projects: List[Dict[str, Any]] = []

    dirs = sorted(
        [d for d in root.iterdir() if d.is_dir() and d.name not in EXCLUDED_DIRS and not d.name.startswith(".")],
        key=lambda p: p.name.lower(),
    )

    targets: List[Tuple[Path, Optional[str], Optional[str], bool]] = [
        (d, None, None, False) for d in dirs
    ]
    seen_paths = {d.resolve() for d in dirs}

    for entry in load_extra_projects(root):
        try:
            ext_dir = (root / entry["path"]).resolve()
        except Exception:
            continue
        if ext_dir.is_dir() and ext_dir not in seen_paths:
            seen_paths.add(ext_dir)
            targets.append(
                (
                    ext_dir,
                    entry.get("name"),
                    entry.get("category"),
                    bool(entry.get("local_only", False)),
                )
            )

    for d, explicit_name, explicit_category, local_only in targets:
        proj_name = explicit_name or d.name
        status_path, has_ps = find_status_file(d)
        parsed = parse_status_markdown(status_path, has_ps) if status_path else {}

        git_info = get_git_info(d)
        git_date = git_info["last_date"]
        mtime_date = datetime.fromtimestamp(
            (status_path or d).stat().st_mtime
        ).strftime("%Y-%m-%d")

        last_activity = parsed.get("last_session") or git_date or mtime_date
        activity_level = classify_activity(last_activity, today)

        rel_status = os.path.relpath(status_path, root).replace("\\", "/") if status_path else None
        github_url = projects_map.get(proj_name, "") or projects_map.get(d.name, "")
        health_issues = compute_health_issues(
            d,
            has_ps,
            parsed,
            github_url,
            local_only=local_only,
            has_projects_map=has_projects_map,
            git_error=git_info["git_error"],
            git_date=git_date,
            last_session=parsed.get("last_session"),
        )
        status_words = parsed.get("word_count", 0) if has_ps else 0

        projects.append(
            {
                "name": proj_name,
                "category": explicit_category or get_category(proj_name),
                "title": parsed.get("title") or proj_name,
                "has_project_status": has_ps,
                "status_file": rel_status,
                "status_words": status_words,
                "local_only": local_only,
                "full_path": str(d).replace("\\", "/"),
                "github_url": github_url,
                "last_activity": last_activity,
                "activity_level": activity_level,
                "git_dirty": git_info["dirty_count"],
                "git_ahead": git_info["ahead"],
                "git_behind": git_info["behind"],
                "git_error": git_info["git_error"],
                "recent_commits": git_info["recent_commits"],
                "health_issues": health_issues,
                "estat_general": parsed.get("estat_general", ""),
                "checkpoint": parsed.get("checkpoint", ""),
                "done_count": parsed.get("done_count", 0),
                "pending_count": parsed.get("pending_count", 0),
                "pending_tasks": parsed.get("pending_tasks", []),
            }
        )

    transverse_words = 0
    for tf in (
        root / "workspace-config" / "PROFILE.md",
        root / "workspace-config" / "notes" / "INDEX.md",
    ):
        if tf.is_file():
            try:
                transverse_words += len(tf.read_text(encoding="utf-8-sig", errors="replace").split())
            except Exception:
                pass

    summary = {
        "total_projects": len(projects),
        "with_project_status": sum(1 for p in projects if p["has_project_status"]),
        "without_project_status": sum(1 for p in projects if not p["has_project_status"]),
        "total_pending_tasks": sum(p["pending_count"] for p in projects),
        "recent_projects": sum(1 for p in projects if p["activity_level"] == "recent"),
        "dirty_projects": sum(1 for p in projects if p["git_dirty"] > 0 or p["git_ahead"] > 0 or p["git_behind"] > 0),
        "git_error_projects": sum(1 for p in projects if p.get("git_error")),
        "health_issues_projects": sum(1 for p in projects if p["health_issues"]),
        "over_word_limit_projects": sum(1 for p in projects if p["status_words"] > MAX_STATUS_WORDS),
        "transverse_memory_words": transverse_words,
        "recent_commits_count": sum(len(p["recent_commits"]) for p in projects),
        "by_category": {
            cat: sum(1 for p in projects if p["category"] == cat)
            for cat in (*CATEGORIES, "ALTRE")
        },
    }

    return {
        "kit_version": KIT_VERSION,
        "generated_at": today.strftime("%Y-%m-%d %H:%M"),
        "workspace_root": str(root),
        "summary": summary,
        "projects": projects,
    }


def _build_markdown_doc(
    index_data: Dict[str, Any],
    max_chars: int = 130,
    compact_paused: bool = False,
) -> str:
    s = index_data["summary"]
    projects = index_data["projects"]
    ver = index_data.get("kit_version", KIT_VERSION)
    lines = [
        f"# 🧭 Coordinador del Workspace IA (v{ver})",
        "",
        f"> **Actualitzat:** `{index_data['generated_at']}` · **Projectes:** `{s['total_projects']}` · "
        f"**Amb `PROJECT_STATUS.md`:** `{s['with_project_status']}` · **Tasques pendents `[ ]`:** `{s['total_pending_tasks']}` · "
        f"**Amb canvis Git:** `{s.get('dirty_projects', 0)}`",
        "",
    ]

    badges = {"recent": "🟢", "active": "🟡", "paused": "⚪"}

    for cat in (*CATEGORIES, "ALTRE"):
        cat_projects = [p for p in projects if p["category"] == cat]
        if not cat_projects:
            continue
        cat_projects.sort(key=lambda x: (x["last_activity"] or "", x["pending_count"]), reverse=True)
        lines.append(f"## {cat} ({len(cat_projects)})")
        lines.append("")
        shown = cat_projects
        collapsed_count = 0
        if compact_paused:
            shown = [
                p for p in cat_projects
                if p["activity_level"] != "paused"
                or p["pending_count"] > 0
                or p["git_dirty"] > 0
                or p.get("git_error")
            ]
            collapsed_count = len(cat_projects) - len(shown)

        if shown:
            if max_chars > 0:
                lines.append("| Estat | Projecte | Última activitat | Pendents | Resum / Checkpoint |")
                lines.append("| :---: | :--- | :---: | :---: | :--- |")
            else:
                lines.append("| Estat | Projecte | Última activitat | Pendents |")
                lines.append("| :---: | :--- | :---: | :---: |")
            for p in shown:
                b = badges.get(p["activity_level"], "⚪")
                if p["status_file"]:
                    encoded = urllib.parse.quote(p["status_file"], safe="/")
                    name_cell = f"[{p['name']}]({encoded})"
                else:
                    name_cell = p["name"]
                if not p["has_project_status"]:
                    name_cell += " *(sense `PROJECT_STATUS.md`)*"
                if p.get("git_error"):
                    name_cell += " *(⚠️ Git?)*"
                if max_chars > 0:
                    resum = p["checkpoint"] or p["estat_general"] or "—"
                    if len(resum) > max_chars:
                        resum = resum[: max(1, max_chars - 3)].rstrip() + "..."
                    resum = resum.replace("|", "\\|")
                    lines.append(
                        f"| {b} | {name_cell} | `{p['last_activity'] or '-'}` | `{p['pending_count']}` | {resum} |"
                    )
                else:
                    lines.append(
                        f"| {b} | {name_cell} | `{p['last_activity'] or '-'}` | `{p['pending_count']}` |"
                    )
        if collapsed_count > 0:
            lines.append("")
            lines.append(
                f"- *+ {collapsed_count} projectes pausats sense tasques pendents (vegeu `WORKSPACE_INDEX.json`)*"
            )
        lines.append("")

    missing = [p["name"] for p in projects if not p["has_project_status"]]
    if missing:
        lines.append("## ⚠️ Projectes sense `PROJECT_STATUS.md`")
        lines.append("")
        for m in missing:
            lines.append(f"- `{m}`")
        lines.append("")

    return "\n".join(lines)


def render_markdown(index_data: Dict[str, Any]) -> str:
    """Genera WORKSPACE_DASHBOARD.md mantenint-lo sempre per sota de MAX_DASHBOARD_WORDS (< 2.000)."""
    for max_chars in (130, 95, 65, 40, 20, 0):
        doc = _build_markdown_doc(index_data, max_chars=max_chars, compact_paused=False)
        if len(doc.split()) <= MAX_DASHBOARD_WORDS:
            return doc
    for max_chars in (40, 20, 0):
        doc = _build_markdown_doc(index_data, max_chars=max_chars, compact_paused=True)
        if len(doc.split()) <= MAX_DASHBOARD_WORDS:
            return doc
    return _build_markdown_doc(index_data, max_chars=0, compact_paused=True)


def render_html(index_data: Dict[str, Any]) -> str:
    payload_json = json.dumps(index_data, ensure_ascii=False)
    # Evitar trencar </script> si algun text conté </script>
    payload_json = payload_json.replace("</", "<\\/")
    generated_at = html.escape(index_data["generated_at"])

    return f"""<!DOCTYPE html>
<html lang="ca">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
  <meta name="apple-mobile-web-app-title" content="WS Coord" />
  <meta name="theme-color" content="#0f172a" />
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='22' fill='%230f172a'/><text y='.9em' x='12' font-size='72'>🧭</text></svg>" />
  <link rel="apple-touch-icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='22' fill='%230f172a'/><text y='.9em' x='12' font-size='72'>🧭</text></svg>" />
  <title>Coordinador Workspace IA</title>
  <style>
    :root {{
      --bg: #0f172a;
      --surface: #1e293b;
      --surface-2: #273549;
      --border: #334155;
      --text: #f1f5f9;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --green: #22c55e;
      --yellow: #eab308;
      --orange: #f97316;
      --edu: #3b82f6;
      --joc: #a855f7;
      --nas: #10b981;
      --pers: #f59e0b;
      --altre: #64748b;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
    }}
    header {{
      padding: 1.25rem 1.5rem;
      border-bottom: 1px solid var(--border);
      background: rgba(15, 23, 42, 0.9);
      position: sticky;
      top: 0;
      z-index: 10;
      backdrop-filter: blur(8px);
    }}
    .container {{ max-width: 1320px; margin: 0 auto; padding: 1.25rem 1.5rem; }}
    .top-row {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 1rem; }}
    h1 {{ margin: 0; font-size: 1.35rem; }}
    .meta {{ color: var(--muted); font-size: 0.85rem; }}
    .stats {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
      gap: 0.75rem;
      margin-bottom: 1.25rem;
    }}
    .stat-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 0.9rem 1rem;
    }}
    .stat-val {{ font-size: 1.6rem; font-weight: 700; }}
    .stat-lbl {{ color: var(--muted); font-size: 0.8rem; }}
    .controls {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.75rem;
      align-items: center;
      margin-bottom: 1.25rem;
    }}
    .pills {{ display: flex; flex-wrap: wrap; gap: 0.4rem; }}
    .pill {{
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--text);
      padding: 0.4rem 0.8rem;
      border-radius: 999px;
      cursor: pointer;
      font-size: 0.85rem;
    }}
    .pill.active {{ background: var(--accent); color: #0f172a; border-color: var(--accent); font-weight: 600; }}
    input[type="search"], select {{
      background: var(--surface);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 0.45rem 0.75rem;
      font-size: 0.9rem;
    }}
    input[type="search"] {{ flex: 1; min-width: 220px; }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
      gap: 1rem;
    }}
    .card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 1rem;
      display: flex;
      flex-direction: column;
      gap: 0.55rem;
      cursor: pointer;
      transition: border-color 0.15s, transform 0.15s;
    }}
    .card:hover {{ border-color: var(--accent); transform: translateY(-2px); }}
    .card-head {{ display: flex; justify-content: space-between; align-items: center; gap: 0.5rem; }}
    .badge {{
      font-size: 0.72rem;
      font-weight: 700;
      padding: 0.15rem 0.55rem;
      border-radius: 6px;
      text-transform: uppercase;
    }}
    .cat-EDU {{ background: rgba(59,130,246,0.2); color: #93c5fd; }}
    .cat-JOC {{ background: rgba(168,85,247,0.2); color: #d8b4fe; }}
    .cat-NAS {{ background: rgba(16,185,129,0.2); color: #6ee7b7; }}
    .cat-PERS {{ background: rgba(245,158,11,0.2); color: #fcd34d; }}
    .cat-ALTRE {{ background: rgba(100,116,139,0.25); color: #cbd5e1; }}
    .card-title {{ font-weight: 600; font-size: 1rem; }}
    .card-desc {{
      color: var(--muted);
      font-size: 0.85rem;
      display: -webkit-box;
      -webkit-line-clamp: 3;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }}
    .card-foot {{
      margin-top: auto;
      padding-top: 0.5rem;
      border-top: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      font-size: 0.78rem;
      color: var(--muted);
    }}
    .pending-tag {{ color: var(--orange); font-weight: 600; }}
    .missing-tag {{ color: var(--yellow); }}
    .git-tag {{
      font-size: 0.72rem;
      font-weight: 600;
      padding: 0.1rem 0.45rem;
      border-radius: 5px;
      background: rgba(249, 115, 22, 0.18);
      color: #fdba74;
    }}
    .word-tag {{
      font-size: 0.72rem;
      font-weight: 600;
      padding: 0.1rem 0.45rem;
      border-radius: 5px;
      background: rgba(234, 179, 8, 0.18);
      color: #fde047;
    }}
    .local-tag {{
      font-size: 0.72rem;
      font-weight: 600;
      padding: 0.1rem 0.45rem;
      border-radius: 5px;
      background: rgba(56, 189, 248, 0.16);
      color: #7dd3fc;
    }}
    .progress-wrap {{
      height: 5px;
      background: var(--surface-2);
      border-radius: 999px;
      overflow: hidden;
      margin-top: 0.2rem;
    }}
    .progress-bar {{ height: 100%; background: var(--green); border-radius: 999px; }}
    .tabs {{ display: flex; gap: 0.5rem; margin-bottom: 1rem; }}
    .tab-btn {{
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--text);
      padding: 0.5rem 1rem;
      border-radius: 10px;
      cursor: pointer;
      font-size: 0.9rem;
      font-weight: 600;
    }}
    .tab-btn.active {{ background: var(--accent); color: #0f172a; border-color: var(--accent); }}
    .task-board {{ display: flex; flex-direction: column; gap: 0.6rem; }}
    .task-row {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 0.75rem 1rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 0.75rem;
      cursor: pointer;
    }}
    .task-row:hover {{ border-color: var(--accent); }}
    .prio-badge {{
      font-size: 0.7rem;
      font-weight: 700;
      padding: 0.1rem 0.45rem;
      border-radius: 5px;
      background: rgba(239, 68, 68, 0.22);
      color: #fca5a5;
      text-transform: uppercase;
    }}
    .action-row {{ display: flex; flex-wrap: wrap; gap: 0.5rem; margin-top: 1rem; }}
    .action-btn {{
      background: var(--surface-2);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 0.4rem 0.75rem;
      font-size: 0.85rem;
      cursor: pointer;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
    }}
    .action-btn:hover {{ border-color: var(--accent); }}
    .chk-label {{ display: inline-flex; align-items: center; gap: 0.4rem; font-size: 0.85rem; color: var(--muted); cursor: pointer; }}
    .health-pill {{
      font-size: 0.75rem;
      padding: 0.15rem 0.5rem;
      border-radius: 6px;
      background: rgba(234, 179, 8, 0.16);
      color: #fde047;
      display: inline-block;
      margin: 0.15rem 0.25rem 0.15rem 0;
    }}
    .stale-badge {{
      font-size: 0.75rem;
      padding: 0.15rem 0.5rem;
      border-radius: 6px;
      background: rgba(234, 179, 8, 0.2);
      color: #fde047;
      margin-left: 0.4rem;
    }}
    .commit-item {{ font-size: 0.85rem; color: var(--muted); margin: 0.2rem 0; }}
    .commit-date {{ color: var(--accent); font-family: monospace; margin-right: 0.4rem; }}
    @media (max-width: 600px) {{
      header, .container {{ padding: 0.85rem 1rem; }}
      .tabs {{ overflow-x: auto; padding-bottom: 0.25rem; }}
      .tab-btn {{ white-space: nowrap; font-size: 0.82rem; padding: 0.45rem 0.75rem; }}
      .task-row {{ flex-direction: column; align-items: flex-start; }}
    }}
    dialog {{
      background: var(--surface);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 14px;
      max-width: 720px;
      width: 92%;
      padding: 1.5rem;
    }}
    dialog::backdrop {{ background: rgba(0,0,0,0.65); }}
    .modal-head {{ display: flex; justify-content: space-between; align-items: start; gap: 1rem; }}
    .close-btn {{
      background: var(--surface-2);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 0.3rem 0.65rem;
      cursor: pointer;
    }}
    .task-list {{ padding-left: 1.2rem; margin: 0.5rem 0; }}
    .task-list li {{ margin-bottom: 0.35rem; font-size: 0.9rem; }}
    a {{ color: var(--accent); }}
  </style>
</head>
<body>
  <header>
    <div class="top-row">
      <h1>🧭 Coordinador del Workspace IA <span class="meta" style="font-weight:500;">v{KIT_VERSION}</span></h1>
      <div class="meta">Actualitzat: {generated_at}<span id="stale-wrap"></span></div>
    </div>
  </header>

  <main class="container">
    <section class="stats" id="stats"></section>
    <div class="tabs" role="tablist">
      <button class="tab-btn active" id="tab-projects" onclick="setView('projects')">📁 Projectes</button>
      <button class="tab-btn" id="tab-tasks" onclick="setView('tasks')">✅ Tasques pendents</button>
      <button class="tab-btn" id="tab-activity" onclick="setView('activity')">🕒 Activitat (14d)</button>
      <button class="tab-btn" id="tab-health" onclick="setView('health')">🩺 Auditoria</button>
    </div>
    <section class="controls">
      <div class="pills" id="category-pills"></div>
      <input type="search" id="search" placeholder="Cercar projecte, estat o tasca..." />
      <select id="status-filter">
        <option value="all">Estat: Tots</option>
        <option value="recent">🟢 Recents (≤14d)</option>
        <option value="active">🟡 Actius (≤60d)</option>
        <option value="paused">⚪ Pausats (&gt;60d)</option>
        <option value="pending">📝 Amb pendents</option>
        <option value="dirty">🔀 Amb canvis Git</option>
      </select>
      <select id="sort">
        <option value="recent">Ordenar: Activitat recent</option>
        <option value="pending">Ordenar: Més pendents</option>
        <option value="name">Ordenar: Nom (A-Z)</option>
      </select>
      <label class="chk-label" id="prio-wrap" style="display:none;">
        <input type="checkbox" id="prio-only" /> Només prioritàries
      </label>
    </section>
    <section class="grid" id="grid"></section>
    <section class="task-board" id="task-board" style="display:none;"></section>
    <section class="task-board" id="activity-board" style="display:none;"></section>
    <section class="task-board" id="health-board" style="display:none;"></section>
  </main>

  <dialog id="modal">
    <div class="modal-head">
      <div>
        <div id="m-badge"></div>
        <h2 id="m-title" style="margin:0.35rem 0;"></h2>
      </div>
      <button class="close-btn" onclick="document.getElementById('modal').close()">✕</button>
    </div>
    <p id="m-estat" style="color:var(--muted);"></p>
    <div id="m-progress-wrap"></div>
    <div id="m-checkpoint-wrap"></div>
    <div id="m-commits-wrap"></div>
    <div id="m-health-wrap"></div>
    <div id="m-tasks-wrap"></div>
    <div id="m-actions" class="action-row"></div>
    <p id="m-links" style="margin-top:0.85rem;font-size:0.85rem;"></p>
  </dialog>

  <script>
    const DATA = {payload_json};
    let activeCat = "TOTS";
    let activeView = "projects";

    const esc = (s) => (s || "").replace(/[&<>"']/g, c => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]));
    const isPrio = (t) => /\b(PRIORITARI|URGENT|CRÍTIC|CRITIC|IMPORTANT)\b|⚠️/i.test(t || "");

    function gitBadgeHtml(p) {{
      const out = [];
      if (p.git_error) {{
        out.push(`<span class="missing-tag" title="No s'ha pogut consultar l'estat de Git (${{esc(p.git_error)}})">⚠️ Git?</span>`);
      }}
      const parts = [];
      if (p.git_dirty > 0) parts.push(`🔀 ${{p.git_dirty}}`);
      if (p.git_ahead > 0) parts.push(`⬆️ ${{p.git_ahead}}`);
      if (p.git_behind > 0) parts.push(`⬇️ ${{p.git_behind}}`);
      if (parts.length) out.push(`<span class="git-tag" title="Estat Git">${{parts.join(" ")}}</span>`);
      return out.join(" ");
    }}

    function progressHtml(p) {{
      const total = (p.done_count || 0) + (p.pending_count || 0);
      if (!total) return "";
      const pct = Math.round(((p.done_count || 0) / total) * 100);
      return `<div class="progress-wrap" title="${{p.done_count}}/${{total}} (${{pct}}%)"><div class="progress-bar" style="width:${{pct}}%"></div></div>`;
    }}

    function renderStats() {{
      const s = DATA.summary;
      document.getElementById("stats").innerHTML = `
        <div class="stat-card"><div class="stat-val">${{s.total_projects}}</div><div class="stat-lbl">Projectes totals</div></div>
        <div class="stat-card"><div class="stat-val">${{s.with_project_status}}</div><div class="stat-lbl">Amb PROJECT_STATUS.md</div></div>
        <div class="stat-card"><div class="stat-val">${{s.total_pending_tasks}}</div><div class="stat-lbl">Tasques pendents [ ]</div></div>
        <div class="stat-card"><div class="stat-val">${{s.recent_projects}}</div><div class="stat-lbl">Actius (darrers 14 dies)</div></div>
        <div class="stat-card"><div class="stat-val">${{s.dirty_projects || 0}}</div><div class="stat-lbl">Amb canvis Git</div></div>
      `;
      document.getElementById("tab-tasks").textContent = `✅ Tasques pendents (${{s.total_pending_tasks}})`;
      document.getElementById("tab-activity").textContent = `🕒 Activitat 14d (${{s.recent_commits_count || 0}})`;
      document.getElementById("tab-health").textContent = `🩺 Auditoria (${{s.health_issues_projects || 0}})`;

      const genDate = new Date((DATA.generated_at || "").replace(" ", "T"));
      if (!isNaN(genDate.getTime())) {{
        const hoursOld = (Date.now() - genDate.getTime()) / 3600000;
        if (hoursOld > 24) {{
          document.getElementById("stale-wrap").innerHTML = `<span class="stale-badge">⚠️ Fa ${{Math.floor(hoursOld / 24)}}d</span>`;
        }}
      }}
    }}

    function renderPills() {{
      const cats = ["TOTS", "EDU", "JOC", "NAS", "PERS", "ALTRE", "SENSE_STATUS"];
      const labels = {{ TOTS: "Tots", EDU: "EDU", JOC: "JOC", NAS: "NAS", PERS: "PERS", ALTRE: "Altres", SENSE_STATUS: "Sense PROJECT_STATUS" }};
      document.getElementById("category-pills").innerHTML = cats.map(c =>
        `<button class="pill ${{activeCat === c ? "active" : ""}}" onclick="setCat('${{c}}')">${{labels[c]}}</button>`
      ).join("");
    }}

    function setCat(c) {{ activeCat = c; renderPills(); renderCurrentView(); }}

    function setView(v) {{
      activeView = v;
      document.getElementById("tab-projects").classList.toggle("active", v === "projects");
      document.getElementById("tab-tasks").classList.toggle("active", v === "tasks");
      document.getElementById("tab-activity").classList.toggle("active", v === "activity");
      document.getElementById("tab-health").classList.toggle("active", v === "health");
      document.getElementById("grid").style.display = v === "projects" ? "grid" : "none";
      document.getElementById("task-board").style.display = v === "tasks" ? "flex" : "none";
      document.getElementById("activity-board").style.display = v === "activity" ? "flex" : "none";
      document.getElementById("health-board").style.display = v === "health" ? "flex" : "none";
      document.getElementById("sort").style.display = v === "projects" ? "" : "none";
      document.getElementById("prio-wrap").style.display = v === "tasks" ? "inline-flex" : "none";
      renderCurrentView();
    }}

    function copyText(btn, txt) {{
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(txt).then(() => {{
        const orig = btn.textContent;
        btn.textContent = "✅ Copiat!";
        setTimeout(() => {{ btn.textContent = orig; }}, 1400);
      }});
    }}

    function buildAgyPrompt(p) {{
      const lines = [`Reprenem el projecte "${{p.name}}" (${{p.status_file || "sense PROJECT_STATUS.md"}}).`];
      if (p.checkpoint) lines.push(`Punt de control actual: ${{p.checkpoint}}`);
      if (p.pending_tasks && p.pending_tasks.length) {{
        lines.push(`Tasca pendent principal (${{p.pending_count}} totals): ${{p.pending_tasks[0]}}`);
      }}
      if (p.health_issues && p.health_issues.length) {{
        lines.push(`Avisos d'auditoria a revisar: ${{p.health_issues.join(", ")}}.`);
      }}
      if (p.status_words > 2000) {{
        lines.push(`Compacta PROJECT_STATUS.md per deixar-lo sota les 2.000 paraules (actualment en té ${{p.status_words}}), movent l'històric de sessions antigues a HISTORIC_SESSIONS.md sense perdre cap detall.`);
      }}
      lines.push("Consulta la documentació i proposem el següent pas.");
      return lines.join("\\n");
    }}

    function extraBadgesHtml(p) {{
      const out = [];
      if (p.local_only) out.push(`<span class="local-tag" title="Projecte local fora del repositori Git">📍 Local</span>`);
      if (p.status_words > 2000) out.push(`<span class="word-tag" title="Supera el sostre de 2.000 paraules">📏 ${{p.status_words}}w</span>`);
      return out.join(" ");
    }}

    function openModalByName(name) {{
      const p = DATA.projects.find(x => x.name === name);
      if (!p) return;
      document.getElementById("m-badge").innerHTML = `<span class="badge cat-${{p.category}}">${{p.category}}</span> ${{extraBadgesHtml(p)}} · <span class="meta">${{esc(p.last_activity)}}</span> ${{gitBadgeHtml(p)}}`;
      document.getElementById("m-title").textContent = p.name;
      document.getElementById("m-estat").textContent = p.estat_general || "Sense resum d'estat general.";
      const total = (p.done_count || 0) + (p.pending_count || 0);
      document.getElementById("m-progress-wrap").innerHTML = total
        ? `<div class="meta" style="margin-bottom:0.25rem;">Progrés: ${{p.done_count}}/${{total}} completades (${{Math.round((p.done_count/total)*100)}}%)</div>${{progressHtml(p)}}`
        : "";
      document.getElementById("m-checkpoint-wrap").innerHTML = p.checkpoint
        ? `<strong style="display:block;margin-top:0.75rem;">Punt de control:</strong><p style="margin:0.25rem 0 0.75rem;">${{esc(p.checkpoint)}}</p>` : "";
      document.getElementById("m-commits-wrap").innerHTML = (p.recent_commits && p.recent_commits.length)
        ? `<strong style="display:block;margin-top:0.75rem;">Darrers commits (14d):</strong><div style="margin:0.25rem 0 0.75rem;">${{p.recent_commits.map(c => `<div class="commit-item"><span class="commit-date">${{esc(c.date)}}</span>${{esc(c.msg)}}</div>`).join("")}}</div>` : "";
      document.getElementById("m-health-wrap").innerHTML = (p.health_issues && p.health_issues.length)
        ? `<strong style="display:block;margin-top:0.75rem;">Avisos d'auditoria:</strong><div style="margin:0.25rem 0 0.5rem;">${{p.health_issues.map(h => `<span class="health-pill">⚠️ ${{esc(h)}}</span>`).join("")}}</div>` : "";
      document.getElementById("m-tasks-wrap").innerHTML = p.pending_tasks.length
        ? `<strong style="display:block;margin-top:0.75rem;">Tasques pendents (${{p.pending_count}}):</strong><ul class="task-list">${{p.pending_tasks.map(t => `<li>${{isPrio(t) ? '<span class="prio-badge">PRIORITARI</span> ' : ''}}${{esc(t)}}</li>`).join("")}}</ul>`
        : `<p class="meta">Cap tasca pendent [ ] detectada.</p>`;

      const actions = [];
      actions.push(`<button class="action-btn" onclick='copyText(this, buildAgyPrompt(DATA.projects.find(x => x.name === ${{JSON.stringify(p.name)}})))'>🤖 Copiar prompt CLI</button>`);
      if (p.full_path) {{
        actions.push(`<button class="action-btn" onclick='copyText(this, ${{JSON.stringify("cd " + JSON.stringify(p.full_path))}})'>📋 Copiar comanda cd</button>`);
        actions.push(`<button class="action-btn" onclick='copyText(this, ${{JSON.stringify(p.full_path)}})'>📂 Copiar ruta</button>`);
      }}
      if (p.github_url) {{
        actions.push(`<a class="action-btn" href="${{esc(p.github_url.replace(/\\.git$/, ''))}}" target="_blank">🔗 GitHub</a>`);
      }}
      document.getElementById("m-actions").innerHTML = actions.join("");
      const wordsInfo = p.status_words ? ` (${{p.status_words}} / 2000 paraules)` : "";
      document.getElementById("m-links").innerHTML = p.status_file ? `📄 Fitxer: <code>${{esc(p.status_file)}}</code>${{wordsInfo}}` : "";
      document.getElementById("modal").showModal();
    }}

    function getFilteredProjects() {{
      const q = document.getElementById("search").value.toLowerCase().trim();
      const st = document.getElementById("status-filter").value;
      return DATA.projects.filter(p => {{
        if (activeCat === "SENSE_STATUS" && p.has_project_status) return false;
        if (activeCat !== "TOTS" && activeCat !== "SENSE_STATUS" && p.category !== activeCat) return false;
        if (st === "recent" && p.activity_level !== "recent") return false;
        if (st === "active" && p.activity_level !== "active") return false;
        if (st === "paused" && p.activity_level !== "paused") return false;
        if (st === "pending" && p.pending_count === 0) return false;
        if (st === "dirty" && !(p.git_dirty > 0 || p.git_ahead > 0 || p.git_behind > 0)) return false;
        if (!q) return true;
        return (p.name + " " + p.estat_general + " " + p.checkpoint + " " + p.pending_tasks.join(" ")).toLowerCase().includes(q);
      }});
    }}

    function renderGrid() {{
      const sort = document.getElementById("sort").value;
      const list = getFilteredProjects();
      list.sort((a, b) => {{
        if (sort === "pending") return b.pending_count - a.pending_count || (b.last_activity || "").localeCompare(a.last_activity || "");
        if (sort === "name") return a.name.localeCompare(b.name);
        return (b.last_activity || "").localeCompare(a.last_activity || "");
      }});

      const dot = {{ recent: "🟢", active: "🟡", paused: "⚪" }};
      document.getElementById("grid").innerHTML = list.map(p => `
        <article class="card" tabindex="0" role="button" onclick='openModalByName(${{JSON.stringify(p.name)}})' onkeydown='if(event.key==="Enter"||event.key===" "){{event.preventDefault();openModalByName(${{JSON.stringify(p.name)}})}}'>
          <div class="card-head">
            <span><span class="badge cat-${{p.category}}">${{p.category}}</span> ${{extraBadgesHtml(p)}} ${{gitBadgeHtml(p)}}</span>
            <span class="meta">${{dot[p.activity_level] || "⚪"}} ${{esc(p.last_activity || "-")}}</span>
          </div>
          <div class="card-title">${{esc(p.name)}}</div>
          <div class="card-desc">${{esc(p.checkpoint || p.estat_general || "Sense descripció disponible.")}}</div>
          ${{progressHtml(p)}}
          <div class="card-foot">
            <span>${{p.has_project_status ? `✅ ${{p.done_count}} fetes` : `<span class="missing-tag">⚠️ Sense PROJECT_STATUS</span>`}}</span>
            <span class="${{p.pending_count > 0 ? "pending-tag" : ""}}">${{p.pending_count}} pendents</span>
          </div>
        </article>
      `).join("");
    }}

    function renderTasks() {{
      const q = document.getElementById("search").value.toLowerCase().trim();
      const prioOnly = document.getElementById("prio-only").checked;
      const projects = getFilteredProjects();
      const rows = [];
      for (const p of projects) {{
        for (const t of p.pending_tasks) {{
          const pr = isPrio(t);
          if (prioOnly && !pr) continue;
          if (q && !(p.name + " " + t).toLowerCase().includes(q)) continue;
          rows.push({{ project: p, text: t, prio: pr }});
        }}
      }}
      rows.sort((a, b) => (b.prio - a.prio) || (b.project.last_activity || "").localeCompare(a.project.last_activity || ""));
      const board = document.getElementById("task-board");
      if (!rows.length) {{
        board.innerHTML = `<p class="meta">Cap tasca pendent trobada amb aquests filtres.</p>`;
        return;
      }}
      board.innerHTML = rows.map(r => `
        <div class="task-row" tabindex="0" role="button" onclick='openModalByName(${{JSON.stringify(r.project.name)}})' onkeydown='if(event.key==="Enter"||event.key===" "){{event.preventDefault();openModalByName(${{JSON.stringify(r.project.name)}})}}'>
          <div>
            ${{r.prio ? '<span class="prio-badge">PRIORITARI</span> ' : ''}}
            <span>${{esc(r.text)}}</span>
          </div>
          <span class="badge cat-${{r.project.category}}" style="white-space:nowrap;">${{esc(r.project.name)}}</span>
        </div>
      `).join("");
    }}

    function renderActivity() {{
      const projects = getFilteredProjects();
      const items = [];
      for (const p of projects) {{
        for (const c of (p.recent_commits || [])) {{
          items.push({{ project: p, date: c.date, msg: c.msg }});
        }}
      }}
      items.sort((a, b) => b.date.localeCompare(a.date));
      const board = document.getElementById("activity-board");
      if (!items.length) {{
        board.innerHTML = `<p class="meta">Cap commit registrat els darrers 14 dies amb aquests filtres.</p>`;
        return;
      }}
      board.innerHTML = items.map(it => `
        <div class="task-row" tabindex="0" role="button" onclick='openModalByName(${{JSON.stringify(it.project.name)}})' onkeydown='if(event.key==="Enter"||event.key===" "){{event.preventDefault();openModalByName(${{JSON.stringify(it.project.name)}})}}'>
          <div><span class="commit-date">${{esc(it.date)}}</span><span>${{esc(it.msg)}}</span></div>
          <span class="badge cat-${{it.project.category}}" style="white-space:nowrap;">${{esc(it.project.name)}}</span>
        </div>
      `).join("");
    }}

    function renderHealth() {{
      const projects = getFilteredProjects().filter(p => p.health_issues && p.health_issues.length);
      projects.sort((a, b) => b.health_issues.length - a.health_issues.length || a.name.localeCompare(b.name));
      const board = document.getElementById("health-board");
      if (!projects.length) {{
        board.innerHTML = `<p class="meta">✅ Cap avís d'auditoria detectat amb aquests filtres!</p>`;
        return;
      }}
      board.innerHTML = projects.map(p => `
        <div class="task-row" tabindex="0" role="button" onclick='openModalByName(${{JSON.stringify(p.name)}})' onkeydown='if(event.key==="Enter"||event.key===" "){{event.preventDefault();openModalByName(${{JSON.stringify(p.name)}})}}'>
          <div>
            <strong>${{esc(p.name)}}</strong>
            <div style="margin-top:0.25rem;">${{p.health_issues.map(h => `<span class="health-pill">⚠️ ${{esc(h)}}</span>`).join("")}}</div>
          </div>
          <span class="badge cat-${{p.category}}" style="white-space:nowrap;">${{p.category}}</span>
        </div>
      `).join("");
    }}

    function renderCurrentView() {{
      if (activeView === "tasks") renderTasks();
      else if (activeView === "activity") renderActivity();
      else if (activeView === "health") renderHealth();
      else renderGrid();
    }}

    document.getElementById("search").addEventListener("input", renderCurrentView);
    document.getElementById("status-filter").addEventListener("change", renderCurrentView);
    document.getElementById("sort").addEventListener("change", renderCurrentView);
    document.getElementById("prio-only").addEventListener("change", renderCurrentView);
    renderStats();
    renderPills();
    renderCurrentView();
  </script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Indexador i coordinador de projectes AGY.")
    parser.add_argument("--version", action="version", version=f"scan_projects.py {KIT_VERSION}")
    parser.add_argument("--root", help="Ruta arrel del workspace (per defecte autodetectada).")
    parser.add_argument("--out-dir", help="Directori de sortida (per defecte <root>).")
    args = parser.parse_args()

    root = detect_workspace_root(args.root)
    out_dir = Path(args.out_dir).resolve() if args.out_dir else root
    out_dir.mkdir(parents=True, exist_ok=True)

    data = scan_workspace(root)

    (out_dir / "WORKSPACE_INDEX.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (out_dir / "WORKSPACE_DASHBOARD.md").write_text(
        render_markdown(data), encoding="utf-8"
    )
    (out_dir / "WORKSPACE_DASHBOARD.html").write_text(
        render_html(data), encoding="utf-8"
    )

    s = data["summary"]
    print(
        f"[OK] Indexats {s['total_projects']} projectes "
        f"({s['with_project_status']} amb PROJECT_STATUS.md, "
        f"{s['total_pending_tasks']} tasques pendents)."
    )
    print(f"     -> {out_dir / 'WORKSPACE_INDEX.json'}")
    print(f"     -> {out_dir / 'WORKSPACE_DASHBOARD.md'}")
    print(f"     -> {out_dir / 'WORKSPACE_DASHBOARD.html'}")


if __name__ == "__main__":
    main()
