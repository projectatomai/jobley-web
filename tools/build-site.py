#!/usr/bin/env python3
"""Generate the standalone Jobley volunteer website."""
import json, os, re, runpy, shutil, sys
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT = os.path.join(ROOT, "dist")
VOLUNTEER_GROUPS = runpy.run_path(os.path.join(ROOT, "tools", "atom-volunteer-roles.py"))["GROUPS"]
NEW_RESEARCH = {'Baby products': ('atom-baby-products', 'Research and education only. No product is available and no children participate in prototype tests.'), 'Sell your home by owner': ('atom-sell-your-home-by-owner', 'Create free guides for owners who choose to sell without a listing agent. No brokerage, listings, personalized advice, transactions or lender referrals.'), 'Online banking research': ('atom-online-banking-research', 'Unpaid, pre-charter research using fictional data only. No bank is open. No customer accounts, money movement, loans, or applications.'), 'Litter, recycling and clean waterways': ('atom-clean-waterways', 'Volunteer with public-source research or permitted dry-land cleanup. No entering water, handling hazardous items or installing equipment.'), 'Mosquito control research': ('atom-mosquito-control-research', 'Research-only. No pesticide formulation, spraying, biological releases, animal testing or extermination service.')}
PROJECT_WORK = runpy.run_path(os.path.join(ROOT, "tools", "glimmer-project-roles.py"))["ROLES"]
PROJECT_ROLE_TRACKS = {title: (group, route, scope, curriculum, motif)
                       for group, title, route, scope, _, _, curriculum, motif in PROJECT_WORK}
# Extend an existing workstream without replacing its group-wide routes or scope.
PROJECT_GROUPS = {}
for group, title, route, scope, description, first_task, *_ in PROJECT_WORK:
    existing = next((roles for name, roles in VOLUNTEER_GROUPS if name == group), None)
    if existing is None:
        existing = []
        PROJECT_GROUPS[group] = (route, scope)
        VOLUNTEER_GROUPS.append((group, existing))
    existing.append((title, description, first_task))
VOLUNTEER_COUNT = sum(len(roles) for _, roles in VOLUNTEER_GROUPS)
SOLAR_ROOF = "https://projectatom.ai/#solar-roof-tiles"
OPEN_DESIGN_ROLES = {
    "Cat tree and pet furniture designer": ("cat-tree", "cat-tree", "pet-furniture"),
    "Scratching post product designer": ("scratching-post", "scratching-post", "pet-furniture"),
    "Leash and collar hardware sourcing volunteer": ("dog-walking-gear", "dog-walking-gear", "pet-gear"),
    "Pet-friendly textile materials developer": ("pet-friendly-fabrics", "pet-friendly-fabrics", "pet-textiles"),
    "Local vehicle distribution and service planner": ("global-distribution", "global-product-distribution", "local-distribution"),
    "Local delivery network and driver operations planner": ("global-distribution", "global-product-distribution", "delivery-network"),
    "Shipping platform software and reliability volunteer": ("global-distribution", "global-product-distribution", "shipping-software"),
    "Cross-border freight, customs and sourcing specialist": ("global-distribution", "global-product-distribution", "freight-documentation"),
}
CIVILIAN_ENERGY = "https://projectatom.ai/nuclear-disarmament#civilian-energy"

# ---- The product, in one place -------------------------------------------------------------
NAME = "Jobley"
DOMAIN = "jobley.ai"
SLUG = "jobley"                 # Pages project, analytics data-site, bundle id suffix, MCP server name
SITE = f"https://{DOMAIN}"
V = "20261127"                   # cache-buster for the icon, favicon and social card
VOLUNTEER_CSS_V = "20261129d"    # bump whenever assets/volunteer.css changes; only /volunteer/ and /careers/ load it
VOLUNTEER_CSS = f"volunteer.css?v={VOLUNTEER_CSS_V}"
ATOM = "https://projectatom.ai/"
GUARANTEE = "Only Project ATOM posts here. Volunteer work is open to everyone, with no application."
# ---------------------------------------------------------------------------------------------


if "--release" in sys.argv:
    raise SystemExit("Jobley is website-only; native release publishing is disabled.")

GLIMMER_DOWNLOAD = "https://glimmertoday.ai/download"
LEARNING = runpy.run_path(os.path.join(ROOT, "tools", "learning-paths.py"))
ART = runpy.run_path(os.path.join(ROOT, "tools", "role-illustrations.py"))


LINE = "Find open volunteer work for Project ATOM. Pick something you want to help with and start working with people in Glimmer. No application or permission needed."
DESC = f"{NAME} is Project ATOM’s own board for volunteer work. Open to people anywhere in the world. Every role is unpaid and optional; join directly in Glimmer."
TITLE = f"{NAME} · Volunteer work with Project ATOM"

ORG = {"@type": "Organization", "@id": "https://projectatom.ai/#org", "name": "Project ATOM", "url": "https://projectatom.ai/"}
APP = {"@type": "WebApplication", "@id": f"{SITE}/#app", "name": NAME, "url": f"{SITE}/", "description": DESC,
       "applicationCategory": "BusinessApplication", "applicationSubCategory": "Volunteer board",
       "browserRequirements": "A web browser; Glimmer opens the linked communities.", "isAccessibleForFree": True,
       "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD",
                  "availability": "https://schema.org/InStock"},
       "image": f"{SITE}/assets/site-icon.svg",
       "featureList": ["Volunteer opportunities open to people anywhere in the world",
                       "Go straight to the relevant Glimmer trade community", "No volunteer application or résumé collection"],
       "author": {"@id": "https://projectatom.ai/#org"}, "publisher": {"@id": "https://projectatom.ai/#org"},
       "sameAs": ["https://projectatom.ai/apps"]}

