"""
Generador de la Demo Interactiva del Coordinador del Workspace (demo.html)
amb 10 projectes ficticis realistes i 0 dades personals.
"""

import html
import json
from typing import Any, Dict


def get_demo_dataset(lang: str) -> Dict[str, Any]:
    """Retorna un conjunt de 10 projectes ficticis demostratius (tots inventats)."""
    projects = [
        {
            "name": "EDU - Generador Rubriques Aula",
            "category": "EDU",
            "has_project_status": True,
            "status_file": "EDU - Generador Rubriques Aula/PROJECT_STATUS.md",
            "status_words": 1180,
            "local_only": False,
            "full_path": "/workspace/EDU - Generador Rubriques Aula",
            "github_url": "https://github.com/example-org/demo-rubriques",
            "last_activity": "2026-12-06",
            "activity_level": "recent",
            "git_dirty": 0,
            "git_ahead": 0,
            "git_behind": 0,
            "recent_commits": [
                {"date": "2026-12-06", "msg": "feat: exportacio PDF en taula compacta"},
                {"date": "2026-12-03", "msg": "fix: contrast WCAG en mode impressio"},
            ],
            "health_issues": [],
            "estat_general": "Aplicacio web 100% client-side en produccio per elaborar rubriques competencials.",
            "checkpoint": "Exportacio PDF i CSV validada. Pendent incorporar plantilla de coavaluacio d'alumnat.",
            "done_count": 18,
            "pending_count": 3,
            "pending_tasks": [
                "PRIORITARI: Afegir vista simplificada de coavaluacio per a l'alumnat.",
                "Permetre importar criteris des de JSON obert.",
                "Revisar traduccio d'etiquetes d'impressio.",
            ],
        },
        {
            "name": "EDU - Quadern Seguiment Projectes",
            "category": "EDU",
            "has_project_status": True,
            "status_file": "EDU - Quadern Seguiment Projectes/PROJECT_STATUS.md",
            "status_words": 3420,
            "local_only": False,
            "full_path": "/workspace/EDU - Quadern Seguiment Projectes",
            "github_url": "https://github.com/example-org/demo-quadern",
            "last_activity": "2026-12-04",
            "activity_level": "recent",
            "git_dirty": 2,
            "git_ahead": 1,
            "git_behind": 0,
            "recent_commits": [
                {"date": "2026-12-04", "msg": "feat: filtre trimestral per competencies"},
            ],
            "health_issues": [
                "PROJECT_STATUS > 2000w (3420w -> HISTORIC_SESSIONS.md)"
            ],
            "estat_general": "Projecte vetera amb 24 sessions acumulades; demostra l'avis de sostre de 2.000 paraules.",
            "checkpoint": "Calcul automatic de mitjanes ponderades operatiu. Cal compactar l'historic de sessions.",
            "done_count": 41,
            "pending_count": 4,
            "pending_tasks": [
                "PRIORITARI: Compactar PROJECT_STATUS.md movent 20 sessions antigues a HISTORIC_SESSIONS.md.",
                "Validar filtres RGPD de rclone per a fulls .xlsx de prova.",
                "Afegir exportacio resum per a reunions de cicle.",
                "Actualitzar captures al README.md.",
            ],
        },
        {
            "name": "EDU - Planificador Sortides Escolars",
            "category": "EDU",
            "has_project_status": True,
            "status_file": "EDU - Planificador Sortides Escolars/PROJECT_STATUS.md",
            "status_words": 890,
            "local_only": False,
            "full_path": "/workspace/EDU - Planificador Sortides Escolars",
            "github_url": "https://github.com/example-org/demo-sortides",
            "last_activity": "2026-11-28",
            "activity_level": "recent",
            "git_dirty": 0,
            "git_ahead": 0,
            "git_behind": 0,
            "recent_commits": [
                {"date": "2026-11-28", "msg": "docs: checklist d'autoritzacions i transport"},
            ],
            "health_issues": [],
            "estat_general": "Eina de llista de verificacio i pressupost d'autocars per a sortides.",
            "checkpoint": "Generador de full d'autoritzacio en HTML imprimible llest.",
            "done_count": 9,
            "pending_count": 2,
            "pending_tasks": [
                "Afegir calcul automatic de rati d'acompanyants per etapa.",
                "Desar plantilles habituals al localStorage.",
            ],
        },
        {
            "name": "JOC - Trivial Calcul Mental",
            "category": "JOC",
            "has_project_status": True,
            "status_file": "JOC - Trivial Calcul Mental/PROJECT_STATUS.md",
            "status_words": 1040,
            "local_only": False,
            "full_path": "/workspace/JOC - Trivial Calcul Mental",
            "github_url": "https://github.com/example-org/demo-trivial-calcul",
            "last_activity": "2026-12-01",
            "activity_level": "recent",
            "git_dirty": 0,
            "git_ahead": 0,
            "git_behind": 0,
            "recent_commits": [
                {"date": "2026-12-01", "msg": "feat: mode pantalla interactiva per equips"},
            ],
            "health_issues": [],
            "estat_general": "Joc projectable per a pissarra digital amb 3 nivells adaptatius.",
            "checkpoint": "Mode equips i temporitzador sense so estressant validats a l'aula.",
            "done_count": 14,
            "pending_count": 2,
            "pending_tasks": [
                "Afegir banc de fraccions equivalents per a Cicle Superior.",
                "Incorporar dreceres de teclat per al docent.",
            ],
        },
        {
            "name": "JOC - Passaparaula Ciencies",
            "category": "JOC",
            "has_project_status": True,
            "status_file": "JOC - Passaparaula Ciencies/PROJECT_STATUS.md",
            "status_words": 640,
            "local_only": False,
            "full_path": "/workspace/JOC - Passaparaula Ciencies",
            "github_url": "https://github.com/example-org/demo-passaparaula",
            "last_activity": "2026-10-18",
            "activity_level": "active",
            "git_dirty": 0,
            "git_ahead": 0,
            "git_behind": 0,
            "recent_commits": [],
            "health_issues": ["Sense README.md"],
            "estat_general": "Rosco interactiu amb editor JSON de definicions per a ciencies naturals.",
            "checkpoint": "Motor del rosco completat; pendent documentar el format JSON al README.",
            "done_count": 11,
            "pending_count": 2,
            "pending_tasks": [
                "Redactar README.md amb exemple de fitxer de preguntes.",
                "Afegir opcio de lectura en veu alta amb Web Speech API.",
            ],
        },
        {
            "name": "NAS - Backup 3-2-1 Docker Stack",
            "category": "NAS",
            "has_project_status": True,
            "status_file": "NAS - Backup 3-2-1 Docker Stack/PROJECT_STATUS.md",
            "status_words": 1520,
            "local_only": False,
            "full_path": "/workspace/NAS - Backup 3-2-1 Docker Stack",
            "github_url": "https://github.com/example-org/demo-backup-stack",
            "last_activity": "2026-12-06",
            "activity_level": "recent",
            "git_dirty": 0,
            "git_ahead": 0,
            "git_behind": 0,
            "recent_commits": [
                {"date": "2026-12-06", "msg": "chore: alerta OAuth client_id propi per rclone"},
                {"date": "2026-12-02", "msg": "feat: regeneracio automatica cada 15 min"},
            ],
            "health_issues": [],
            "estat_general": "Contenidor Alpine 24/7 per a NAS/Mini-PC/Raspberry Pi amb Git + rclone.",
            "checkpoint": "Sincronitzacio bidireccional estable cada 15 minuts i snapshots Btrfs verificats.",
            "done_count": 19,
            "pending_count": 2,
            "pending_tasks": [
                "PRIORITARI: Configurar Client ID OAuth propi de Google Cloud a rclone.conf.",
                "Documentar desplegament equivalent en Raspberry Pi 5 amb SSD NVMe.",
            ],
        },
        {
            "name": "Domotica Local (Demo Només-Local)",
            "category": "NAS",
            "has_project_status": True,
            "status_file": "../Domotica Local/PROJECT_STATUS.md",
            "status_words": 1680,
            "local_only": True,
            "full_path": "/workspace-local/Domotica Local",
            "github_url": "",
            "last_activity": "2026-11-29",
            "activity_level": "recent",
            "git_dirty": 0,
            "git_ahead": 0,
            "git_behind": 0,
            "recent_commits": [],
            "health_issues": [],
            "estat_general": "Exemple de projecte vinculat via extra-projects.json fora de Git per privacitat.",
            "checkpoint": "PROJECT_STATUS.md compactat de 16.000 a 1.680 paraules (-89%) amb historic separat.",
            "done_count": 28,
            "pending_count": 2,
            "pending_tasks": [
                "Validar automatitzacio bioclimatica d'hivern en dies ennuvolats.",
                "Comprovar llindar de luminositat nocturna a 5 lux.",
            ],
        },
        {
            "name": "PERS - Analitzador Rutes GPX",
            "category": "PERS",
            "has_project_status": True,
            "status_file": "PERS - Analitzador Rutes GPX/PROJECT_STATUS.md",
            "status_words": 910,
            "local_only": False,
            "full_path": "/workspace/PERS - Analitzador Rutes GPX",
            "github_url": "https://github.com/example-org/demo-gpx",
            "last_activity": "2026-11-12",
            "activity_level": "active",
            "git_dirty": 0,
            "git_ahead": 0,
            "git_behind": 0,
            "recent_commits": [],
            "health_issues": [],
            "estat_general": "Visualitzador client-side de perfils d'elevacio i desnivell acumulat GPX.",
            "checkpoint": "Grafic SVG d'altimetria i exportacio resum en imatge funcionals.",
            "done_count": 8,
            "pending_count": 1,
            "pending_tasks": [
                "Afegir comparador de dues rutes superposades.",
            ],
        },
        {
            "name": "PERS - Lector RSS Sense Soroll",
            "category": "PERS",
            "has_project_status": True,
            "status_file": "PERS - Lector RSS Sense Soroll/PROJECT_STATUS.md",
            "status_words": 510,
            "local_only": False,
            "full_path": "/workspace/PERS - Lector RSS Sense Soroll",
            "github_url": "https://github.com/example-org/demo-rss",
            "last_activity": "2026-09-14",
            "activity_level": "paused",
            "git_dirty": 0,
            "git_ahead": 0,
            "git_behind": 0,
            "recent_commits": [],
            "health_issues": [],
            "estat_general": "Prototip en pausa d'agregador lleuger de blogs educatius i tecnologics.",
            "checkpoint": "Importacio OPML operativa; en pausa mentre es prioritzen eines d'aula.",
            "done_count": 5,
            "pending_count": 1,
            "pending_tasks": [
                "Afegir exportacio setmanal a Markdown.",
            ],
        },
        {
            "name": "EDU - Plantilles Informes Trimestrals",
            "category": "EDU",
            "has_project_status": True,
            "status_file": "EDU - Plantilles Informes Trimestrals/PROJECT_STATUS.md",
            "status_words": 1240,
            "local_only": False,
            "full_path": "/workspace/EDU - Plantilles Informes Trimestrals",
            "github_url": "https://github.com/example-org/demo-informes",
            "last_activity": "2026-12-05",
            "activity_level": "recent",
            "git_dirty": 0,
            "git_ahead": 0,
            "git_behind": 0,
            "recent_commits": [
                {"date": "2026-12-05", "msg": "docs: exemple anonimitzat de banc de comentaris"},
            ],
            "health_issues": [],
            "estat_general": "Banc modular de comentaris qualitatius amb exportacio local (zero dades al nuvol).",
            "checkpoint": "Validacio de filtres per trimestre i idioma completada.",
            "done_count": 16,
            "pending_count": 2,
            "pending_tasks": [
                "Afegir comprovador de longitud maxima de paragraf.",
                "Crear guia rapida de 1 pagina per al claustre.",
            ],
        },
    ]

    return {
        "generated_at": "2026-12-07 15:00",
        "workspace_root": "/demo-workspace",
        "summary": {
            "total_projects": len(projects),
            "with_project_status": len(projects),
            "without_project_status": 0,
            "total_pending_tasks": sum(p["pending_count"] for p in projects),
            "recent_projects": sum(1 for p in projects if p["activity_level"] == "recent"),
            "dirty_projects": sum(1 for p in projects if p["git_dirty"] > 0),
            "health_issues_projects": sum(1 for p in projects if p["health_issues"]),
            "over_word_limit_projects": sum(1 for p in projects if p["status_words"] > 2000),
            "transverse_memory_words": 325,
            "recent_commits_count": sum(len(p["recent_commits"]) for p in projects),
        },
        "projects": projects,
    }


