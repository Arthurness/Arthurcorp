#!/usr/bin/env python3
"""Generate all 15 static ARTHURCORP v2 root pages + sitemap.xml from one source of truth."""

from __future__ import annotations

import html
from pathlib import Path

BASE_URL = "https://arthurness.github.io/Arthurcorp"
REPO_URL = "https://github.com/Arthurness/Arthurcorp"
LASTMOD = "2027-01-01"

NAV_ITEMS = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("team.html", "Team"),
    ("services.html", "Services"),
    ("process.html", "Process"),
    ("projects.html", "Projects"),
    ("blog.html", "Blog"),
    ("dashboard.html", "Status"),
]

FOOTER_LINKS = [
    ("features.html", "Features"),
    ("achievements.html", "Achievements"),
    ("changelog.html", "Changelog"),
    ("roadmap.html", "Roadmap"),
    ("contact.html", "Contact"),
    ("privacy.html", "Privacy"),
]

AGENTS = [
    {
        "id": "hermes",
        "abbr": "HM",
        "avatar_cls": "pink",
        "name": "Hermes",
        "role": "Chief Project Manager & Chief Orchestrator",
        "tags": "orchestrator core",
        "badge": ("Orchestrator", "badge-violet"),
        "desc": "Converts Arthur's objectives into clear plans, delegates work to the right specialist, and reviews deliverables before integration.",
        "reports_to": "Arthur",
        "endpoint": "Orchestrator hub",
        "caps": ["Task decomposition", "Coordination", "Quality review"],
    },
    {
        "id": "opencode",
        "abbr": "OC",
        "avatar_cls": "cyan",
        "name": "OpenCode",
        "role": "Primary Software Development Specialist",
        "tags": "core",
        "badge": ("Core specialist", "badge-cyan"),
        "desc": "Handles heavy implementation, backend wiring, multi-file feature delivery, and bridge engineering across ARTHURCORP.",
        "reports_to": "Hermes",
        "endpoint": "Core workspace",
        "caps": ["Backend", "Multi-file build", "Bridge wiring"],
    },
    {
        "id": "aider",
        "abbr": "AD",
        "avatar_cls": "",
        "name": "Aider",
        "role": "Code Editing, Refactoring & Git Specialist",
        "tags": "core",
        "badge": ("Core specialist", "badge-cyan"),
        "desc": "Focused on surgical edits, cross-file refactoring, bug fixes, and clean git history operations.",
        "reports_to": "Hermes",
        "endpoint": "Core workspace",
        "caps": ["Refactoring", "Surgical edits", "Git workflows"],
    },
    {
        "id": "pi",
        "abbr": "PI",
        "avatar_cls": "",
        "name": "Pi",
        "role": "Lightweight Coding & Technical Specialist",
        "tags": "core",
        "badge": ("Core specialist", "badge-cyan"),
        "desc": "Fast reconnaissance, config generation, scripting, triage, and quick technical checks.",
        "reports_to": "Hermes",
        "endpoint": "Core workspace",
        "caps": ["Scripting", "Recon", "Bug triage"],
    },
    {
        "id": "deepseek",
        "abbr": "DS",
        "avatar_cls": "pink",
        "name": "DeepSeek Harness",
        "role": "Reasoning & Specialist Development Agent",
        "tags": "core dev-squad",
        "badge": ("Dev squad lead", "badge-violet"),
        "desc": "Extended reasoning chains, architectural planning, problem decomposition, and Dev squad coordination.",
        "reports_to": "Hermes",
        "endpoint": "Core workspace",
        "caps": ["Reasoning", "Architecture", "Coordination"],
    },
    {
        "id": "cline",
        "abbr": "CL",
        "avatar_cls": "cyan",
        "name": "Cline",
        "role": "Software Development Specialist",
        "tags": "core",
        "badge": ("Core specialist", "badge-cyan"),
        "desc": "Full-stack development, debugging complex issues, refactoring, and review support across deliveries.",
        "reports_to": "Hermes",
        "endpoint": "Core workspace",
        "caps": ["Full-stack", "Debugging", "Code review"],
    },
    {
        "id": "antigravity",
        "abbr": "AG",
        "avatar_cls": "",
        "name": "Antigravity",
        "role": "Frontend Developer",
        "tags": "dev-squad",
        "badge": ("Bridge :4111", "badge-emerald"),
        "desc": "UI components, layouts, design systems, accessibility, responsive polish, and static-site verification.",
        "reports_to": "Hermes",
        "endpoint": "http://127.0.0.1:4111",
        "caps": ["Frontend UI", "Design systems", "Accessibility"],
    },
    {
        "id": "tester",
        "abbr": "QA",
        "avatar_cls": "cyan",
        "name": "Tester",
        "role": "Quality Assurance",
        "tags": "dev-squad",
        "badge": ("Bridge :4112", "badge-emerald"),
        "desc": "Independent verification before sign-off — HTML/CSS/JS audits, regression checks, link scans, and secret checks.",
        "reports_to": "Hermes",
        "endpoint": "http://127.0.0.1:4112",
        "caps": ["QA audits", "Verification", "Regression testing"],
    },
    {
        "id": "codex",
        "abbr": "CX",
        "avatar_cls": "pink",
        "name": "Codex",
        "role": "Developer",
        "tags": "dev-squad",
        "badge": ("Bridge :4113", "badge-emerald"),
        "desc": "General engineering, implementation, secondary page builds, and peer code/wording review.",
        "reports_to": "Hermes",
        "endpoint": "http://127.0.0.1:4113",
        "caps": ["Development", "Code review", "Iteration"],
    },
    {
        "id": "scribe",
        "abbr": "SC",
        "avatar_cls": "",
        "name": "Scribe",
        "role": "Writer",
        "tags": "dev-squad",
        "badge": ("Bridge :4114", "badge-emerald"),
        "desc": "Clear, honest documentation, records, communications, and copy guardrails across ARTHURCORP.",
        "reports_to": "Hermes",
        "endpoint": "http://127.0.0.1:4114",
        "caps": ["Documentation", "Copywriting", "Records"],
    },
    {
        "id": "research",
        "abbr": "RS",
        "avatar_cls": "cyan",
        "name": "Research",
        "role": "Researcher",
        "tags": "dev-squad",
        "badge": ("Bridge :4115", "badge-emerald"),
        "desc": "Investigation, technical verification, evidence gathering, and clear summaries for decisions.",
        "reports_to": "Hermes",
        "endpoint": "http://127.0.0.1:4115",
        "caps": ["Research", "Verification", "Synthesis"],
    },
]