ICON_ARROW = '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'
ICON_SEARCH = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>'
ICON_PEN = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20h9"/><path d="M16.376 3.622a1 1 0 0 1 3.002 3.002L7.368 18.635a2 2 0 0 1-.855.506l-2.872.838a.5.5 0 0 1-.62-.62l.838-2.872a2 2 0 0 1 .506-.854z"/></svg>'
ICON_HAND = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M19 8v6"/><path d="M22 11h-6"/></svg>'
ICON_BELL = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg>'
ICON_PLUG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22v-5"/><path d="M15 8V2"/><path d="M17 8a1 1 0 0 1 1 1v4a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4V9a1 1 0 0 1 1-1z"/><path d="M9 8V2"/></svg>'
ICON_BOOK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/></svg>'
ICON_HOME = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg>'
ICON_HELP = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><path d="M12 17h.01"/></svg>'
ICON_SHIELD = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/></svg>'

NAV = [("/volunteer/", "Volunteer work", "nav-hide-sm"), (GLIMMER_DOWNLOAD, "Get Glimmer", "")]
FOOT_NAV = [("/volunteer/", "Volunteer work"), ("/careers/", "Careers"),
            (GLIMMER_DOWNLOAD, "Download Glimmer"), ("/help/", "Help"), ("https://projectatom.ai/", "Project ATOM")]



def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"


def head(path, title, desc, graph, noindex=False, home=False, scripts=(), raw_meta=None, styles=()):
    url = SITE + path
    meta = []
    if raw_meta is not None:
        meta += raw_meta
    elif noindex:
        meta.append('  <meta name="robots" content="noindex">')
    else:
        meta.append(f'  <meta name="description" content="{desc}">')
    meta += ['  <meta name="theme-color" content="#faf6ee" media="(prefers-color-scheme: light)">',
             '  <meta name="theme-color" content="#0d1511" media="(prefers-color-scheme: dark)">']
    if not noindex and raw_meta is None:
        meta += [f'  <link rel="canonical" href="{url}">']
    if not noindex:
        meta += ['  <meta property="og:type" content="website">', f'  <meta property="og:site_name" content="{NAME}">',
                 '  <meta property="og:locale" content="en_US">',
                 f'  <meta property="og:title" content="{title}">', f'  <meta property="og:description" content="{desc}">',
                 '  <meta name="twitter:card" content="summary_large_image">',
                 f'  <meta name="twitter:title" content="{title}">', f'  <meta name="twitter:description" content="{desc}">',
                 '  <meta name="author" content="Project ATOM">']
    meta += ['  <link rel="icon" href="/assets/site-icon.svg" type="image/svg+xml">',
             '  <link rel="stylesheet" href="/assets/site.css">',
             *[f'  <link rel="stylesheet" href="/assets/{style}">' for style in styles]]
    meta += [f'  <script src="/assets/{s}" defer></script>' for s in scripts]
    meta += ['  <script src="/assets/share.js" defer></script>' if home else None,
             f'  <title>{title}</title>', ('  ' + (graph if isinstance(graph, str) else ld(graph))) if graph else None]
    return '<!doctype html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1">\n' + "\n".join(m for m in meta if m) + "\n</head>\n"


def header(current=None, body_class=None):
    current_attr = ' aria-current="page"'
    links = "\n".join(f'        <a class="{c}" href="{h}"{current_attr if h == current else ""}>{t}</a>' for h, t, c in NAV)
    cta = f'<a class="nav-cta" href="/volunteer/"{current_attr if current == "/volunteer/" else ""}>Find volunteer work</a>'
    body = f'<body class="{body_class}">' if body_class else "<body>"
    return f'''{body}
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="shell nav">
      <a class="wordmark" href="/" aria-label="{NAME} home"><img src="/assets/site-icon.svg" alt="" width="30" height="30">{NAME}</a>
      <nav aria-label="Main">
{links}
        {cta}
      </nav>
    </div>
  </header>
'''


def footer():
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in FOOT_NAV)
    return f'''  <footer>
    <div class="shell footer">
      <a class="product-credit" href="https://projectatom.ai/" target="_blank" rel="noopener noreferrer"><span>A Project ATOM project</span></a>
      <nav aria-label="Footer">{nav}</nav>
    </div>
    <div class="shell footer-credit">
      <span>Standalone source edition</span>
      <span>Volunteer work only. Join directly in Glimmer.</span>
    </div>
  </footer>
</body>
</html>
'''


def crumbs(name, path):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": NAME, "item": SITE + "/"},
                                                           {"@type": "ListItem", "position": 2, "name": name, "item": SITE + path}]}


def webpage(path, name, desc):
    return {"@type": "WebPage", "@id": f"{SITE}{path}#webpage", "url": SITE + path, "name": name, "description": desc,
            "isPartOf": {"@id": f"{SITE}/#website"}, "inLanguage": "en-US", "publisher": {"@id": "https://projectatom.ai/#org"},
            "about": {"@id": f"{SITE}/#app"}}


def write(rel_path, text):
    p = os.path.join(OUTPUT, rel_path)
    os.makedirs(os.path.dirname(p) or ROOT, exist_ok=True)
    open(p, "w").write(text)


RULES = [("Project ATOM only.", "The board lists only Project ATOM volunteer roles."),
         ("Open to everyone.", "Pick a role and connect directly in Glimmer. No application or résumé."),
         ("Clear scope.", "Each role describes the contribution and identifies planning work as such."),
         ("Privacy and safety.", "Do not ask for money, sensitive personal information, or confidential work.")]


def closing():
    return f'''    <section class="section" aria-labelledby="closing-title">
      <div class="shell">
        <h2 id="closing-title">Start working together in Glimmer.</h2>
        <p class="lead">Jobley is a website. Browse here, then open the matching Glimmer community from the role you choose. Say what you can help with, find teammates, and pick a first task.</p>
        <div class="actions">
          <a class="button" href="{GLIMMER_DOWNLOAD}">Download Glimmer {ICON_ARROW}</a>
          <a class="button secondary" href="/volunteer/">Browse volunteer work</a>
        </div>
      </div>
    </section>
'''


BOARD_ID = "volunteer-board"     # the roster wrapper on /volunteer/; the browse link scrolls here
START_IDS = {"getting-started", "getting-started-title", BOARD_ID}   # volunteer_page() asserts no role or group slug takes one


