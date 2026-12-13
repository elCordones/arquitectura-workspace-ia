"""
Generador de diagrames tecnics vectorials SVG originals per a Arquitectura de Workspace IA.
Tots els SVGs usen variables CSS del tema (--bg-surface, --accent, --terra, --green, --svg-ink)
per adaptar-se automaticament a mode clar i fosc, amb etiquetes localitzades en 5 idiomes.
"""

from html import escape
from typing import Dict

from shell import VERSION


def _e(s: str) -> str:
    return escape(s or "")


def svg_brand_mark() -> str:
    return """<svg class="brand-mark" viewBox="0 0 64 64" fill="none" aria-hidden="true">
  <rect width="64" height="64" rx="14" fill="var(--accent)"/>
  <path d="M32 10L52 21V43L32 54L12 43V21L32 10Z" stroke="var(--accent-ink)" stroke-width="2.5" stroke-linejoin="round" opacity="0.9"/>
  <path d="M32 10V32M32 32L52 21M32 32L12 21" stroke="var(--accent-ink)" stroke-width="2" stroke-linecap="round" opacity="0.55"/>
  <path d="M20 38L32 45L44 38" stroke="var(--terra)" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="32" cy="32" r="3.6" fill="var(--terra)"/>
</svg>"""


def svg_hero_blueprint(lbl: Dict[str, str]) -> str:
    return f"""<svg viewBox="0 0 920 390" role="img" aria-labelledby="hero-svg-t hero-svg-d" xmlns="http://www.w3.org/2000/svg">
  <title id="hero-svg-t">{_e(lbl['hero_title'])}</title>
  <desc id="hero-svg-d">{_e(lbl['hero_desc'])}</desc>
  <defs>
    <pattern id="bp-grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="var(--border-default)" stroke-width="0.6" opacity="0.55"/>
    </pattern>
    <marker id="arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-terra" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--terra)"/>
    </marker>
  </defs>

  <rect x="0" y="0" width="920" height="390" rx="10" fill="var(--svg-panel)"/>
  <rect x="0" y="0" width="920" height="390" rx="10" fill="url(#bp-grid)"/>

  <!-- Top architectural header bar -->
  <text x="28" y="34" font-family="var(--font-mono)" font-size="11" font-weight="700" fill="var(--accent)" letter-spacing="1.2">BLUEPRINT · WORKSPACE ARCHITECTURE v{VERSION}</text>
  <text x="892" y="34" text-anchor="end" font-family="var(--font-mono)" font-size="11" fill="var(--svg-muted)">AGY CLI · CLAUDE CODE · CODEX · GEMINI CLI</text>
  <line x1="28" y1="46" x2="892" y2="46" stroke="var(--border-default)" stroke-width="1"/>

  <!-- PILLAR 1: BOUNDED MEMORY -->
  <g transform="translate(28, 66)">
    <rect width="262" height="248" rx="10" fill="var(--svg-bg)" stroke="var(--accent)" stroke-width="1.6"/>
    <rect width="262" height="36" rx="10" fill="var(--accent-soft)"/>
    <text x="16" y="23" font-family="var(--font-mono)" font-size="11.5" font-weight="700" fill="var(--accent)">01 · {_e(lbl['p1_head'])}</text>

    <rect x="16" y="50" width="230" height="38" rx="6" fill="var(--svg-panel)" stroke="var(--border-default)"/>
    <text x="26" y="67" font-family="var(--font-sans)" font-size="11.5" font-weight="700" fill="var(--svg-ink)">{_e(lbl['p1_l1'])}</text>
    <text x="26" y="81" font-family="var(--font-mono)" font-size="9.5" fill="var(--accent)">~350w · {_e(lbl['always'])}</text>

    <rect x="16" y="96" width="230" height="38" rx="6" fill="var(--svg-panel)" stroke="var(--border-default)"/>
    <text x="26" y="113" font-family="var(--font-sans)" font-size="11.5" font-weight="700" fill="var(--svg-ink)">{_e(lbl['p1_l2'])}</text>
    <text x="26" y="127" font-family="var(--font-mono)" font-size="9.5" fill="var(--accent)">&lt;= 400w · {_e(lbl['shared'])}</text>

    <rect x="16" y="142" width="230" height="40" rx="6" fill="var(--terra-soft)" stroke="var(--terra)" stroke-dasharray="4 2"/>
    <text x="26" y="159" font-family="var(--font-sans)" font-size="11.5" font-weight="700" fill="var(--svg-ink)">PROJECT_STATUS.md</text>
    <text x="26" y="174" font-family="var(--font-mono)" font-size="9.5" fill="var(--terra)">&lt;= 2.000w · {_e(lbl['per_proj'])}</text>

    <rect x="16" y="192" width="230" height="40" rx="6" fill="var(--svg-panel)" stroke="var(--border-default)"/>
    <text x="26" y="209" font-family="var(--font-sans)" font-size="11" font-weight="600" fill="var(--svg-muted)">HISTORIC_SESSIONS.md</text>
    <text x="26" y="224" font-family="var(--font-mono)" font-size="9.5" fill="var(--svg-muted)">{_e(lbl['on_demand'])}</text>
  </g>

  <!-- Connector 1 -> 2 -->
  <line x1="290" y1="190" x2="325" y2="190" stroke="var(--accent)" stroke-width="2" marker-end="url(#arr-teal)"/>

  <!-- PILLAR 2: COORDINATOR -->
  <g transform="translate(329, 66)">
    <rect width="262" height="248" rx="10" fill="var(--svg-bg)" stroke="var(--accent)" stroke-width="1.6"/>
    <rect width="262" height="36" rx="10" fill="var(--accent-soft)"/>
    <text x="16" y="23" font-family="var(--font-mono)" font-size="11.5" font-weight="700" fill="var(--accent)">02 · {_e(lbl['p2_head'])}</text>

    <rect x="16" y="50" width="230" height="44" rx="6" fill="var(--svg-panel)" stroke="var(--border-default)"/>
    <text x="26" y="68" font-family="var(--font-mono)" font-size="11" font-weight="700" fill="var(--svg-ink)">scan_projects.py</text>
    <text x="26" y="84" font-family="var(--font-sans)" font-size="10" fill="var(--svg-muted)">{_e(lbl['p2_sub'])}</text>

    <!-- Triple Output pills -->
    <rect x="16" y="106" width="70" height="32" rx="5" fill="var(--accent-soft)" stroke="var(--accent)"/>
    <text x="51" y="126" text-anchor="middle" font-family="var(--font-mono)" font-size="10" font-weight="700" fill="var(--accent)">.json</text>

    <rect x="96" y="106" width="70" height="32" rx="5" fill="var(--accent-soft)" stroke="var(--accent)"/>
    <text x="131" y="126" text-anchor="middle" font-family="var(--font-mono)" font-size="10" font-weight="700" fill="var(--accent)">.md</text>

    <rect x="176" y="106" width="70" height="32" rx="5" fill="var(--accent-soft)" stroke="var(--accent)"/>
    <text x="211" y="126" text-anchor="middle" font-family="var(--font-mono)" font-size="10" font-weight="700" fill="var(--accent)">.html</text>

    <rect x="16" y="150" width="230" height="82" rx="6" fill="var(--green-soft)" stroke="var(--green)"/>
    <text x="26" y="170" font-family="var(--font-sans)" font-size="11" font-weight="700" fill="var(--green)">{_e(lbl['p2_out_title'])}</text>
    <text x="26" y="188" font-family="var(--font-sans)" font-size="10" fill="var(--svg-ink)">• {_e(lbl['p2_f1'])}</text>
    <text x="26" y="204" font-family="var(--font-sans)" font-size="10" fill="var(--svg-ink)">• {_e(lbl['p2_f2'])}</text>
    <text x="26" y="220" font-family="var(--font-sans)" font-size="10" fill="var(--svg-ink)">• {_e(lbl['p2_f3'])}</text>
  </g>

  <!-- Connector 2 -> 3 -->
  <line x1="591" y1="190" x2="626" y2="190" stroke="var(--terra)" stroke-width="2" marker-end="url(#arr-terra)"/>

  <!-- PILLAR 3: 3-2-1 HYBRID SYNC & RGPD -->
  <g transform="translate(630, 66)">
    <rect width="262" height="248" rx="10" fill="var(--svg-bg)" stroke="var(--terra)" stroke-width="1.6"/>
    <rect width="262" height="36" rx="10" fill="var(--terra-soft)"/>
    <text x="16" y="23" font-family="var(--font-mono)" font-size="11.5" font-weight="700" fill="var(--terra)">03 · {_e(lbl['p3_head'])}</text>

    <rect x="16" y="50" width="230" height="52" rx="6" fill="var(--svg-panel)" stroke="var(--border-default)"/>
    <text x="26" y="69" font-family="var(--font-mono)" font-size="10.5" font-weight="700" fill="var(--accent)">GIT · GITHUB PRIVAT</text>
    <text x="26" y="87" font-family="var(--font-sans)" font-size="10" fill="var(--svg-muted)">{_e(lbl['p3_git'])}</text>

    <rect x="16" y="112" width="230" height="54" rx="6" fill="var(--terra-soft)" stroke="var(--terra)"/>
    <text x="26" y="131" font-family="var(--font-mono)" font-size="10.5" font-weight="700" fill="var(--terra)">RCLONE · RGPD / SECRETS</text>
    <text x="26" y="149" font-family="var(--font-sans)" font-size="10" fill="var(--svg-ink)">{_e(lbl['p3_rclone'])}</text>

    <rect x="16" y="176" width="230" height="56" rx="6" fill="var(--green-soft)" stroke="var(--green)"/>
    <text x="26" y="195" font-family="var(--font-mono)" font-size="10.5" font-weight="700" fill="var(--green)">NODE 24/7 · BTRFS / ZFS</text>
    <text x="26" y="213" font-family="var(--font-sans)" font-size="10" fill="var(--svg-ink)">{_e(lbl['p3_nas'])}</text>
  </g>

  <!-- Bottom unified device bar -->
  <rect x="28" y="330" width="864" height="42" rx="8" fill="var(--svg-bg)" stroke="var(--border-default)"/>
  <text x="460" y="355" text-anchor="middle" font-family="var(--font-mono)" font-size="11" font-weight="600" fill="var(--svg-ink)">{_e(lbl['hero_footer'])}</text>
</svg>"""


