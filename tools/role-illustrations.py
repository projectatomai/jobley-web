"""Original, deterministic title art for volunteer and career cards."""
from hashlib import sha256

# Simplified original line motifs. Drawing coordinates use a 48-unit square.
MOTIFS = {
    "laptop": "M9 9h30v22H9z M9 31 4 38h40l-5-7 M19 35h10 M14 14h20v12H14z",
    "desktop": "M4 8h29v22H4z M10 37h17m-8-7v7 M36 6h8v32h-8z M39 13h2m-2 18h2 M9 19l5-5m-5 5 5 5m5 0h8",
    "foldable": "M5 8l17 4v30L5 38z M26 12l17-4v30l-17 4z M24 13v27 M9 16l9 2m-9 6 9 2m12-8 9-2m-9 10 9-2",
    "hardware": "M5 12h24v26H5z M7 20h20m-17-4h2m3 0h2 M11 29a6 6 0 1 0 12 0 6 6 0 1 0-12 0 M34 20h9v16h-9z M31 28h3m3-4h3m-3 8h3",
    "accord": "M9 5h29v36H9z M16 13h15m-15 6h15m-15 6h10 M22 33l4 4 9-9 M5 11v32h27",
    "submersible": "M5 30l9-8h20l9 8-8 6H14z M17 22v-7h12l5 7 M21 15V8h7m-7 20h3m6 0h3 M5 41q5-4 10 0t10 0t10 0t8 0",
    "evidence": "M8 6h30v36H8z M15 15h16m-16 6h10 M14 32h6l3-7 4 11 3-4h3 M5 11v32h28",
    "plan": "M9 6h30v36H9z M16 16h15m-15 8h15m-15 8h9 M33 29l3 3 6-7",
    "community": "M6 10h24v18H17l-7 6v-6H6z M21 32v5h13l6 5v-5h3V20h-8 M12 17h12m-12 5h9",
    "code": "M17 12 6 24l11 12m14-24 11 12-11 12m-4-28-6 32",
    "data": "M7 8v32h34 M13 33l8-9 7 3 11-15 M34 12h5v6",
    "farm": "M24 43V24 M24 30C10 30 7 24 7 12c12 0 17 7 17 18Zm0 4c14 0 17-8 17-17-12 0-17 7-17 17Z",
    "truck": "M4 12h24v22H4z M28 20h9l7 8v6H28 M16 39a5 5 0 1 0-10 0 5 5 0 1 0 10 0m25 0a5 5 0 1 0-10 0 5 5 0 1 0 10 0",
    "food": "M7 22h34v14H7z M15 36v6h18v-6 M15 9c-4 4 4 5 0 9m9-13c-4 4 4 6 0 11m9-7c-4 4 4 5 0 9",
    "film": "M6 11h36v27H6z M6 18h36 M15 11l5 7m7-7 5 7m-12 5 10 5-10 5z",
    "chip": "M11 11h26v26H11z M17 17h14v14H17z M17 5v6m7-6v6m7-6v6m-14 26v6m7-6v6m7-6v6M5 17h6m-6 7h6m-6 7h6m26-14h6m-6 7h6m-6 7h6",
    "power": "M29 3 9 27h14l-5 18 21-25H25z",
    "solar": "M5 25 24 10l19 15M10 24v16h28V24 M16 27h16m-16 6h16m-11-9v15m7-15v15 M35 8v3m5 2 3-2",
    "energy": "M6 40h36m-31 0 8-24 8 24m-10-18h5m-7 8h9m4 10 6-18 6 18m-8-11h4",
    "health": "M17 7h14v10h10v14H31v10H17V31H7V17h10z",
    "motor": "M8 31l5-12h22l5 12v7H8z M11 31h26M13 38v5m22-5v5M17 34h2m10 0h2",
    "robot": "M11 16h26v21H11z M24 6v10m-3-9h6M16 26h2m12 0h2m-13 6h10M6 22v8m36-8v8",
    "rocket": "M15 32c3-16 8-23 24-25-2 16-9 21-25 24m11-1-3 10-8-5m4-11-10 3 5 8m-5 6-3 3m32-25-5-5",
    "tool": "M31 6l-7 7 3 8 8 3 7-7c2 10-5 15-14 14L15 43l-9-9 13-12C17 13 22 6 31 6Z",
    "book": "M5 11c8-3 15-2 19 3 4-5 11-6 19-3v27c-8-3-15-2-19 3-4-5-11-6-19-3z M24 14v27",
    "shield": "M24 5 41 11v13c0 8-6 15-17 20C13 39 7 32 7 24V11z M17 24l5 5 9-11",
    "craft": "M8 37 28 17l5 5-20 20H8z M29 15l4-4a4 4 0 0 1 6 6l-4 4z M10 12h10m-5-5v10m18 18h8m-4-4v8",
    "money": "M6 12h36v24H6z M30 24a6 6 0 1 1-12 0 6 6 0 1 1 12 0 M11 19h3m20 10h3",
    "music": "M20 34V12l20-5v22M20 17l20-5 M20 34a5 5 0 1 1-10 0 5 5 0 1 1 10 0m20-5a5 5 0 1 1-10 0 5 5 0 1 1 10 0",
    "cat-tree": "M6 41h36M15 40V22m17 18V13M10 22h18v5H10zM26 13h15v5H26z M12 13h12v7H12z M15 13l1-5 3 5m2 0 2-5 2 5",
    "scratch": "M10 37h28v6H10zM19 37V10h10v27M19 15l10 4m-10 1 10 4m-10 1 10 4m-10 1 10 4M24 10V6m3 0a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z",
    "collar": "M34 15c10 6 10 16 0 22s-22 4-28-2S2 20 10 15c5-3 12-4 18-2M10 24c-5 4-4 9 2 11m4-13 5-2m5-7h10v10H26z m10 5h8",
    "weave": "M8 8h32v32H8zM15 8v32m9-32v32m9-32v32M8 15h32M8 24h32M8 33h32",
    "animal": "M13 21c-5 0-6-9-2-10 4-1 7 10 2 10Zm9-3c-5 0-6-12-1-12 5 0 6 12 1 12Zm10 2c-5 0-5-11-1-11 5-1 6 11 1 11Zm9 5c-4 0-5-8-1-9 4-1 5 9 1 9Zm-17-3c6 0 14 10 14 16 0 7-9 3-14 3s-14 4-14-3c0-6 8-16 14-16Z",
}
PAL = [
    ("#182939", "#192126", "#e4ac68", "#82bdca"), ("#233336", "#1c2223", "#e2aa70", "#a2ccb0"),
    ("#312737", "#211e28", "#f3a882", "#c4a9df"), ("#283337", "#1a282b", "#ffd18c", "#81c8bd"),
    ("#392c2d", "#241e27", "#ffc69a", "#c3a8ce"), ("#2c3041", "#21232c", "#f2b274", "#a7bce5"),
]
FAMILIES = dict(zip("11 13 15 17 19 21 23 25 27 29 31 33 35 37 39 41 43 45 47 49 51 53".split(),
                   "plan money code tool data community shield book craft health health shield food farm community money plan farm tool tool chip truck".split()))