def getting_started(on_board=False, indent="        "):
    """Offer two starting points; only opening a role's community requires Glimmer."""
    if on_board:
        go = (f'<a class="button secondary" href="#{BOARD_ID}">Browse volunteer work'
              ' <span aria-hidden="true">↓</span></a>')
    else:
        go = f'<a class="button secondary" href="/volunteer/">Browse volunteer work {ICON_ARROW}</a>'
    lines = [
        '<section class="getting-started" id="getting-started" aria-labelledby="getting-started-title">',
        '  <div class="gs-head">',
        '    <h2 class="gs-title" id="getting-started-title">Getting started</h2>',
        '    <p class="gs-kicker">No application needed.</p>',
        '  </div>',
        '  <ul class="gs-steps" role="list">',
        '    <li class="gs-step gs-step-primary">',
        '      <h3><span class="gs-label">New to Glimmer?</span> Get the app</h3>',
        '      <p>Download Glimmer to open a role’s community and start working with others.</p>',
        f'      <a class="button download-button" href="{GLIMMER_DOWNLOAD}">Download Glimmer {ICON_ARROW}</a>',
        '    </li>',
        '    <li class="gs-step">',
        '      <h3><span class="gs-label">Already have Glimmer?</span> Find your first role</h3>',
        '      <p>Pick a role and select <strong>Start in Glimmer</strong>. Just looking? You can browse without the app.</p>',
        f'      {go}',
        '    </li>',
        '  </ul>',
        '  <p class="gs-note">All roles are unpaid and optional. Browse on Jobley; work together in Glimmer.</p>',
        '</section>',
    ]
    return "\n".join(indent + line for line in lines)


def index():
    graph = [{"@type": "WebSite", "@id": f"{SITE}/#website", "url": SITE + "/", "name": NAME, "description": DESC, "inLanguage": "en-US",
              "publisher": {"@id": "https://projectatom.ai/#org"}},
             {**webpage("/", TITLE, DESC), "mainEntity": {"@id": f"{SITE}/#app"}}, APP, ORG]
    share = (f'<button type="button" class="pm-share-btn app-share" data-pm-share data-share-url="{SITE}/" data-share-title="{NAME}" '
             f'data-share-text="Find open volunteer work with Project ATOM." aria-haspopup="menu" aria-label="Share {NAME}">'
             '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
             '<path d="M12 3v12"/><path d="m7.5 7.5 4.5-4.5 4.5 4.5"/><path d="M5 12v6.5A2.5 2.5 0 0 0 7.5 21h9a2.5 2.5 0 0 0 2.5-2.5V12"/></svg><span data-pm-share-label>Share</span></button>')
    rules = "\n".join(f'          <article><h3>{a.rstrip(".")}</h3><p>{b}</p></article>' for a, b in RULES[:4])
    h = head("/", TITLE, DESC, graph, home=True) + header()
    h += f'''
  <main id="main">
    <section class="hero" aria-labelledby="hero-title">
      <div class="shell">
        <p class="pill"><i></i>Project ATOM · Volunteer work</p>
        <h1 id="hero-title">Find work you want <em>to help with.</em></h1>
{getting_started()}
        <p class="lead">{LINE} <strong>No AI screens, scores or ranks anyone.</strong></p>
        <p class="guarantee"><strong>Our promise:</strong> {GUARANTEE}</p>
        <div class="actions">
          <a class="button secondary" href="/careers/">Explore by career</a>
          <a class="button secondary" href="/volunteer/#app-support">Find app support tasks</a>
          {share}
        </div>

      </div>
    </section>

    <section id="how" class="section">
      <div class="shell">
        <div class="section-head">
          <span class="mark">how it works</span>
          <h2>Pick something useful. <em>Build it together.</em></h2>
          <p class="lead">Project ATOM posts the kinds of work it needs help with. Drivers, farmers, engineers, data scientists, and people from every trade are welcome. You can learn with others or get straight to work on something you know.</p>
        </div>
        <ol class="steps">
          <li><h3>Pick what you want to help with</h3><p>Start with the volunteer roster. There is no application, résumé or approval to wait for.</p></li>
          <li><h3>Find your trade in Glimmer</h3><p>Ask what needs doing, share an idea, or see who is already working on it.</p></li>
          <li><h3>Organize with others</h3><p>Share a concrete next step and coordinate so people aren’t duplicating work.</p></li>
          <li><h3>Share useful progress</h3><p>Post what you tried, what you learned, and what someone else can pick up.</p></li>
        </ol>
      </div>
    </section>

    <section id="good-jobs" class="section band" aria-labelledby="good-title">
      <div class="shell">
        <div class="section-head">
          <span class="mark">the rules</span>
          <h2 id="good-title">What belongs <em>on the board.</em></h2>
          <p class="lead">Every listing follows the same volunteer guidelines. <a href="/help/#rules">Read all the rules</a></p>
        </div>
        <div class="connect">
{rules}
        </div>
      </div>
    </section>

    <section id="privacy" class="section band" aria-labelledby="privacy-title">
      <div class="shell">
        <div class="section-head">
          <span class="mark">promises</span>
          <h2 id="privacy-title">People first, <em>in&nbsp;writing.</em></h2>
        </div>
        <div class="trio">
          <div><h3>No AI screening, ever</h3><p>No screening stands between you and the volunteer community. Join in directly.</p></div>
          <div><h3>Only what we need</h3><p>Jobley does not collect applications or résumés from volunteers.</p></div>
          <div><h3>Free to browse</h3><p>Use the site without an account. Open your role’s Glimmer community to start working with others.</p></div>
        </div>
      </div>
    </section>

{closing()}'''
    h += "  </main>\n" + footer()
    write("index.html", h)