def svg_memory_ceiling(lbl: Dict[str, str]) -> str:
    return f"""<svg viewBox="0 0 920 360" role="img" aria-labelledby="mem-svg-t mem-svg-d" xmlns="http://www.w3.org/2000/svg">
  <title id="mem-svg-t">{_e(lbl['mem_title'])}</title>
  <desc id="mem-svg-d">{_e(lbl['mem_desc'])}</desc>
  <rect x="0" y="0" width="920" height="360" rx="10" fill="var(--svg-panel)"/>

  <!-- Left panel: Unbounded bloat vs Bounded ceiling chart -->
  <g transform="translate(26, 24)">
    <rect width="464" height="312" rx="10" fill="var(--svg-bg)" stroke="var(--border-default)"/>
    <text x="20" y="30" font-family="var(--font-mono)" font-size="11" font-weight="700" fill="var(--terra)">{_e(lbl['mem_chart_head'])}</text>

    <!-- Axes -->
    <line x1="64" y1="60" x2="64" y2="258" stroke="var(--svg-line)" stroke-width="1.4"/>
    <line x1="64" y1="258" x2="438" y2="258" stroke="var(--svg-line)" stroke-width="1.4"/>

    <!-- 2000w ceiling dashed line -->
    <line x1="64" y1="226" x2="438" y2="226" stroke="var(--green)" stroke-width="1.6" stroke-dasharray="6 4"/>
    <text x="56" y="230" text-anchor="end" font-family="var(--font-mono)" font-size="9.5" font-weight="700" fill="var(--green)">2k w</text>
    <text x="56" y="74" text-anchor="end" font-family="var(--font-mono)" font-size="9.5" fill="var(--terra)">16k w</text>
    <text x="56" y="152" text-anchor="end" font-family="var(--font-mono)" font-size="9.5" fill="var(--svg-muted)">8k w</text>

    <!-- Unbounded red curve (real case: 1k -> 16k words over 33 sessions) -->
    <path d="M 70 245 C 145 235, 220 198, 290 142 C 345 100, 385 80, 424 72" fill="none" stroke="var(--terra)" stroke-width="3"/>
    <circle cx="424" cy="72" r="5" fill="var(--terra)"/>
    <rect x="292" y="54" width="122" height="24" rx="5" fill="var(--terra-soft)" stroke="var(--terra)"/>
    <text x="353" y="70" text-anchor="middle" font-family="var(--font-mono)" font-size="10" font-weight="700" fill="var(--terra)">16.000w (871 ln)</text>

    <!-- Bounded teal/green sawtooth curve staying under 2000w -->
    <path d="M 70 245 L 145 230 L 155 242 L 240 228 L 250 241 L 340 228 L 350 240 L 424 231" fill="none" stroke="var(--green)" stroke-width="2.8"/>
    <circle cx="424" cy="231" r="5" fill="var(--green)"/>
    <rect x="288" y="192" width="136" height="24" rx="5" fill="var(--green-soft)" stroke="var(--green)"/>
    <text x="356" y="208" text-anchor="middle" font-family="var(--font-mono)" font-size="10" font-weight="700" fill="var(--green)">1.705w (-89%)</text>

    <text x="250" y="282" text-anchor="middle" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-muted)">{_e(lbl['mem_xaxis'])}</text>
    <text x="20" y="300" font-family="var(--font-mono)" font-size="9.5" fill="var(--svg-muted)">{_e(lbl['mem_legend'])}</text>
  </g>

  <!-- Right panel: 3 Active Bounded Layers + Cold Archive -->
  <g transform="translate(508, 24)">
    <rect width="386" height="312" rx="10" fill="var(--svg-bg)" stroke="var(--border-default)"/>
    <text x="20" y="30" font-family="var(--font-mono)" font-size="11" font-weight="700" fill="var(--accent)">{_e(lbl['mem_stack_head'])}</text>

    <rect x="20" y="48" width="346" height="52" rx="7" fill="var(--accent-soft)" stroke="var(--accent)"/>
    <text x="34" y="70" font-family="var(--font-mono)" font-size="11" font-weight="700" fill="var(--accent)">L1 · GEMINI / CLAUDE / AGENTS.md</text>
    <text x="34" y="88" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-ink)">~350w · {_e(lbl['mem_l1'])}</text>

    <rect x="20" y="110" width="346" height="54" rx="7" fill="var(--accent-soft)" stroke="var(--accent)"/>
    <text x="34" y="132" font-family="var(--font-mono)" font-size="11" font-weight="700" fill="var(--accent)">L2 · PROFILE.md + notes/INDEX.md</text>
    <text x="34" y="150" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-ink)">&lt;= 400w · {_e(lbl['mem_l2'])}</text>

    <rect x="20" y="174" width="346" height="56" rx="7" fill="var(--green-soft)" stroke="var(--green)"/>
    <text x="34" y="196" font-family="var(--font-mono)" font-size="11" font-weight="700" fill="var(--green)">L3 · PROJECT_STATUS.md</text>
    <text x="34" y="214" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-ink)">&lt;= 2.000w · {_e(lbl['mem_l3'])}</text>

    <rect x="20" y="242" width="346" height="52" rx="7" fill="var(--svg-panel)" stroke="var(--svg-line)" stroke-dasharray="5 3"/>
    <text x="34" y="264" font-family="var(--font-mono)" font-size="11" font-weight="700" fill="var(--svg-muted)">COLD · HISTORIC_SESSIONS.md</text>
    <text x="34" y="282" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-muted)">{_e(lbl['mem_cold'])}</text>
  </g>
</svg>"""