def render_demo_html(lang: str, ui: Dict[str, str], miae_url: str) -> str:
    payload = json.dumps(get_demo_dataset(lang), ensure_ascii=False).replace("</", "<\\/")
    t = lambda k: html.escape(ui[k])

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{t('demo_title')} · {t('site_title')}</title>
  <link rel="icon" type="image/svg+xml" href="../assets/favicon.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../assets/style.css" />
  <style>
    .demo-banner {{
      background: var(--terra-soft);
      border-bottom: 1px solid var(--terra);
      padding: 0.6rem 1.25rem;
      font-size: 0.86rem;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 0.75rem;
    }}
    .demo-banner strong {{ color: var(--terra); }}
    .coord-controls {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.65rem;
      align-items: center;
      margin-block: 1rem 1.25rem;
    }}
    .coord-pills {{ display: flex; flex-wrap: wrap; gap: 0.35rem; }}
    .coord-pill {{
      border: 1px solid var(--border-default);
      background: var(--bg-surface);
      color: var(--text-secondary);
      padding: 0.36rem 0.72rem;
      border-radius: 999px;
      cursor: pointer;
      font-size: 0.82rem;
      font-weight: 700;
    }}
    .coord-pill.active {{
      background: var(--accent);
      color: var(--accent-ink);
      border-color: var(--accent);
    }}
    .coord-input {{
      background: var(--bg-surface);
      color: var(--text-primary);
      border: 1px solid var(--border-default);
      border-radius: var(--radius-sm);
      padding: 0.44rem 0.72rem;
      font-size: 0.88rem;
    }}
    .coord-search {{ flex: 1; min-width: 210px; }}
    .coord-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
      gap: 1rem;
    }}
    .p-card {{
      background: var(--bg-surface);
      border: 1px solid var(--border-default);
      border-radius: var(--radius-md);
      padding: 1rem 1.1rem;
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
      cursor: pointer;
      transition: border-color 0.15s;
    }}
    .p-card:hover {{ border-color: var(--accent); }}
    .p-head {{ display: flex; justify-content: space-between; align-items: center; gap: 0.5rem; font-size: 0.78rem; }}
    .p-badge {{
      font-family: var(--font-mono);
      font-size: 0.72rem;
      font-weight: 700;
      padding: 0.14rem 0.5rem;
      border-radius: 5px;
      background: var(--accent-soft);
      color: var(--accent);
    }}
    .p-badge.warn {{ background: var(--terra-soft); color: var(--terra); }}
    .p-badge.local {{ background: var(--green-soft); color: var(--green); }}
    .p-title {{ font-weight: 700; font-size: 0.98rem; color: var(--text-primary); }}
    .p-desc {{ font-size: 0.84rem; color: var(--text-secondary); }}
    .p-prog {{ height: 5px; background: var(--bg-subtle); border-radius: 999px; overflow: hidden; }}
    .p-prog-bar {{ height: 100%; background: var(--green); }}
    .p-foot {{
      margin-top: auto;
      padding-top: 0.5rem;
      border-top: 1px solid var(--border-default);
      display: flex;
      justify-content: space-between;
      font-family: var(--font-mono);
      font-size: 0.76rem;
      color: var(--text-muted);
    }}
    .row-list {{ display: flex; flex-direction: column; gap: 0.55rem; }}
    .row-item {{
      background: var(--bg-surface);
      border: 1px solid var(--border-default);
      border-radius: var(--radius-sm);
      padding: 0.75rem 1rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 0.75rem;
      cursor: pointer;
    }}
    .row-item:hover {{ border-color: var(--accent); }}
    dialog.demo-modal {{
      background: var(--bg-surface);
      color: var(--text-primary);
      border: 1px solid var(--border-strong);
      border-radius: var(--radius-lg);
      max-width: 720px;
      width: 92%;
      padding: 1.5rem;
    }}
    dialog.demo-modal::backdrop {{ background: rgba(14, 19, 23, 0.65); }}
    .modal-top {{ display: flex; justify-content: space-between; align-items: start; gap: 1rem; }}
  </style>