def app_support_section():
    support = runpy.run_path(os.path.join(ROOT, "tools", "atom-app-support.py"))
    apps = support["APPS"]
    assert len(apps) == len({slug for _, slug, *_ in apps}) == 10
    # Styled by assets/volunteer.css. A card holds no nested <li> or <section>: the tests read each card up to its first </li>.
    icon = lambda slug: "/assets/site-icon.svg"
    arrow = lambda where: f'<span class="app-action-meta" aria-hidden="true"><span>{where}</span> ↗</span>'
    cards, index = [], []
    for name, slug, mobile, build, test, help in apps:
        extra = support["EXTRA_PLATFORMS"].get(slug, ())
        platforms = ["Website"] if slug == SLUG else ["Apple silicon Mac", *([mobile] if mobile else []), *extra] if mobile or extra else ["Apple silicon Mac only"]
        chips = '<span class="visually-hidden">, </span>'.join(f'<span class="chip">{escape(platform)}</span>' for platform in platforms)
        index.append(f'<li><a href="#app-support-{slug}"><img src="{icon(slug)}" alt="" width="26" height="26" loading="lazy" decoding="async">{escape(name)}</a></li>')
        for key, label, task, track, community in (
            ("build", "Web engineering" if slug == SLUG else "Swift engineering", build, "software", "atom-software"),
            ("qa", "QA testing", test, "qa", "atom-software"),
            ("community", "Community support", help, "community", "atom-community"),
        ):
            learning_page(f"/volunteer/learn/{slug}-{key}/", f"{name}: {label}", task, track, community,
                          task, f"/volunteer/#app-support-{slug}")
        cards.append(f'''<li class="app-support-card" id="app-support-{slug}">
        <div class="app-card-head">
          <img src="{icon(slug)}" alt="" width="48" height="48" loading="lazy" decoding="async">
          <div>
            <h3>{escape(name)}</h3>
            <p class="app-support-platforms">{chips}</p>
          </div>
        </div>
        <dl class="app-tracks">
          <div class="app-track app-track-swift"><dt>{"Web engineering" if slug == SLUG else "Swift engineering"}</dt><dd>{escape(build)}</dd></div>
          <div class="app-track app-track-qa"><dt>QA testing</dt><dd>{escape(test)}</dd></div>
          <div class="app-track app-track-community"><dt>Community support</dt><dd>{escape(help)}</dd></div>
        </dl>
        <p class="app-support-note">Starter curricula: <a href="/volunteer/learn/{slug}-build/">Engineering</a> · <a href="/volunteer/learn/{slug}-qa/">QA</a> · <a href="/volunteer/learn/{slug}-community/">Support</a>.</p>
        <p class="app-support-note">In Glimmer, name {escape(name)} and the kind of work you’d like to help with.</p>
        <div class="app-support-actions">
          <a href="glimmer://community/atom-software" aria-label="Build or test {escape(name)} in the Glimmer Software community"><span>Build or test in Glimmer</span>{arrow("Software community")}</a>
          <a href="glimmer://community/atom-community" aria-label="Support {escape(name)} in the Glimmer Community group"><span>Support in Glimmer</span>{arrow("Community group")}</a>
        </div>
      </li>''')
    return f'''<section class="volunteer-section app-support" id="app-support" aria-labelledby="app-support-title">
      <div class="app-support-head">
        <div>
          <p class="app-support-eyebrow">Ten projects · Three ways to help</p>
          <h2 id="app-support-title">App support and development</h2>
          <p class="app-support-lead">Volunteer on ten Project ATOM projects, including the Jobley website. Swift engineers can help build apps for Apple silicon Macs and, where listed, iOS, iPadOS, and visionOS. QA testers can check releases, and community volunteers can answer questions or improve guides.</p>
        </div>
        <p class="app-support-terms">Give whatever time you choose. These are unpaid volunteer contributions. Join directly in the shared Glimmer communities; no application or résumé. Never post credentials or personal data.</p>
      </div>
      <nav aria-label="Project ATOM projects"><ul class="app-support-index">{"".join(index)}</ul></nav>
      <ul class="app-support-grid">{"".join(cards)}</ul>
    </section>'''


def volunteer_switch(current):
    """The roster / by-career switch at the top of /volunteer/ and /careers/."""
    cur = lambda path: ' aria-current="page"' if path == current else ""
    return (f'<nav class="volunteer-switch" aria-label="Volunteer directories">'
            f'<a href="/volunteer/"{cur("/volunteer/")}><strong>Volunteer roster</strong><span>{VOLUNTEER_COUNT} roles and 10 projects</span></a>'
            f'<a href="/careers/"{cur("/careers/")}><strong>Ideas by career</strong><span>848 titles in 22 families</span></a></nav>')


def trade_training_section():
    return """<section class="volunteer-section trade-training" id="skilled-trades-training" aria-labelledby="skilled-trades-heading">
      <h2 id="skilled-trades-heading">Electrical, plumbing and HVAC learning paths</h2>
      <p>Start with free introductory learning in Glimmer. It is peer learning, not accredited training, an apprenticeship, a license or a certification. Learn at your own pace and take those skills wherever you choose. The paths are open whether or not you contribute in Glimmer, and do not promise placement or authorization to do trade work.</p>
      <ol class="board">
        <li class="job trade-path" id="electrical-training"><div><h3><a href="#electrical-training">Electrical</a></h3>
          <p>Start with electrical safety and reading simple diagrams. For hands-on training, look for a recognized electrical trade program or registered apprenticeship. Ask your local licensing authority about required classroom hours, supervised experience and exams.</p></div></li>
        <li class="job trade-path" id="plumbing-training"><div><h3><a href="#plumbing-training">Plumbing</a></h3>
          <p>Start with water supply, drainage and reading plans. For hands-on training, look for a recognized plumbing program or registered apprenticeship. Confirm supervised experience, exams, license levels and permitted work with the authority where you live.</p></div></li>
        <li class="job trade-path" id="hvac-training"><div><h3><a href="#hvac-training">Heating, ventilation and air conditioning (HVAC)</a></h3>
          <p>Start with ventilation and cooling fundamentals. Look for a recognized HVAC program or registered apprenticeship. In the United States, check the <a href="https://www.epa.gov/section608/section-608-technician-certification-requirements">EPA’s Section 608 requirements</a> before refrigerant-related work, and check any separate local license requirements.</p></div></li>
      </ol>
      <p>Use your national or regional apprenticeship office or licensing authority to verify a provider, entry requirements, supervised hours and any tuition, materials or exam fees. In the United States, start with the <a href="https://www.apprenticeship.gov/career-seekers">U.S. Department of Labor’s apprenticeship finder</a>. Formal training and exams are separate from Glimmer.</p>
      <p>For Project ATOM, stick to learning, planning and peer review. Do not do hands-on or regulated work unless you are qualified, authorized and supervised as required.</p>
      <p><a class="button secondary" href="glimmer://community/atom-data-centers-trades">Open Data Centers and Trades in Glimmer</a></p>
    </section>"""