def svg_coordinator_pipeline(lbl: Dict[str, str]) -> str:
    return f"""<svg viewBox="0 0 920 330" role="img" aria-labelledby="coord-svg-t coord-svg-d" xmlns="http://www.w3.org/2000/svg">
  <title id="coord-svg-t">{_e(lbl['coord_title'])}</title>
  <desc id="coord-svg-d">{_e(lbl['coord_desc'])}</desc>
  <defs>
    <marker id="c-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
  </defs>
  <rect x="0" y="0" width="920" height="330" rx="10" fill="var(--svg-panel)"/>

  <!-- Left: Inputs (Flat taxonomy + external local) -->
  <g transform="translate(24, 24)">
    <rect width="246" height="282" rx="10" fill="var(--svg-bg)" stroke="var(--border-default)"/>
    <text x="16" y="28" font-family="var(--font-mono)" font-size="11" font-weight="700" fill="var(--accent)">{_e(lbl['c_in_head'])}</text>

    <rect x="16" y="44" width="214" height="36" rx="6" fill="var(--accent-soft)"/>
    <text x="26" y="66" font-family="var(--font-mono)" font-size="10.5" font-weight="700" fill="var(--accent)">EDU - *  (31)</text>

    <rect x="16" y="88" width="214" height="36" rx="6" fill="var(--svg-panel)" stroke="var(--border-default)"/>
    <text x="26" y="110" font-family="var(--font-mono)" font-size="10.5" font-weight="700" fill="var(--svg-ink)">JOC - *  (7)</text>

    <rect x="16" y="132" width="214" height="36" rx="6" fill="var(--green-soft)"/>
    <text x="26" y="154" font-family="var(--font-mono)" font-size="10.5" font-weight="700" fill="var(--green)">NAS - *  (4)</text>

    <rect x="16" y="176" width="214" height="36" rx="6" fill="var(--amber-soft)"/>
    <text x="26" y="198" font-family="var(--font-mono)" font-size="10.5" font-weight="700" fill="var(--amber)">PERS - * (8)</text>

    <rect x="16" y="222" width="214" height="44" rx="6" fill="var(--terra-soft)" stroke="var(--terra)" stroke-dasharray="4 2"/>
    <text x="26" y="241" font-family="var(--font-mono)" font-size="10" font-weight="700" fill="var(--terra)">extra-projects.json</text>
    <text x="26" y="257" font-family="var(--font-sans)" font-size="9.5" fill="var(--svg-ink)">{_e(lbl['c_extra'])}</text>
  </g>

  <line x1="270" y1="165" x2="314" y2="165" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#c-arr)"/>

  <!-- Middle: scan_projects.py engine -->
  <g transform="translate(318, 52)">
    <rect width="230" height="226" rx="12" fill="var(--svg-bg)" stroke="var(--accent)" stroke-width="2"/>
    <rect width="230" height="40" rx="12" fill="var(--accent)"/>
    <text x="115" y="25" text-anchor="middle" font-family="var(--font-mono)" font-size="12" font-weight="700" fill="var(--accent-ink)">scan_projects.py</text>
    <text x="18" y="64" font-family="var(--font-mono)" font-size="10" fill="var(--accent)">Python 3 stdlib · 0 deps</text>
    <text x="18" y="90" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-ink)">1. {_e(lbl['c_eng_1'])}</text>
    <text x="18" y="116" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-ink)">2. {_e(lbl['c_eng_2'])}</text>
    <text x="18" y="142" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-ink)">3. {_e(lbl['c_eng_3'])}</text>
    <text x="18" y="168" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-ink)">4. {_e(lbl['c_eng_4'])}</text>
    <text x="18" y="202" font-family="var(--font-mono)" font-size="9.5" fill="var(--green)">Windows · macOS · Linux/NAS</text>
  </g>

  <line x1="548" y1="100" x2="594" y2="78" stroke="var(--accent)" stroke-width="2" marker-end="url(#c-arr)"/>
  <line x1="548" y1="165" x2="594" y2="165" stroke="var(--accent)" stroke-width="2" marker-end="url(#c-arr)"/>
  <line x1="548" y1="230" x2="594" y2="252" stroke="var(--accent)" stroke-width="2" marker-end="url(#c-arr)"/>

  <!-- Right: 3 Synchronized Outputs -->
  <g transform="translate(598, 24)">
    <rect width="298" height="84" rx="9" fill="var(--svg-bg)" stroke="var(--border-default)"/>
    <text x="16" y="28" font-family="var(--font-mono)" font-size="11.5" font-weight="700" fill="var(--accent)">WORKSPACE_INDEX.json</text>
    <text x="16" y="50" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-muted)">{_e(lbl['c_out_json'])}</text>
    <text x="16" y="69" font-family="var(--font-mono)" font-size="9.5" fill="var(--svg-ink)">51+ projects · metrics · health[]</text>

    <rect y="99" width="298" height="84" rx="9" fill="var(--svg-bg)" stroke="var(--border-default)"/>
    <text x="16" y="127" font-family="var(--font-mono)" font-size="11.5" font-weight="700" fill="var(--green)">WORKSPACE_DASHBOARD.md</text>
    <text x="16" y="149" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-muted)">{_e(lbl['c_out_md'])}</text>
    <text x="16" y="168" font-family="var(--font-mono)" font-size="9.5" fill="var(--green)">~1.8k words · AI global map</text>

    <rect y="198" width="298" height="84" rx="9" fill="var(--svg-bg)" stroke="var(--terra)"/>
    <text x="16" y="226" font-family="var(--font-mono)" font-size="11.5" font-weight="700" fill="var(--terra)">WORKSPACE_DASHBOARD.html</text>
    <text x="16" y="248" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-muted)">{_e(lbl['c_out_html'])}</text>
    <text x="16" y="267" font-family="var(--font-mono)" font-size="9.5" fill="var(--terra)">4 tabs · PWA · 1-click CLI prompt</text>
  </g>
</svg>"""