TRADES = dict(zip("leadership-operations community software ai-data farming delivery-driving kitchens-food film-tv-production chips-manufacturing data-centers-trades build-solar-roof-tiles civilian-nuclear-energy health-veterinary motors robotics-space design-media".split(),
                  "plan community code data farm truck food film chip chip solar energy health motor robot craft".split()))
TRADES.update({'baby-products': 'health', 'sell-your-home-by-owner': 'solar', 'online-banking-research': 'money', 'clean-waterways': 'energy', 'mosquito-control-research': 'shield'})
KEYWORDS = [
    ("solar photovoltaic roofing roof", "solar"), ("veterinary veterinarian animal", "animal"),
    ("rocket space astronaut orbital", "rocket"), ("design artist graphic editor animation", "craft"),
    ("film video television captions camera", "film"), ("music audio musician", "music"),
    ("finance payroll bookkeeping banker budget", "money"), ("law legal attorney licensing safety security police", "shield"),
    ("teacher education library librarian training professor", "book"), ("driver transit trucking dispatch transportation", "truck"),
    ("farmer farming grounds garden landscape forestry", "farm"), ("food kitchens cook chef meals waitress", "food"),
    ("dentist medical physician nursing nurse dental health pharmacy", "health"),
    ("software web programmer developer coding", "code"), ("data analytics mathematics statistical", "data"),
    ("robot robotics", "robot"), ("auto automobile motors vehicle mechanic automotive", "motor"),
    ("power electrical energy electrician", "power"), ("machine equipment repair manufacturing construction plumbing", "tool"),
]
def motif_for(title, fallback):
    words = set(title.lower().replace("-", " ").split())
    return next((m for terms,m in KEYWORDS if words.intersection(terms.split())), fallback)

OPEN_DESIGN_MOTIFS = {
    "build-cat-tree": "cat-tree", "build-scratching-post": "scratch", "build-dog-walking-gear": "collar",
    "build-pet-friendly-fabrics": "weave", "build-global-distribution": "truck",
}

def role_motif(title, trade):
    tag = trade.removeprefix("atom-")
    if tag == "build-global-distribution" and "software" in title.lower(): return "code"
    if tag in OPEN_DESIGN_MOTIFS: return OPEN_DESIGN_MOTIFS[tag]
    if tag in {"build-solar-roof-tiles", "civilian-nuclear-energy"}:
        return TRADES[tag]
    return motif_for(title, TRADES[tag])

def art(write, group, key, motif):
    digest = sha256((group + "/" + key).encode()).digest()
    base, shade, warm, cool = PAL[digest[0] % len(PAL)]
    drift = (digest[2] % 41) - 20
    elevation = 56 + digest[1] % 21
    accent = warm if digest[3] % 2 else cool
    dots = "".join(f'<circle cx="{12+v%190}" cy="{12+digest[i+8]%90}" r="{1+v%2}" fill="{cool}" opacity=".46"/>' for i,v in enumerate(digest[18:25]))
    drawing = MOTIFS[motif]
    src = f"/assets/role-art/{group}/{key}.svg"
    markup = f'''<svg xmlns="http://www.w3.org/2000/svg" width="224" height="112" viewBox="0 0 224 112">
<defs><linearGradient id="b" x2="1" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="{base}"/><stop offset="1" stop-color="{shade}"/></linearGradient></defs>
<rect width="224" height="112" fill="url(#b)"/><path d="M0 {elevation+17}Q56 {elevation-19} 112 {elevation}t112 {-20}" fill="none" stroke="{cool}" opacity=".22"/>
<circle cx="{112+drift}" cy="56" r="41" fill="none" stroke="{cool}" opacity=".19"/><circle cx="{112+drift}" cy="56" r="36" fill="{shade}" stroke="{cool}" stroke-opacity=".44"/>{dots}
<path d="{drawing}" transform="translate({88+drift} 32)" fill="none" stroke="{accent}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
    write(src[1:], markup)
    return src

def image(src, kind="thumb"):
    return f'<img class="role-art role-art-{kind}" src="{src}" width="224" height="112" alt="" loading="lazy" decoding="async">'