def learning_page(path, title, description, track, community, first_task, parent, formal=None, occupation=None, art_src=None):
    if art_src is None:
        art_src = ART["art"](write, "support", path.strip("/").split("/")[-1], ART["role_motif"](title, community))
    project_role = PROJECT_ROLE_TRACKS.get(title)
    concept, exercise, artifact, resource = project_role[3] if project_role else LEARNING["TRACKS"][track]
    if formal is None:
        formal = LEARNING["FORMAL"].get(track, (
            "Look up the occupation, then compare entry qualifications and training where you live. Ask a provider which skills and supervised hours it covers.",
            LEARNING["BLS"]))
    d = f"Free starter curriculum, practice and next steps for {title}."
    rendered_steps = (
        ("Learn how the work fits together", concept, resource, "Read the learning resource"),
        ("Do a first exercise", first_task, None, None),
        ("Practice and compare", exercise, None, None),
        ("Show what you learned", artifact + " Ask someone to review what you made and explain one thing you would improve.", None, None),
    )
    steps = "".join(
        f'<li><h3>{escape(label)}</h3><p>{escape(copy)}</p>'
        + (f'<a href="{escape(url)}">{escape(link)}</a>' if url else '') + '</li>'
        for label, copy, url, link in rendered_steps)
    next_heading = "Scope and next steps" if project_role else "Formal training and next steps"
    training = (f"<p>{escape(project_role[2])}</p>" if project_role else
                f'<p>{escape(formal[0])}</p>\n        <p><a href="{escape(formal[1])}">Explore the training route</a></p>')
    refs = f'<p><a href="{escape(occupation)}">Read about the occupation and typical training</a></p>' if occupation and occupation != formal[1] else ''
    scope = "These are free introductory exercises, not a credential or a job offer. Keep practice to public or sample material. Regulated or hazardous tasks require independent qualifications, authorization and supervision where applicable."
    fallback = (f' · <a href="{CIVILIAN_ENERGY}">Civilian energy workstream on the web</a>'
                if community == "atom-civilian-nuclear-energy" else "")
    if community == "atom-build-solar-roof-tiles":
        fallback = f' · <a href="{SOLAR_ROOF}">Solar roof tile project on the web</a>'
    if title in OPEN_DESIGN_ROLES:
        fragment = OPEN_DESIGN_ROLES[title][1]
        fallback = f' · <a href="{ATOM}open-designs#{fragment}">Read the open design brief on the web</a>'
    h = head(path, escape(title) + f" starter curriculum · {NAME}", escape(d), None, noindex=True, styles=(VOLUNTEER_CSS,)) + header()
    h += f'''  <main id="main" class="shell role-guide">
      <div class="page-head">
        <p><a href="{escape(parent)}">← Back to the directory</a></p>
        {ART["image"](art_src, "guide")}
        <span class="mark">Free starter curriculum</span>
        <h1>{escape(title)}</h1>
        <p class="lead">{escape(description)}</p>
        <p>Read the whole learning path here. Glimmer is optional for reading and is where you can ask questions or share progress.</p>
      </div>
      <section aria-labelledby="curriculum-heading">
        <h2 id="curriculum-heading">Your starter curriculum</h2>
        <ol class="curriculum-steps">{steps}</ol>
      </section>
      <section class="role-guide-next" aria-labelledby="training-heading">
        <h2 id="training-heading">{next_heading}</h2>
        {training}{refs}
        <p>{escape(scope)}</p>
        <p><a class="button secondary" href="glimmer://community/{community}">Discuss in Glimmer</a>
        <a href="{GLIMMER_DOWNLOAD}">Download Glimmer</a> · <a href="{LEARNING["WIKI"]}">Glimmer learning wiki</a>{fallback}</p>
      </section>
    </main>
''' + footer()
    write(path.strip("/") + "/index.html", h)


def volunteer_track(group, title, trade):
    lower = title.lower()
    if title in PROJECT_ROLE_TRACKS: return None
    if title in OPEN_DESIGN_ROLES: return OPEN_DESIGN_ROLES[title][2]
    if group in NEW_RESEARCH: return trade.removeprefix("atom-")
    if group == "Solar roof tiles": return "solar-roof-envelope" if "envelope" in lower else "solar-roof-pv"
    if group == "Civilian nuclear energy":
        if "licensing" in lower: return "civilian-energy-oversight"
        if "grid" in lower: return "civilian-energy-grid"
        return "civilian-energy-preparedness"
    if any(x in lower for x in ("electrical", "electrician")): return "electrical"
    if "plumb" in lower: return "plumbing"
    if "cooling" in lower or "hvac" in lower: return "hvac"
    if "veterinar" in lower: return "veterinary"
    if "research" in lower and trade == "atom-health-veterinary": return "health-veterinary"
    if "educat" in lower or "training" in lower: return "education"
    if "budget" in lower or "finance" in lower: return "finance"
    return trade.removeprefix("atom-")