def svg_sync_321_rgpd(lbl: Dict[str, str]) -> str:
    return f"""<svg viewBox="0 0 920 390" role="img" aria-labelledby="sync-svg-t sync-svg-d" xmlns="http://www.w3.org/2000/svg">
  <title id="sync-svg-t">{_e(lbl['sync_title'])}</title>
  <desc id="sync-svg-d">{_e(lbl['sync_desc'])}</desc>
  <defs>
    <marker id="s-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="s-terra" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--terra)"/>
    </marker>
  </defs>
  <rect x="0" y="0" width="920" height="390" rx="10" fill="var(--svg-panel)"/>

  <!-- Left column: Workstations -->
  <g transform="translate(24, 28)">
    <rect width="215" height="104" rx="9" fill="var(--svg-bg)" stroke="var(--border-strong)"/>
    <text x="16" y="28" font-family="var(--font-mono)" font-size="11" font-weight="700" fill="var(--svg-ink)">{_e(lbl['s_pc'])}</text>
    <text x="16" y="50" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-muted)">{_e(lbl['s_pc_sub'])}</text>
    <rect x="16" y="66" width="183" height="24" rx="5" fill="var(--accent-soft)"/>
    <text x="107" y="82" text-anchor="middle" font-family="var(--font-mono)" font-size="9.5" font-weight="700" fill="var(--accent)">1-click sync (manual)</text>

    <rect y="124" width="215" height="104" rx="9" fill="var(--svg-bg)" stroke="var(--border-strong)"/>
    <text x="16" y="152" font-family="var(--font-mono)" font-size="11" font-weight="700" fill="var(--svg-ink)">{_e(lbl['s_laptop'])}</text>
    <text x="16" y="174" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-muted)">{_e(lbl['s_laptop_sub'])}</text>
    <rect x="16" y="190" width="183" height="24" rx="5" fill="var(--accent-soft)"/>
    <text x="107" y="206" text-anchor="middle" font-family="var(--font-mono)" font-size="9.5" font-weight="700" fill="var(--accent)">1-click sync (manual)</text>

    <rect y="248" width="215" height="86" rx="9" fill="var(--green-soft)" stroke="var(--green)"/>
    <text x="16" y="274" font-family="var(--font-mono)" font-size="10.5" font-weight="700" fill="var(--green)">{_e(lbl['s_node'])}</text>
    <text x="16" y="294" font-family="var(--font-sans)" font-size="10" fill="var(--svg-ink)">{_e(lbl['s_node_sub'])}</text>
    <text x="16" y="314" font-family="var(--font-mono)" font-size="9.5" fill="var(--green)">Docker 15m · Btrfs / ZFS</text>
  </g>

  <!-- Center firewall: .gitignore_global split -->
  <g transform="translate(290, 28)">
    <rect width="184" height="334" rx="10" fill="var(--svg-bg)" stroke="var(--terra)" stroke-width="1.8" stroke-dasharray="6 3"/>
    <text x="92" y="32" text-anchor="middle" font-family="var(--font-mono)" font-size="11" font-weight="800" fill="var(--terra)">{_e(lbl['s_fw_head'])}</text>
    <text x="92" y="50" text-anchor="middle" font-family="var(--font-mono)" font-size="9.5" fill="var(--svg-muted)">.gitignore_global</text>
    <line x1="16" y1="64" x2="168" y2="64" stroke="var(--border-default)"/>

    <rect x="14" y="82" width="156" height="96" rx="7" fill="var(--accent-soft)"/>
    <text x="92" y="106" text-anchor="middle" font-family="var(--font-mono)" font-size="10.5" font-weight="700" fill="var(--accent)">CHANNEL A · GIT</text>
    <text x="92" y="126" text-anchor="middle" font-family="var(--font-sans)" font-size="10" fill="var(--svg-ink)">.py · .js · .html · .md</text>
    <text x="92" y="144" text-anchor="middle" font-family="var(--font-sans)" font-size="10" fill="var(--svg-ink)">PROFILE · SKILLS</text>
    <text x="92" y="162" text-anchor="middle" font-family="var(--font-mono)" font-size="9" fill="var(--accent)">projects-map.json</text>

    <rect x="14" y="198" width="156" height="118" rx="7" fill="var(--terra-soft)"/>
    <text x="92" y="222" text-anchor="middle" font-family="var(--font-mono)" font-size="10.5" font-weight="700" fill="var(--terra)">CHANNEL B · RGPD</text>
    <text x="92" y="242" text-anchor="middle" font-family="var(--font-mono)" font-size="9.5" fill="var(--svg-ink)">.env · mcp_config</text>
    <text x="92" y="260" text-anchor="middle" font-family="var(--font-mono)" font-size="9.5" fill="var(--svg-ink)">.xlsx · .csv · .db</text>
    <text x="92" y="280" text-anchor="middle" font-family="var(--font-sans)" font-size="9.5" font-weight="700" fill="var(--terra)">{_e(lbl['s_never_git'])}</text>
    <text x="92" y="298" text-anchor="middle" font-family="var(--font-mono)" font-size="9" fill="var(--svg-muted)">rclone-filter.txt</text>
  </g>

  <!-- Arrows Left -> Firewall -->
  <line x1="239" y1="80" x2="286" y2="120" stroke="var(--accent)" stroke-width="2" marker-end="url(#s-teal)"/>
  <line x1="239" y1="196" x2="286" y2="196" stroke="var(--accent)" stroke-width="2" marker-end="url(#s-teal)"/>
  <line x1="239" y1="312" x2="286" y2="275" stroke="var(--terra)" stroke-width="2" marker-end="url(#s-terra)"/>

  <!-- Right column: Cloud + Offsite targets -->
  <g transform="translate(526, 28)">
    <rect width="370" height="152" rx="10" fill="var(--svg-bg)" stroke="var(--accent)" stroke-width="1.6"/>
    <rect width="370" height="34" rx="10" fill="var(--accent-soft)"/>
    <text x="16" y="22" font-family="var(--font-mono)" font-size="11" font-weight="700" fill="var(--accent)">GIT REMOTE · GITHUB / GITLAB / GITEA</text>
    <text x="16" y="58" font-family="var(--font-sans)" font-size="11" font-weight="700" fill="var(--svg-ink)">{_e(lbl['s_gh_1'])}</text>
    <text x="16" y="79" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-muted)">• {_e(lbl['s_gh_2'])}</text>
    <text x="16" y="100" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-muted)">• {_e(lbl['s_gh_3'])}</text>
    <text x="16" y="128" font-family="var(--font-mono)" font-size="9.5" fill="var(--green)">3-2-1: Offsite versioned history</text>

    <rect y="182" width="370" height="152" rx="10" fill="var(--svg-bg)" stroke="var(--terra)" stroke-width="1.6"/>
    <rect y="182" width="370" height="34" rx="10" fill="var(--terra-soft)"/>
    <text x="16" y="204" font-family="var(--font-mono)" font-size="11" font-weight="700" fill="var(--terra)">PRIVATE CLOUD · RCLONE (~0.3s)</text>
    <text x="16" y="240" font-family="var(--font-sans)" font-size="11" font-weight="700" fill="var(--svg-ink)">{_e(lbl['s_rc_1'])}</text>
    <text x="16" y="261" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-muted)">• {_e(lbl['s_rc_2'])}</text>
    <text x="16" y="282" font-family="var(--font-sans)" font-size="10.5" fill="var(--svg-muted)">• {_e(lbl['s_rc_3'])}</text>
    <text x="16" y="310" font-family="var(--font-mono)" font-size="9.5" fill="var(--terra)">OAuth own client_id / Nextcloud / S3</text>
  </g>

  <!-- Arrows Firewall -> Right -->
  <line x1="474" y1="128" x2="522" y2="105" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#s-teal)"/>
  <line x1="474" y1="255" x2="522" y2="258" stroke="var(--terra)" stroke-width="2.2" marker-end="url(#s-terra)"/>
</svg>"""