</head>
<body>
  <div class="demo-banner">
    <div><strong>DEMO INTERACTIVA (FICTIVE DATA):</strong> {t('demo_banner')}</div>
    <div style="display:flex;gap:0.5rem;align-items:center;">
      <a class="btn btn-secondary" style="padding:0.3rem 0.7rem;font-size:0.8rem;" href="coordinador.html">← {t('demo_back')}</a>
      <button id="theme-toggle" class="theme-btn" type="button" data-label-dark="{t('theme_dark')}" data-label-light="{t('theme_light')}">☾</button>
    </div>
  </div>

  <main class="page-main">
    <span class="eyebrow">scan_projects.py · LIVE DEMO</span>
    <h1>{t('demo_title')}</h1>
    <p class="lead">{t('demo_intro')}</p>

    <section class="grid-4" id="d-stats"></section>

    <div class="tabs-bar" role="tablist" style="margin-top:1.25rem;">
      <button class="tab-trigger" id="dt-proj" role="tab" aria-selected="true" onclick="dSetView('projects')">{t('demo_tab_projects')}</button>
      <button class="tab-trigger" id="dt-tasks" role="tab" aria-selected="false" onclick="dSetView('tasks')">{t('demo_tab_tasks')}</button>
      <button class="tab-trigger" id="dt-act" role="tab" aria-selected="false" onclick="dSetView('activity')">{t('demo_tab_activity')}</button>
      <button class="tab-trigger" id="dt-health" role="tab" aria-selected="false" onclick="dSetView('health')">{t('demo_tab_health')}</button>
    </div>

    <search class="coord-controls">
      <div class="coord-pills" id="d-pills"></div>
      <input type="search" id="d-search" class="coord-input coord-search" placeholder="{t('demo_search_ph')}" aria-label="{t('demo_search_ph')}" />
      <select id="d-status" class="coord-input" aria-label="Filter">
        <option value="all">{t('demo_f_all')}</option>
        <option value="recent">{t('demo_f_recent')}</option>
        <option value="dirty">{t('demo_f_dirty')}</option>
        <option value="over">{t('demo_f_over')}</option>
      </select>
    </search>

    <section class="coord-grid" id="d-grid"></section>
    <section class="row-list" id="d-tasks" hidden></section>
    <section class="row-list" id="d-act" hidden></section>
    <section class="row-list" id="d-health" hidden></section>
  </main>

  <dialog id="d-modal" class="demo-modal">
    <div class="modal-top">
      <div>
        <div id="dm-meta"></div>
        <h2 id="dm-title" style="margin:0.35rem 0;"></h2>
      </div>
      <button class="btn btn-secondary" type="button" onclick="document.getElementById('d-modal').close()">✕</button>
    </div>
    <p id="dm-estat"></p>
    <div id="dm-body"></div>
    <div class="cta-row" id="dm-actions"></div>
  </dialog>

  <footer class="app-footer">
    <div class="footer-content">
      <div class="footer-badge">
        <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener noreferrer">
          <img src="https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/by-sa.svg" alt="CC BY-SA 4.0" width="88" height="31" />
        </a>
      </div>
      <p class="footer-line1">© David Cordones · 2026</p>
      <p>{t('footer_lic')} · <a href="{miae_url}" target="_blank" rel="noopener noreferrer">{t('footer_miae')}</a></p>
    </div>
  </footer>

  <script src="../assets/app.js"></script>
  <script>
    const D = {payload};
    let dCat = "ALL";
    let dView = "projects";
    const esc = (s) => (s || "").replace(/[&<>"']/g, c => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]));

    function dStats() {{
      const s = D.summary;
      document.getElementById("d-stats").innerHTML = `
        <div class="metric-card"><div class="metric-val">${{s.total_projects}}</div><div class="metric-lbl">{t('demo_m_proj')}</div></div>
        <div class="metric-card"><div class="metric-val">${{s.total_pending_tasks}}</div><div class="metric-lbl">{t('demo_m_tasks')}</div></div>
        <div class="metric-card"><div class="metric-val terra">${{s.over_word_limit_projects}}</div><div class="metric-lbl">&gt; 2.000w</div></div>
        <div class="metric-card"><div class="metric-val green">${{s.transverse_memory_words}}w</div><div class="metric-lbl">PROFILE + INDEX (&lt;=400w)</div></div>
      `;
    }}

    function dPills() {{
      const cats = ["ALL", "EDU", "JOC", "NAS", "PERS"];
      document.getElementById("d-pills").innerHTML = cats.map(c =>
        `<button type="button" class="coord-pill ${{dCat === c ? 'active' : ''}}" onclick="dSetCat('${{c}}')">${{c}}</button>`
      ).join("");
    }}
    function dSetCat(c) {{ dCat = c; dPills(); dRender(); }}

    function dSetView(v) {{
      dView = v;
      [["dt-proj","projects","d-grid"],["dt-tasks","tasks","d-tasks"],["dt-act","activity","d-act"],["dt-health","health","d-health"]].forEach(([bid,name,sid]) => {{
        document.getElementById(bid).setAttribute("aria-selected", String(name === v));
        document.getElementById(sid).hidden = name !== v;
      }});
      dRender();
    }}

    function dFilter() {{
      const q = document.getElementById("d-search").value.toLowerCase().trim();
      const st = document.getElementById("d-status").value;
      return D.projects.filter(p => {{
        if (dCat !== "ALL" && p.category !== dCat) return false;
        if (st === "recent" && p.activity_level !== "recent") return false;
        if (st === "dirty" && p.git_dirty === 0) return false;
        if (st === "over" && p.status_words <= 2000) return false;
        if (!q) return true;
        return (p.name + " " + p.estat_general + " " + p.checkpoint + " " + p.pending_tasks.join(" ")).toLowerCase().includes(q);
      }});
    }}

    function dPrompt(p) {{
      const lines = [`Project: "${{p.name}}" (${{p.status_file}}).`];
      if (p.checkpoint) lines.push(`Checkpoint: ${{p.checkpoint}}`);
      if (p.pending_tasks.length) lines.push(`Top pending task (${{p.pending_count}} total): ${{p.pending_tasks[0]}}`);
      if (p.status_words > 2000) lines.push(`Compact PROJECT_STATUS.md under 2,000 words (currently ${{p.status_words}}w) by moving older sessions to HISTORIC_SESSIONS.md losslessly.`);
      return lines.join("\\n");
    }}

    function dOpen(name) {{
      const p = D.projects.find(x => x.name === name);
      if (!p) return;
      const tags = [`<span class="p-badge">${{p.category}}</span>`];
      if (p.local_only) tags.push(`<span class="p-badge local">LOCAL</span>`);
      if (p.status_words > 2000) tags.push(`<span class="p-badge warn">${{p.status_words}}w &gt; 2000w</span>`);
      if (p.git_dirty > 0) tags.push(`<span class="p-badge warn">Git: ${{p.git_dirty}}</span>`);
      document.getElementById("dm-meta").innerHTML = tags.join(" ") + ` · <span style="font-family:var(--font-mono);font-size:0.8rem;">${{p.last_activity}}</span>`;
      document.getElementById("dm-title").textContent = p.name;
      document.getElementById("dm-estat").textContent = p.estat_general;
      document.getElementById("dm-body").innerHTML = `
        <p><strong>Checkpoint:</strong> ${{esc(p.checkpoint)}}</p>
        <p><strong>PROJECT_STATUS.md:</strong> <code>${{esc(p.status_file)}}</code> (${{p.status_words}} / 2000w)</p>
        <ul>${{p.pending_tasks.map(x => `<li>${{esc(x)}}</li>`).join("")}}</ul>
      `;
      const promptTxt = dPrompt(p);
      document.getElementById("dm-actions").innerHTML = `
        <button type="button" class="btn btn-primary" id="dm-copy-btn">🤖 {t('demo_copy_prompt')}</button>
        <button type="button" class="btn btn-secondary" id="dm-cd-btn">📋 cd</button>
      `;
      document.getElementById("dm-copy-btn").onclick = (ev) => {{
        navigator.clipboard?.writeText(promptTxt);
        ev.target.textContent = "✅ OK";
      }};
      document.getElementById("dm-cd-btn").onclick = (ev) => {{
        navigator.clipboard?.writeText('cd "' + p.full_path + '"');
        ev.target.textContent = "✅ OK";
      }};
      document.getElementById("d-modal").showModal();
    }}

    function dRender() {{
      const list = dFilter();
      if (dView === "projects") {{
        document.getElementById("d-grid").innerHTML = list.map(p => {{
          const tot = p.done_count + p.pending_count;
          const pct = tot ? Math.round((p.done_count / tot) * 100) : 0;
          return `<article class="p-card" tabindex="0" role="button" onclick='dOpen(${{JSON.stringify(p.name)}})' onkeydown='if(event.key==="Enter"||event.key===" "){{event.preventDefault();dOpen(${{JSON.stringify(p.name)}})}}'>
            <div class="p-head">
              <span><span class="p-badge">${{p.category}}</span> ${{p.local_only ? '<span class="p-badge local">LOCAL</span>' : ''}} ${{p.status_words > 2000 ? '<span class="p-badge warn">' + p.status_words + 'w</span>' : ''}} ${{p.git_dirty ? '<span class="p-badge warn">Git ' + p.git_dirty + '</span>' : ''}}</span>
              <span>${{p.last_activity}}</span>
            </div>
            <div class="p-title">${{esc(p.name)}}</div>
            <div class="p-desc">${{esc(p.checkpoint)}}</div>
            <div class="p-prog"><div class="p-prog-bar" style="width:${{pct}}%"></div></div>
            <div class="p-foot"><span>${{p.done_count}} done · ${{p.status_words}}w</span><span>${{p.pending_count}} [ ]</span></div>
          </article>`;
        }}).join("");
      }} else if (dView === "tasks") {{
        const rows = [];
        list.forEach(p => p.pending_tasks.forEach(tk => rows.push({{ p, tk }})));
        document.getElementById("d-tasks").innerHTML = rows.map(r =>
          `<div class="row-item" tabindex="0" role="button" onclick='dOpen(${{JSON.stringify(r.p.name)}})'><span>${{esc(r.tk)}}</span><span class="p-badge">${{esc(r.p.name)}}</span></div>`
        ).join("");
      }} else if (dView === "activity") {{
        const rows = [];
        list.forEach(p => p.recent_commits.forEach(c => rows.push({{ p, c }})));
        rows.sort((a,b) => b.c.date.localeCompare(a.c.date));
        document.getElementById("d-act").innerHTML = rows.map(r =>
          `<div class="row-item" tabindex="0" role="button" onclick='dOpen(${{JSON.stringify(r.p.name)}})'><span><code>${{r.c.date}}</code> ${{esc(r.c.msg)}}</span><span class="p-badge">${{esc(r.p.name)}}</span></div>`
        ).join("");
      }} else {{
        const bad = list.filter(p => p.health_issues.length);
        document.getElementById("d-health").innerHTML = bad.map(p =>
          `<div class="row-item" tabindex="0" role="button" onclick='dOpen(${{JSON.stringify(p.name)}})'><div><strong>${{esc(p.name)}}</strong><div>${{p.health_issues.map(h => `<span class="p-badge warn">${{esc(h)}}</span>`).join(" ")}}</div></div><span class="p-badge">${{p.category}}</span></div>`
        ).join("");
      }}
    }}

    document.getElementById("d-search").addEventListener("input", dRender);
    document.getElementById("d-status").addEventListener("change", dRender);
    dStats();
    dPills();
    dRender();
  </script>
</body>
</html>
"""