def volunteer_page():
    t = f"Find community work in Glimmer · {NAME}"
    d = "Explore unpaid community work in chip design and manufacturing, worldwide data centers, software, AI, and more. Pick a task and get started in Glimmer."
    graph = [webpage("/volunteer/", t, d), crumbs("Community work in Glimmer", "/volunteer/"), ORG]
    groups = VOLUNTEER_GROUPS
    sl = lambda text: re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    titles = [sl(title) for _, roles in groups for title, _, _ in roles]
    assert len(titles) == len(set(titles))
    assert not START_IDS & (set(titles) | {sl(group) for group, _ in groups}), "a role or group slug collides with a Getting started id"
    toc ='<li><a href="#app-support">App support and development</a></li><li><a href="#skilled-trades-training">Electrical, plumbing and HVAC training</a></li>' + "".join(f'<li><a href="#{sl(group)}">{escape(group)}</a></li>' for group, _ in groups)
    sections = []
    def trade_category(group, title):
        if title in PROJECT_ROLE_TRACKS: return PROJECT_ROLE_TRACKS[title][1]
        if group in PROJECT_GROUPS: return PROJECT_GROUPS[group][0]
        if group in NEW_RESEARCH: return NEW_RESEARCH[group][0]
        t = title.lower()
        if title in OPEN_DESIGN_ROLES: return "atom-build-" + OPEN_DESIGN_ROLES[title][0]
        if group == "Leadership and operations": return "atom-leadership-operations"
        if group == "Glimmer and community": return "atom-design-media" if "writer" in t or "design and media" in t else "atom-community"
        if group == "Software and AI": return "atom-ai-data" if any(x in t for x in ("ai ", "model", "data scientist", "distillation")) else "atom-software"
        if group == "Free meals, farming and delivery":
            if "farm" in t or "sourcing" in t: return "atom-farming"
            if any(x in t for x in ("driver", "dispatch", "route")): return "atom-delivery-driving"
            return "atom-kitchens-food"
        if group == "Free movie and TV streaming": return "atom-film-tv-production"
        if group == "Chip design and manufacturing": return "atom-chips-manufacturing"
        if group == "Solar roof tiles": return "atom-build-solar-roof-tiles"
        if group == "Civilian nuclear energy": return "atom-civilian-nuclear-energy"
        if group == "Data centers, power and manufacturing": return "atom-data-centers-trades"
        if group == "Health, veterinary care and research": return "atom-health-veterinary"
        if group == "Motors, robotics and space": return "atom-motors" if any(x in t for x in ("vehicle", "ev ", "charging")) else "atom-robotics-space"
        raise ValueError("Missing Glimmer category for " + group)
    for group, roles in groups:
        items = []
        for title, description, exercise in roles:
            title_html = escape(title)
            trade = trade_category(group, title)
            guide = f"/volunteer/learn/{sl(title)}/"
            motif = PROJECT_ROLE_TRACKS[title][4] if title in PROJECT_ROLE_TRACKS else ART["role_motif"](title, trade)
            role_src = ART["art"](write, "volunteer", sl(title), motif)
            learning_page(guide, title, description, volunteer_track(group, title, trade), trade, exercise, "/volunteer/#" + sl(title), art_src=role_src)
            formal = '<li>See the <a href="#skilled-trades-training">formal electrical, plumbing and HVAC paths</a> for supervised training and credential guidance.</li>\n' if sl(title) in {"cleanroom-facilities-and-trades-adviser", "data-center-electrical-facilities-volunteer", "data-center-cooling-and-mechanical-volunteer", "data-center-field-trades-adviser"} else ""
            web_brief = (
                f'<p><a href="{ATOM}open-designs#{OPEN_DESIGN_ROLES[title][1]}">Read the open design brief on the web</a></p>'
                if title in OPEN_DESIGN_ROLES else ""
            )
            items.append(f'''<li class="job" id="{sl(title)}">
              <div class="role-card-heading">{ART["image"](role_src)}<div><h3><a href="{guide}">{title_html}</a></h3><p class="co">Community work in Glimmer · Unpaid</p></div></div>
              <p class="volunteer-description">{escape(description)}</p>
              <details class="volunteer-learning"><summary>Getting started and learning path</summary><ol>
                <li>{escape(exercise)}</li>
                <li><a href="{guide}">Read the full starter curriculum for {title_html}</a>.</li>
                <li>Share what you tried or ask for feedback in the matching Glimmer community. Use public or sample material, not private records.</li>
{formal}              </ol>{web_brief}</details>
              <div class="job-actions"><a class="button secondary" href="glimmer://community/{trade}" aria-label="Start in Glimmer: {title_html}">Start in Glimmer <span aria-hidden="true">↗</span></a></div>
            </li>''')
        scope = (
            f'<p>Public-source research and education only. There is no construction, facility work, fuel processing, weapons work, or use of restricted information. No application is needed. <a href="{CIVILIAN_ENERGY}">Read about the civilian energy workstream on the web</a>.</p>'
            if group == "Civilian nuclear energy" else ""
        )
        if group == "Pet products and local distribution":
            scope = '<p>These are unpaid design and planning roles. No application is needed. No products, sales, deliveries or appointments are available through these listings.</p>'
        if group == "Solar roof tiles":
            scope = f'<p>Help plan and review one shared open tile design. If the design is validated, independent local teams can make it themselves. There is no working prototype, product, installation service, or application process. <a href="{SOLAR_ROOF}">Read about the solar roof tile project on the web</a>.</p>'
        if group in PROJECT_GROUPS: scope = f'<p>{escape(PROJECT_GROUPS[group][1])}</p>'
        if group in NEW_RESEARCH: scope = f'<p>{escape(NEW_RESEARCH[group][1])}</p>'
        sections.append(f'<section class="volunteer-section" id="{sl(group)}"><h2>{escape(group)}</h2>{scope}<ul class="board">{"".join(items)}</ul></section>')
    h = head("/volunteer/", t, d, graph, styles=(VOLUNTEER_CSS,)) + header("/volunteer/") + f'''  <main id="main">
    <div class="shell page-head volunteer-head">
      <span class="mark"><a href="/volunteer/">all volunteer roles</a></span>
      <h1>Find community work in <em>Glimmer.</em></h1>
{getting_started(on_board=True, indent="      ")}
      <p class="lead">People anywhere in the world can join Glimmer. Pick work that interests you, find the matching community, and organize together. Every opportunity here is unpaid and optional.</p>
      {volunteer_switch("/volunteer/")}
      <p><a class="button secondary" href="#app-support">Help support and build the apps</a></p>
      <p>Some programs are still in planning. You can help design them now. Working on a planning task does not mean a facility, delivery shift or medical service is open. The health roles are advisory; no patient or animal care is offered through this board.</p>
      <p>Chip manufacturing, worldwide data centers and AI infrastructure are planned programs. These listings are for research, design and planning. No fabrication or data center shifts are available now. Please do not share confidential designs, proprietary documents or other nonpublic information.</p>
      <p>Pick a role for a practical first task and a learning path. Select <strong>Start in Glimmer</strong> to open its trade community in the Glimmer app. Need the app? <a href="{GLIMMER_DOWNLOAD}">Download Glimmer</a>. Find teammates or share what you’re building. No application, résumé, or approval is required. Teams organize themselves in Glimmer: upvote and follow people you trust to lead. The leaders with the most followers listen to their teams and use that direction to make decisions. They guide the work, not run the team. Want ideas based on your background? <a href="/careers/">Explore by career</a>.</p>
      <nav class="workstreams" aria-label="Volunteer workstreams"><p class="workstreams-label" aria-hidden="true">Jump to a workstream</p><ul class="tags">{toc}</ul></nav>
    </div>
    <div class="shell board-wrap volunteer-board" id="{BOARD_ID}">{app_support_section()}{trade_training_section()}{"".join(sections)}</div>
  </main>
''' + footer()
    write("volunteer/index.html", h)