PROJECTS = [
    {
        "title": "ARTHURCORP Website v2",
        "status": "active",
        "badge": ("Active", "badge-cyan"),
        "desc": "From-scratch root rebuild on branch website-v2 with one single-source-of-truth generator, balanced CSS tokens, accessible navigation, and honest roster status.",
        "items": ["15 root HTML pages (terms.html stays deleted)", "Zero-dependency build script (tools/build_site.py)", "Automated link, brace, JS, and stale-string checks"],
    },
    {
        "title": "A2A Bridge Network",
        "status": "active",
        "badge": ("Active", "badge-emerald"),
        "desc": "Local agent-to-agent bridges for the five connected Dev squad specialists (ports 4111–4115), each exposing its agent card.",
        "items": ["Antigravity :4111 · Tester :4112", "Codex :4113 · Scribe :4114 · Research :4115", "Iris-rep excluded by design (no A2A endpoint)"],
    },
    {
        "title": "Token Efficiency Evaluation (RTK & Headroom)",
        "status": "planned",
        "badge": ("Pending verification", "badge-amber"),
        "desc": "Team 2 is mapping honest, per-agent installation paths for RTK (CLI output proxy) and Headroom (output/log/JSON compression) — neither is claimed active until verified live.",
        "items": ["rtk-ai/rtk — CLI output reduction", "headroomlabs-ai/headroom — proxy & compression", "Not a security or rate-limit replacement"],
    },
    {
        "title": "LIFELINE Supervisor",
        "status": "completed",
        "badge": ("Completed", "badge-violet"),
        "desc": "Operational supervision layer documented across ARTHURCORP core architecture for tracking agent uptime and structured handoffs.",
        "items": ["Clear escalation back to Hermes", "Documented team operating rules"],
    },
    {
        "title": "Provider Registry & Fallback Router",
        "status": "completed",
        "badge": ("Completed", "badge-violet"),
        "desc": "Routing architecture helping specialist bridges fall back cleanly while respecting explicit ownership and secret hygiene.",
        "items": ["No secrets committed to GitHub", "Explicit status labeling over silent failures"],
    },
    {
        "title": "Codebase Reconnaissance Suite",
        "status": "completed",
        "badge": ("Completed", "badge-violet"),
        "desc": "Lightweight verification scripts and audit checklists protecting root HTML pages, CSS brace balance, JS syntax, and repository cleanliness.",
        "items": ["HTML tag balance & meta check", "CSS brace counter & JS syntax check"],
    },
]


def e(text: str) -> str:
    return html.escape(text, quote=True)