def careers_page():
    t = f"Volunteer ideas by career · {NAME}"
    d = "Find volunteer ideas by career and start organizing with others in Project ATOM’s Glimmer communities."
    config = runpy.run_path(os.path.join(ROOT, "tools", "career-families.py"))
    families = config["FAMILIES"]
    source = json.load(open(os.path.join(ROOT, "tools", "career-titles.json")))
    by_group = {code: 0 for code, *_ in families}
    for code, title in source:
        by_group[code[:2]] += 1
    assert sum(by_group.values()) == 848
    directory = [[code, title, next((trade for pattern, trade in config["ROUTES"] if re.search(pattern, title, re.I)), ""),
                  config["ALIASES"].get(code, "")] for code, title in source]
    write("assets/career-directory.json", json.dumps({"careers": directory, "families": families}, ensure_ascii=False, separators=(",", ":")) + "\n")
    by_code = {family[0]: family for family in families}
    career_art = {}
    for code, title, override, _ in directory:
        career_art[code] = ART["art"](write, "career", code, ART["motif_for"](title, ART["FAMILIES"][code[:2]]))
        family, community, family_idea = by_code[code[:2]][1:]
        track = LEARNING["SPECIAL_CODES"].get(code) or override or LEARNING["FAMILY_TRACK"][code[:2]]
        title_description, task, occupation = LEARNING["OCCUPATIONS"].get(code, (
            f"Explore the {title.lower()} career in {family.lower()}. This starter path covers shared fundamentals, with a first exercise to connect them to this role.",
            f"Look up {title.lower()} in a public occupation profile. Pick one common task, describe its inputs and output in your own words, then sketch a paper or sample-data version you can do safely.",
            LEARNING["BLS"],
        ))
        learning_page(f"/careers/{code}/", title, title_description, track, "atom-" + (override or community),
                      task, f"/careers/families/{code[:2]}/", occupation=occupation, art_src=career_art[code])
    family_art = {}
    for code, family, _, idea in families:
        family_art[code] = ART["art"](write, "family", code, ART["FAMILIES"][code])
        path = f"/careers/families/{code}/"
        links = "".join(f'<li class="career-guide-card"><a href="/careers/{cid}/">{ART["image"](career_art[cid])}<span>{escape(title)}</span></a></li>' for cid,title,*_ in directory if cid.startswith(code + "-"))
        h = head(path, escape(family) + f" learning paths · {NAME}", escape(idea), None, noindex=True, styles=(VOLUNTEER_CSS,)) + header()
        write(path.strip("/") + "/index.html", h + f'''<main id="main" class="shell role-guide">
            <div class="page-head"><p><a href="/careers/">← All career families</a></p>
            {ART["image"](family_art[code], "guide")}<h1>{escape(family)}</h1><p class="lead">Choose a career to open its starter curriculum.</p></div>
            <ul class="career-list">{links}</ul>
          </main>''' + footer())
    cards = "\n".join(
        f'<li class="career-family">{ART["image"](family_art[code], "family")}<h3>{escape(name)}</h3><p>{escape(idea)}</p><div>'
        f'<button class="career-browse" type="button" data-career-browse="{code}" hidden>Browse {by_group[code]} titles<span class="visually-hidden"> in {escape(name)}</span></button>'
        f'<a href="/careers/families/{code}/">View learning paths<span class="visually-hidden"> in {escape(name)}</span></a>'
        f'<a href="glimmer://community/atom-{trade}">Open Glimmer community<span class="visually-hidden"> for {escape(name)}</span></a></div></li>'
        for code, name, trade, idea in families
    )
    opts = "".join(f'<option value="{code}">{escape(name)}</option>' for code, name, *_ in families)
    h = head("/careers/", t, d, [webpage("/careers/", t, d), crumbs("Volunteer ideas by career", "/careers/"), ORG],
             scripts=("careers.js?v=art-20261129",), styles=(VOLUNTEER_CSS,)) + header()
    h += f'''  <main id="main">
    <div class="shell page-head volunteer-head">
      <span class="mark">Worldwide volunteer community</span>
      <h1>Find a way to help <em>by career.</em></h1>
      <p class="lead">Explore {len(directory)} civilian career titles across {len(families)} families. Search for what you know or browse a field you want to learn. These are unpaid volunteer ideas, not openings, shifts, or commitments.</p>
      {volunteer_switch("/careers/")}
      <p>Open any title to read its starter curriculum here. When you’re ready, share what you’d like to contribute and organize the next step with others in Glimmer. <a href="{GLIMMER_DOWNLOAD}">Download Glimmer</a> if you don’t have it. No application or résumé is needed. <a href="/volunteer/">See the separate roster of {VOLUNTEER_COUNT} curated volunteer roles</a>.</p>
    </div>
    <section class="shell career-directory" aria-labelledby="career-title">
      <h2 id="career-title" tabindex="-1">Career directory</h2>
      <div class="career-filters" hidden>
        <div><label for="career-query">Search careers</label><input type="search" id="career-query" placeholder="Try electrician, teacher, or nurse"></div>
        <div><label for="career-family">Career family</label><select id="career-family"><option value="">All career families</option>{opts}</select></div>
        <button type="button" id="career-clear" class="button secondary">Clear filters</button>
      </div>
      <div class="career-results" hidden>
        <p id="career-status" role="status" aria-atomic="true"></p>
        <ul id="career-results" class="career-list"></ul>
        <button type="button" id="career-more" class="button secondary" hidden>Show more results</button>
      </div>
      <p class="career-fallback" hidden>Search is unavailable. The career family learning paths below still work.</p>
      <ul class="career-families">{cards}</ul>
    </section>
    <section class="shell career-note" aria-labelledby="career-scope">
      <h2 id="career-scope">A starting point, not a limit</h2>
      <p>Career names come from the <a href="https://www.bls.gov/soc/2018/major_groups.htm">U.S. Bureau of Labor Statistics’ 2018 Standard Occupational Classification</a>. It organizes the list; it does not limit where you can join or cover every title used worldwide. Don’t see yours? <a href="glimmer://community/atom-community">Start in the Glimmer Community group</a>.</p>
      <p>For licensed or safety-critical fields, stick to appropriate planning, general education and coordination. Do not do regulated or hazardous work unless you are independently qualified and authorized, with supervision where required. The directory does not authorize work or offer services.</p>
    </section>
  </main>
''' + footer()
    write("careers/index.html", h)




HONEYPOT = '''          <div class="hp" aria-hidden="true">
            <label for="website">Leave this empty</label>
            <input id="website" name="website" type="text" tabindex="-1" autocomplete="off">
          </div>'''






def faq():
    return [(f"What is {NAME}?", "Project ATOM’s worldwide board for unpaid volunteer work. All participation is optional."),
            ("How do I join?", 'Pick a role on the <a href="/volunteer/">volunteer roster</a> and open its Glimmer community. No application, résumé or approval is required.'),
            ("Where do I get Glimmer?", f'<a href="{GLIMMER_DOWNLOAD}">Download Glimmer</a> and check its current availability. Return to the role on Jobley and select <strong>Start in Glimmer</strong>.'),
            ("Is it free?", "Yes. Browsing the board and choosing a role are free."),
            ("Who posts listings?", "Only Project ATOM lists roles on this board."),
            ("Do you collect my details?", "Not when you choose a volunteer role. The separate board-moderator form is for managing access to the board only."),
            ("Where do I get help?", "Ask for help in the matching Glimmer community.")]


def help_page():
    t = f"Help · {NAME}"
    d = f"Answers about {NAME}: how to choose a volunteer role, get to Glimmer, and find support."
    qs = faq()
    fq = {"@type": "FAQPage", "@id": f"{SITE}/help/#faq", "url": f"{SITE}/help/",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}
    graph = [webpage("/help/", t, d), fq, crumbs("Help", "/help/"), APP, ORG]
    qa = "\n".join(f"          <h3>{q}</h3>\n          <p>{a}</p>" for q, a in qs)
    rules = "\n".join(f"            <li><strong>{a}</strong> {b}</li>" for a, b in RULES)
    h = head("/help/", t, d, graph) + header() + f'''  <main id="main">
    <div class="shell page-head">
      <span class="mark">help</span>
      <h1>{NAME} Help</h1>
      <p class="lead">{d}</p>
      <p class="guarantee"><strong>Our promise:</strong> {GUARANTEE}</p>
    </div>
    <div class="shell doc">
      <nav class="toc" aria-label="On this page">
        <strong>On this page</strong>
        <a href="#questions">Common questions</a>
        <a href="#rules">Volunteer listing guidelines</a>
        <a href="#contact">Get in touch</a>
      </nav>
      <div class="prose">
        <section id="questions">
          <h2>Common questions</h2>
{qa}
        </section>
        <section id="rules">
          <h2>Volunteer listing guidelines</h2>
          <p>These rules apply throughout the volunteer board.</p>
          <ul>
{rules}
          </ul>
          <p>We remove misleading or unsafe listings.</p>
        </section>
        <section id="contact">
          <h2>Get in touch</h2>
          <p>Ask for help in the matching Glimmer community.</p>
        </section>
      </div>
    </div>
  </main>
''' + footer()
    write("help/index.html", h)








def notfound():
    h = head("/404", f"Page not found · {NAME}", "", None, noindex=True) + header(body_class="missing-page") + f'''  <main id="main" class="hero missing-hero shell">
    <img src="/assets/site-icon.svg" width="66" height="66" alt="">
    <h1>Page <em>not found.</em></h1>
    <p class="lead">The page may have moved, or the link may have changed. You can still get back to the board or find help.</p>
    <div class="actions">
      <a class="button" href="/">{ICON_HOME}Back to Home</a>
      <a class="button secondary" href="/volunteer/">{ICON_SEARCH}Browse volunteer roles</a>
      <a class="button secondary" href="/help/">{ICON_HELP}Get Help</a>
    </div>
  </main>
''' + footer()
    write("404.html", h)
















if __name__ == "__main__":
    os.makedirs(OUTPUT, exist_ok=True)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUTPUT, "assets"), dirs_exist_ok=True)
    index()
    volunteer_page()
    careers_page()
    help_page()
    notfound()
    print("Built Jobley static source edition in dist/")