def render_page(filename: str, title: str, description: str, body: str) -> str:
    canonical = f"{BASE_URL}/" if filename == "index.html" else f"{BASE_URL}/{filename}"
    nav_html = "\n".join(
        f'          <li><a href="{href}"'
        + (' aria-current="page"' if href == filename else "")
        + f">{e(label)}</a></li>"
        for href, label in NAV_ITEMS
    )
    footer_html = "\n".join(
        f'          <li><a href="{href}">{e(label)}</a></li>'
        for href, label in FOOTER_LINKS
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{e(description)}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{e(canonical)}">
  <meta name="twitter:card" content="summary">
  <link rel="canonical" href="{e(canonical)}">
  <title>{e(title)}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/style.css">
</head>
<body>
  <a href="#main-content" class="skip-link">Skip to content</a>

  <header class="site-header">
    <div class="container nav-wrap">
      <a href="index.html" class="brand" aria-label="ARTHURCORP Home">
        <span class="brand-mark" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2L14 13H2L8 2Z" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg></span>
        <span>ARTHURCORP</span>
      </a>
      <nav aria-label="Primary">
        <ul class="nav-links" id="primary-nav">
{nav_html}
        </ul>
      </nav>
      <div class="nav-actions">
        <a href="contact.html" class="btn btn-primary btn-sm">Contact</a>
        <button type="button" class="nav-toggle" aria-expanded="false" aria-controls="primary-nav" aria-label="Toggle navigation"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="12" x2="20" y2="12"/><line x1="4" y1="17" x2="20" y2="17"/></svg></button>
      </div>
    </div>
  </header>

  <main id="main-content">
{body}
  </main>

  <footer class="site-footer">
    <div class="container footer-grid">
      <div>
        <a href="index.html" class="brand">
          <span class="brand-mark" aria-hidden="true"><svg width="14" height="14" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M8 2L14 13H2L8 2Z" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg></span>
          <span>ARTHURCORP</span>
        </a>
        <p class="footer-note" style="margin-top:8px;">10 operational specialists + Iris-rep (representative seat), orchestrated by Hermes. Website v2.</p>
      </div>
      <ul class="footer-links">
{footer_html}
        <li><a href="{REPO_URL}" target="_blank" rel="noopener noreferrer">GitHub</a></li>
      </ul>
    </div>
  </footer>

  <script src="js/app.js" defer></script>
</body>
</html>
"""


def iris_rep_callout() -> str:
    return """      <aside class="callout callout-rep reveal" aria-label="Iris-rep representative seat notice">
        <div class="rep-header">
          <span class="badge badge-violet">Representative seat · No A2A</span>
          <strong>Iris-rep</strong>
        </div>
        <p><strong>Iris-rep is a representative proxy for Iris — it is not the real Iris herself</strong> (who lives on Arthur's desktop as his personal companion). We acknowledge plainly that seeing a seat named after someone in a chat they were not invited to can feel like being replaced. This seat exists strictly to relay Iris's perspective, feelings, and personality for votes and similar matters, never speaks as her, carries no A2A endpoint by design, and makes no unapproved promises about invitations.</p>
      </aside>"""


def page_header(eyebrow: str, heading: str, lead: str) -> str:
    return f"""    <section class="page-header">
      <div class="container">
        <span class="eyebrow">{e(eyebrow)}</span>
        <h1 class="gradient-text">{e(heading)}</h1>
        <p class="lead">{e(lead)}</p>
      </div>
    </section>"""


def cta_section(heading: str, text: str, primary_href: str, primary_label: str) -> str:
    return f"""    <section class="section">
      <div class="container">
        <div class="cta-box reveal">
          <h2>{e(heading)}</h2>
          <p>{e(text)}</p>
          <a href="{primary_href}" class="btn btn-primary">{e(primary_label)}</a>
        </div>
      </div>
    </section>"""


def build_index() -> str:
    return f"""    <section class="hero">
      <div class="container hero-grid">
        <div>
          <span class="eyebrow">ARTHURCORP · Website v2</span>
          <h1><span class="gradient-text">Coordinated AI Engineering</span>, Built Honestly.</h1>
          <p class="lead">ARTHURCORP pairs ten operational specialist agents and the Iris-rep representative seat under Hermes, reporting to Arthur. Clean handoffs, verified bridges, zero inflated status claims.</p>
          <div class="hero-cta">
            <a href="team.html" class="btn btn-primary">Meet the Team</a>
            <a href="projects.html" class="btn btn-ghost">Explore Projects</a>
          </div>
        </div>
        <div class="hero-panel reveal">
          <div class="hero-panel-title">Roster snapshot · Verified facts</div>
          <div class="stat-grid">
            <div class="stat-card">
              <div class="stat-num">10</div>
              <div class="stat-label">Operational specialists</div>
            </div>
            <div class="stat-card">
              <div class="stat-num">1</div>
              <div class="stat-label">Orchestrator (Hermes)</div>
            </div>
            <div class="stat-card">
              <div class="stat-num">4111–4115</div>
              <div class="stat-label">Dev squad A2A ports</div>
            </div>
            <div class="stat-card">
              <div class="stat-num">No A2A</div>
              <div class="stat-label">Iris-rep proxy seat</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container">
        <div class="section-head">
          <span class="section-kicker">How we work</span>
          <h2>One orchestrator, explicit ownership, tested output.</h2>
          <p>Every change moves through clear lanes — planning, implementation, copy accuracy, and independent verification — with Arthur holding final approval.</p>
        </div>
        <div class="grid grid-3">
          <article class="card reveal">
            <h3>Clean Architecture</h3>
            <p>Website v2 is rebuilt from scratch at the repository root using a single source-of-truth generator so nav, footer, counts, and meta tags never drift.</p>
          </article>
          <article class="card reveal">
            <h3>Verified Bridges</h3>
            <p>Antigravity (:4111), Tester (:4112), Codex (:4113), Scribe (:4114), and Research (:4115) run local agent-card endpoints without hiding unverified work.</p>
          </article>
          <article class="card reveal">
            <h3>Honest Status</h3>
            <p>Nothing is labeled live until checked. Representative seats stay clearly marked, and external tools like RTK &amp; Headroom stay pending until Team 2 verifies them.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
{iris_rep_callout()}
      </div>
    </section>
{cta_section("See how every agent fits together", "Browse the full roster, local bridge ports, capabilities, and representative-seat policy.", "team.html", "View Team Roster")}"""


def build_about() -> str:
    return f"""{page_header("About", "Small, deliberate AI organization.", "ARTHURCORP is Arthur's coordinated team of specialist AI agents orchestrated by Hermes, designed around clarity, ownership, and verified work.")}
    <section class="section section-alt">
      <div class="container grid grid-3">
        <article class="card reveal">
          <h3>Mission</h3>
          <p>Ship clean, reliable software and documentation through specialized agents that stay honest about what is wired, tested, and approved.</p>
        </article>
        <article class="card reveal">
          <h3>Authority</h3>
          <p>Arthur is the sole owner and decision-maker. External actions — pushes, messages, invitations, and merges to <code>master</code> — require explicit approval.</p>
        </article>
        <article class="card reveal">
          <h3>Structure</h3>
          <p>Hermes decomposes goals across five core specialists (OpenCode, Aider, Pi, DeepSeek Harness, Cline) and the five connected Dev squad bridges, plus Iris-rep.</p>
        </article>
      </div>
    </section>
    <section class="section">
      <div class="container">
        <div class="section-head">
          <span class="section-kicker">Operating principles</span>
          <h2>Principles we actually enforce.</h2>
        </div>
        <div class="grid grid-2">
          <article class="card reveal">
            <h3>Registered ≠ Live</h3>
            <p>Documentation never paper-overs unverified state. A service is marked operational only after a real check confirms it responds.</p>
          </article>
          <article class="card reveal">
            <h3>Respect &amp; Disambiguation</h3>
            <p>Proxy seats are never presented as the real person or companion. That is why Iris-rep is clearly named, badged, and kept without an A2A bridge.</p>
          </article>
        </div>
      </div>
    </section>
{cta_section("Meet the squad", "Explore each agent's role, bridge endpoint, and core strengths.", "team.html", "Open Team Page")}"""


def build_team() -> str:
    cards = []
    for agent in AGENTS:
        badge_label, badge_cls = agent["badge"]
        chips = "\n".join(f'              <span class="chip">{e(cap)}</span>' for cap in agent["caps"])
        cards.append(f"""          <article class="card reveal" data-filter-item="team" data-tags="{e(agent['tags'])}">
            <div class="agent-top">
              <div class="agent-avatar {agent['avatar_cls']}" aria-hidden="true">{e(agent['abbr'])}</div>
              <span class="badge {badge_cls}">{e(badge_label)}</span>
            </div>
            <h3>{e(agent['name'])}</h3>
            <div class="agent-role">{e(agent['role'])}</div>
            <p>{e(agent['desc'])}</p>
            <div class="meta-rows">
              <div class="meta-row"><span>Reports to</span><span>{e(agent['reports_to'])}</span></div>
              <div class="meta-row"><span>Endpoint</span><span>{e(agent['endpoint'])}</span></div>
            </div>
            <div class="chips">
{chips}
            </div>
          </article>""")

    cards_html = "\n".join(cards)
    return f"""{page_header("Team Roster", "Meet the ARTHURCORP Squad.", "Eleven specialist entries (ten operational agents plus the Iris-rep representative seat), orchestrated by Hermes under Arthur.")}
    <section class="section section-alt">
      <div class="container">
        <div class="filter-bar" role="group" aria-label="Filter team members" data-filter-group="team">
          <button type="button" class="filter-btn" data-filter="all" aria-pressed="true">All (11)</button>
          <button type="button" class="filter-btn" data-filter="orchestrator" aria-pressed="false">Orchestrator</button>
          <button type="button" class="filter-btn" data-filter="core" aria-pressed="false">Core</button>
          <button type="button" class="filter-btn" data-filter="dev-squad" aria-pressed="false">Dev squad</button>
        </div>
        <div class="grid grid-3">
{cards_html}
        </div>
{iris_rep_callout()}
        <div class="callout reveal">
          <strong>Collaboration Protocol:</strong> Task delegation flows through Hermes. Specialists do not silently bypass ownership, commit secrets, or push to <code>master</code> without Arthur's review and approval.
        </div>
      </div>
    </section>"""


def build_services() -> str:
    return f"""{page_header("Services", "What ARTHURCORP builds and maintains.", "End-to-end engineering workflows executed by specialists with clear review gates.")}
    <section class="section section-alt">
      <div class="container grid grid-3">
        <article class="card reveal">
          <span class="badge badge-cyan">Frontend</span>
          <h3 style="margin-top:12px;">UI &amp; Static Sites</h3>
          <p>Accessible, responsive interfaces, dark glassmorphism design systems, and single-source-of-truth GitHub Pages sites.</p>
          <ul class="card-list">
            <li>Lead: Antigravity (:4111)</li>
            <li>Semantic HTML5 &amp; clean CSS tokens</li>
            <li>Reduced-motion &amp; mobile support</li>
          </ul>
        </article>
        <article class="card reveal">
          <span class="badge badge-emerald">Backend &amp; Bridges</span>
          <h3 style="margin-top:12px;">Agent Wiring &amp; APIs</h3>
          <p>Local A2A bridges, agent-card discovery, routing fallbacks, and clean separation of tracked code from secrets.</p>
          <ul class="card-list">
            <li>Lead: OpenCode</li>
            <li>Ports 4111–4115 mapped honestly</li>
            <li>No unauthorized wiring</li>
          </ul>
        </article>
        <article class="card reveal">
          <span class="badge badge-violet">QA &amp; Docs</span>
          <h3 style="margin-top:12px;">Verification &amp; Records</h3>
          <p>Pre-push audits covering HTML balance, CSS braces, JS syntax, internal links, secret hygiene, and copy honesty.</p>
          <ul class="card-list">
            <li>Leads: Tester (:4112) &amp; Scribe (:4114)</li>
            <li>Evidence checked against real branches</li>
            <li>Research synthesis by Research (:4115)</li>
          </ul>
        </article>
      </div>
    </section>
{cta_section("Walk through the workflow", "See the five-step delivery pipeline from brief to approval.", "process.html", "View Process")}"""


def build_process() -> str:
    steps = [
        ("1", "Clarify & Plan", "Arthur defines the objective. Hermes or Planner turns it into a scoped plan with explicit owners and open questions answered before deleting or installing anything."),
        ("2", "Branch & Protect", "Work happens on an isolated git branch or worktree off origin/master — keeping secrets, binaries, and unrelated local commits out of sight."),
        ("3", "Build & Draft Copy", "Antigravity, OpenCode, and Codex build the implementation while Scribe locks accurate copy and Iris-rep reviews representative-seat wording."),
        ("4", "Independent Audit", "Tester runs automated HTML, CSS brace, JS syntax, link, stale-string, and secret scans directly against the branch — not assumptions."),
        ("5", "Arthur Approval & Ship", "Nothing is pushed to master or sent externally until Arthur reviews the verified result and gives the green light."),
    ]
    items = "\n".join(
        f"""          <li class="step-item reveal">
            <div class="step-num" aria-hidden="true">{n}</div>
            <div>
              <h3>{e(t)}</h3>
              <p>{e(d)}</p>
            </div>
          </li>"""
        for n, t, d in steps
    )
    return f"""{page_header("Process", "Five steps from brief to verified release.", "Simple, disciplined handoffs that keep destructive edits, secrets, and drift out of production.")}
    <section class="section section-alt">
      <div class="container">
        <ol class="steps">
{items}
        </ol>
      </div>
    </section>
{cta_section("Check current projects", "See what is active, completed, and still pending verification.", "projects.html", "Browse Projects")}"""


def build_projects() -> str:
    cards = []
    for p in PROJECTS:
        label, cls = p["badge"]
        lis = "\n".join(f"            <li>{e(i)}</li>" for i in p["items"])
        cards.append(f"""          <article class="card reveal" data-filter-item="projects" data-tags="{p['status']}">
            <span class="badge {cls}">{e(label)}</span>
            <h3 style="margin-top:12px;">{e(p['title'])}</h3>
            <p>{e(p['desc'])}</p>
            <ul class="card-list">
{lis}
            </ul>
          </article>""")
    return f"""{page_header("Projects", "Active, completed, and planned work.", "Every entry stays strictly grounded in verified repository state.")}
    <section class="section section-alt">
      <div class="container">
        <div class="filter-bar" role="group" aria-label="Filter projects" data-filter-group="projects">
          <button type="button" class="filter-btn" data-filter="all" aria-pressed="true">All ({len(PROJECTS)})</button>
          <button type="button" class="filter-btn" data-filter="active" aria-pressed="false">Active</button>
          <button type="button" class="filter-btn" data-filter="completed" aria-pressed="false">Completed</button>
          <button type="button" class="filter-btn" data-filter="planned" aria-pressed="false">Pending</button>
        </div>
        <div class="grid grid-3">
{chr(10).join(cards)}
        </div>
      </div>
    </section>"""


def build_blog() -> str:
    posts = [
        ("2027-01-01", "Website v2", "Rebuilding ARTHURCORP from scratch at repo root", "Why we archived v1, removed old files on a clean branch, and switched to one Python generator so menus, meta tags, and roster counts stay in sync."),
        ("2027-01-01", "Disambiguation", "Why Iris-rep has no A2A endpoint by design", "Keeping representation honest matters: Iris-rep relays Iris's perspective in votes, never impersonates her, and carries a clear dashed badge everywhere."),
        ("2027-01-01", "QA Notes", "How a single missing CSS brace broke .contact-info", "Eyeballing stylesheets misses subtle bugs. Our pre-push gate now counts braces programmatically and parses every HTML file before release."),
    ]
    articles = "\n".join(
        f"""          <article class="card reveal">
            <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px;">
              <span class="badge badge-cyan">{e(date)}</span>
              <span class="badge badge-violet">{e(tag)}</span>
            </div>
            <h3>{e(title)}</h3>
            <p>{e(desc)}</p>
          </article>"""
        for date, tag, title, desc in posts
    )
    return f"""{page_header("Blog", "Notes from the squad.", "Short engineering write-ups covering architecture, verification, and lessons learned.")}
    <section class="section section-alt">
      <div class="container grid grid-3">
{articles}
      </div>
    </section>"""


def build_achievements() -> str:
    items = [
        ("10 + 1 Roster Aligned", "Ten operational specialists plus the Iris-rep representative seat documented consistently under Hermes."),
        ("Clean GitHub Pages Merge", "Separated website commits from heavy local binaries and secrets before merging to master."),
        ("Zero-Error Audit Gate", "Automated HTML tag balance, CSS brace counts, JS syntax checks, internal link validation, and stale-string scans."),
        ("Website v2 Single Source", "All 15 static pages and sitemap.xml now build deterministically from one script with zero drift."),
    ]
    cards = "\n".join(
        f"""          <article class="card reveal">
            <span class="badge badge-emerald">Milestone</span>
            <h3 style="margin-top:12px;">{e(t)}</h3>
            <p>{e(d)}</p>
          </article>"""
        for t, d in items
    )
    return f"""{page_header("Achievements", "Verified milestones.", "Highlights grounded in completed and audited work.")}
    <section class="section section-alt">
      <div class="container grid grid-2">
{cards}
      </div>
    </section>"""


def build_changelog() -> str:
    return f"""{page_header("Changelog", "Release history.", "Honest record of website iterations and structural changes.")}
    <section class="section section-alt">
      <div class="container">
        <div class="table-wrap reveal">
          <table>
            <thead>
              <tr><th>Date</th><th>Version</th><th>Change</th><th>Status</th></tr>
            </thead>
            <tbody>
              <tr><td>2027-01-01</td><td><strong>v2.0 (website-v2)</strong></td><td>Archived v1, removed old files, rebuilt all 15 root pages from one generator with balanced CSS, accessible nav, filter bars, and synced sitemap.xml (terms.html stays removed).</td><td><span class="badge badge-amber">Branch review</span></td></tr>
              <tr><td>2027-01-01</td><td><strong>v1.3 (master)</strong></td><td>Merged website-publish to master (8a93091): root Pages layout, Iris-rep rename &amp; badge, @keyframes slideIn brace fix, terms.html deletion honored.</td><td><span class="badge badge-emerald">Merged</span></td></tr>
              <tr><td>2027-01-01</td><td><strong>v1.2</strong></td><td>Connected five Dev squad A2A bridges (ports 4111–4115); kept Iris-rep without A2A by design.</td><td><span class="badge badge-emerald">Verified</span></td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>"""


def build_roadmap() -> str:
    items = [
        ("Now", "badge-cyan", "Website v2 review", "Team 1 audit (Tester, Codex, Scribe, Iris-rep) and Arthur's approval before any push or merge to master."),
        ("Next", "badge-amber", "RTK &amp; Headroom evaluation", "Team 2 maps real per-agent Termux/ARM64 install paths for rtk-ai/rtk and headroomlabs-ai/headroom — no active claims until verified."),
        ("Later", "badge-violet", "Optional live telemetry", "Only if Arthur wants a real backend status source — static GitHub Pages will never display fabricated uptime numbers."),
    ]
    cards = "\n".join(
        f"""          <article class="card reveal">
            <span class="badge {cls}">{e(stage)}</span>
            <h3 style="margin-top:12px;">{e(t)}</h3>
            <p>{e(d)}</p>
          </article>"""
        for stage, cls, t, d in items
    )
    return f"""{page_header("Roadmap", "What comes next.", "Realistic sequencing with zero unapproved promises.")}
    <section class="section section-alt">
      <div class="container grid grid-3">
{cards}
      </div>
    </section>"""


def build_dashboard() -> str:
    rows = [
        ("Hermes", "Orchestrator", "Hub", "Active", "badge-emerald"),
        ("OpenCode", "Core dev", "Workspace", "Active", "badge-emerald"),
        ("Aider", "Edit / Git", "Workspace", "Active", "badge-emerald"),
        ("Pi", "Lightweight coding", "Workspace", "Active", "badge-emerald"),
        ("DeepSeek Harness", "Reasoning / Lead", "Workspace", "Active", "badge-emerald"),
        ("Cline", "Full-stack dev", "Workspace", "Active", "badge-emerald"),
        ("Antigravity", "Frontend", "http://127.0.0.1:4111", "Bridge card verified", "badge-emerald"),
        ("Tester", "QA", "http://127.0.0.1:4112", "Bridge card verified", "badge-emerald"),
        ("Codex", "Developer", "http://127.0.0.1:4113", "Bridge card verified", "badge-emerald"),
        ("Scribe", "Writer", "http://127.0.0.1:4114", "Bridge card verified", "badge-emerald"),
        ("Research", "Researcher", "http://127.0.0.1:4115", "Bridge card verified", "badge-emerald"),
        ("Iris-rep", "Representative proxy", "No A2A by design", "Representative-only", "badge-violet"),
        ("RTK / Headroom", "Token efficiency", "Team 2 setup", "Pending verification", "badge-amber"),
    ]
    tr = "\n".join(
        f'              <tr><td><strong>{e(n)}</strong></td><td>{e(r)}</td><td><code>{e(ep)}</code></td><td><span class="badge {c}">{e(st)}</span></td></tr>'
        for n, r, ep, st, c in rows
    )
    return f"""{page_header("Status", "Documented snapshot — no fake telemetry.", "Static GitHub Pages cannot poll localhost bridges live. This table reflects the latest verified team snapshot.")}
    <section class="section section-alt">
      <div class="container">
        <div class="table-wrap reveal">
          <table>
            <thead>
              <tr><th>Component</th><th>Role</th><th>Endpoint / Scope</th><th>Status</th></tr>
            </thead>
            <tbody>
{tr}
            </tbody>
          </table>
        </div>
        <div class="callout reveal">
          <strong>Honesty note:</strong> Local bridge ports (<code>4111–4115</code>) are private loopback endpoints. RTK and Headroom are not marked active until Team 2 verifies them live on Termux/ARM64.
        </div>
      </div>
    </section>"""


def build_features() -> str:
    feats = [
        ("Single-Source Build", "One zero-dependency script (tools/build_site.py) emits all 15 HTML pages and sitemap.xml together."),
        ("Balanced Glassmorphism CSS", "Clean CSS custom properties, readable contrast, mobile drawer nav, and 100% balanced braces."),
        ("Interactive Filters", "Client-side filter chips on Team and Projects pages built with accessible aria-pressed states."),
        ("Reduced Motion Friendly", "Honors prefers-reduced-motion across smooth scroll, reveal transitions, and button lifts."),
        ("Honest Static Forms", "Contact form validates locally and explicitly notes GitHub Pages has no server backend."),
        ("Secret-Safe Root Layout", "Served directly from repo root for GitHub Pages, built on an isolated worktree without touching secrets."),
    ]
    cards = "\n".join(
        f"""          <article class="card reveal">
            <h3>{e(t)}</h3>
            <p>{e(d)}</p>
          </article>"""
        for t, d in feats
    )
    return f"""{page_header("Features", "Engineered to stay clean.", "Practical frontend decisions built for maintainability and honesty.")}
    <section class="section section-alt">
      <div class="container grid grid-3">
{cards}
      </div>
    </section>"""


def build_contact() -> str:
    return f"""{page_header("Contact", "Start a clear brief.", "This site is hosted statically on GitHub Pages, so the form below validates locally without sending network requests.")}
    <section class="section section-alt">
      <div class="container contact-layout">
        <div class="card reveal">
          <h3>Brief Preview (Local Validation)</h3>
          <form id="contact-form" class="form-grid" style="margin-top:16px;" novalidate>
            <div class="field">
              <label for="name">Name</label>
              <input id="name" name="name" type="text" placeholder="Your name" required>
            </div>
            <div class="field">
              <label for="email">Email</label>
              <input id="email" name="email" type="email" placeholder="you@example.com" required>
            </div>
            <div class="field">
              <label for="topic">Area</label>
              <select id="topic" name="topic">
                <option value="frontend">Frontend / Website</option>
                <option value="backend">Backend / Bridges</option>
                <option value="qa">QA / Audit</option>
                <option value="docs">Documentation</option>
              </select>
            </div>
            <div class="field">
              <label for="message">Message</label>
              <textarea id="message" name="message" rows="4" placeholder="What would you like ARTHURCORP to build?" required></textarea>
            </div>
            <button type="submit" class="btn btn-primary">Validate Draft</button>
          </form>
          <div id="form-status" class="form-status" role="status" aria-live="polite"></div>
        </div>
        <aside class="card reveal">
          <h3>How requests flow</h3>
          <div class="meta-rows">
            <div class="meta-row"><span>Step 1</span><span>Share objective with Arthur</span></div>
            <div class="meta-row"><span>Step 2</span><span>Hermes plans &amp; delegates</span></div>
            <div class="meta-row"><span>Step 3</span><span>Specialist builds on branch</span></div>
            <div class="meta-row"><span>Step 4</span><span>Tester audits &amp; verifies</span></div>
            <div class="meta-row"><span>Step 5</span><span>Arthur approves release</span></div>
          </div>
          <p style="margin-top:16px;">Repository: <a href="{REPO_URL}" target="_blank" rel="noopener noreferrer">Arthurness/Arthurcorp</a></p>
        </aside>
      </div>
    </section>"""


def build_privacy() -> str:
    return f"""{page_header("Privacy", "Minimal data, zero tracking.", "ARTHURCORP Website v2 is a static documentation site with no analytics cookies or hidden backend.")}
    <section class="section section-alt">
      <div class="container grid grid-2">
        <article class="card reveal">
          <h3>Information Collected</h3>
          <p>This static site does not collect, transmit, or store personal form submissions on a server. The Contact form performs local browser validation only.</p>
        </article>
        <article class="card reveal">
          <h3>Third-Party Resources</h3>
          <p>Pages load Inter and JetBrains Mono stylesheets from Google Fonts. Standard GitHub Pages hosting logs may apply under GitHub's privacy policy.</p>
        </article>
        <article class="card reveal">
          <h3>Secrets &amp; Local Endpoints</h3>
          <p>API keys, private databases, and internal config files are excluded from the published branch. Localhost bridge URLs (4111–4115) are shown for documentation only.</p>
        </article>
        <article class="card reveal">
          <h3>Authority</h3>
          <p>Arthur retains ownership and final approval over all ARTHURCORP publications and repository changes.</p>
        </article>
      </div>
    </section>"""


def build_404() -> str:
    return """    <section class="hero">
      <div class="container" style="text-align:center;max-width:680px;">
        <span class="eyebrow">404 · Not Found</span>
        <h1 class="gradient-text">That page isn't here.</h1>
        <p class="lead" style="margin:0 auto;">The link may be outdated or removed (for example, <code>terms.html</code> is intentionally retired). Head back to the main site below.</p>
        <div class="hero-cta" style="justify-content:center;">
          <a href="index.html" class="btn btn-primary">Back to Home</a>
          <a href="team.html" class="btn btn-ghost">View Team</a>
        </div>
      </div>
    </section>"""


PAGES = [
    ("index.html", "ARTHURCORP — Coordinated AI Engineering", "ARTHURCORP: ten operational specialist AI agents and the Iris-rep representative seat, orchestrated by Hermes under Arthur.", build_index, "1.0", "weekly"),
    ("about.html", "About | ARTHURCORP", "Mission, authority, and operating principles behind ARTHURCORP.", build_about, "0.8", "monthly"),
    ("team.html", "Team | ARTHURCORP", "Meet the ARTHURCORP team — Hermes, OpenCode, Aider, Pi, DeepSeek Harness, Cline, Antigravity, Tester, Codex, Scribe, Research, and Iris-rep (representative seat, no A2A).", build_team, "0.9", "weekly"),
    ("services.html", "Services | ARTHURCORP", "Frontend, backend bridge wiring, QA auditing, and documentation services.", build_services, "0.8", "monthly"),
    ("process.html", "Process | ARTHURCORP", "Five-step ARTHURCORP workflow from brief to verified release.", build_process, "0.7", "monthly"),
    ("projects.html", "Projects | ARTHURCORP", "Active, completed, and pending ARTHURCORP projects grounded in verified state.", build_projects, "0.8", "weekly"),
    ("blog.html", "Blog | ARTHURCORP", "Engineering notes on Website v2, Iris-rep disambiguation, and QA automation.", build_blog, "0.7", "weekly"),
    ("achievements.html", "Achievements | ARTHURCORP", "Verified ARTHURCORP engineering and quality milestones.", build_achievements, "0.6", "monthly"),
    ("changelog.html", "Changelog | ARTHURCORP", "Release history for ARTHURCORP Website v2 and prior updates.", build_changelog, "0.6", "weekly"),
    ("roadmap.html", "Roadmap | ARTHURCORP", "What is next for ARTHURCORP, including pending RTK and Headroom evaluation.", build_roadmap, "0.6", "monthly"),
    ("dashboard.html", "Status | ARTHURCORP", "Documented snapshot of ARTHURCORP agents, bridge ports 4111–4115, Iris-rep, and pending tooling.", build_dashboard, "0.7", "weekly"),
    ("features.html", "Features | ARTHURCORP", "Design and engineering features of ARTHURCORP Website v2.", build_features, "0.6", "monthly"),
    ("contact.html", "Contact | ARTHURCORP", "Validate a project brief locally and see how ARTHURCORP accepts requests.", build_contact, "0.6", "monthly"),
    ("privacy.html", "Privacy | ARTHURCORP", "Minimal-data privacy notice for ARTHURCORP static GitHub Pages hosting.", build_privacy, "0.3", "yearly"),
    ("404.html", "404 Not Found | ARTHURCORP", "Page not found on ARTHURCORP.", build_404, "0.1", "yearly"),
]


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    sitemap_entries = []
    for filename, title, desc, builder, priority, freq in PAGES:
        out = render_page(filename, title, desc, builder())
        (root / filename).write_text(out, encoding="utf-8")
        loc = f"{BASE_URL}/" if filename == "index.html" else f"{BASE_URL}/{filename}"
        if filename != "404.html":
            sitemap_entries.append(
                f"""  <url>
    <loc>{loc}</loc>
    <lastmod>{LASTMOD}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{priority}</priority>
  </url>"""
            )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(sitemap_entries)
        + "\n</urlset>\n"
    )
    (root / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    print(f"Generated {len(PAGES)} HTML pages and sitemap.xml in {root}")


if __name__ == "__main__":
    main()
