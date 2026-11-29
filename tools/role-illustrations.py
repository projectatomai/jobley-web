"""Original, deterministic title art for volunteer and career cards."""
from hashlib import sha256

# Simplified original line motifs. Drawing coordinates use a 48-unit square.
MOTIFS = {
    "semi-route-study": "M5 17h23v15H5z M28 22h8l7 7v3H28 M10 32v4m24-4v4 M30 8h12m-4-3 4 3-4 3",
    "aircraft-study": "M22 4h4l2 15 15 9v4l-15-3-2 13h-4l-2-13-15 3v-4l15-9z M11 24v8m26-8v8",
    "home-maintainability": "M5 22 24 7l19 15M10 20v21h28V20 M18 40V25h12v15 m-9-7h5 m-3-3 3 3-3 3",
    "home-envelope": "M7 39h34 M13 39V21L24 12v25 m5 0V10L13 24 M35 37V8L8 29 m30-14 4 2m-4 5 4 2",
    "home-energy-storage": "M8 10h16l3 12H5z M16 10v12 M6 16h20 M12 22v6h12v7h6 M31 27h12v14H31z m4-7h4M35 31h4",
    "home-appliance-loads": "M8 6h17v36H8z M8 16h17m-13-5h2 M30 22h11v20H30z m2-15h7m1 8a4 4 0 1 1-8 0 4 4 0 1 1 8 0",
    "home-water-paths": "M7 9h20v6H13v13h-6zm6 18h14v-6h8v10H13 M38 30l-4 6a4 4 0 1 0 8 0z",
    "home-duct-handoff": "M6 6h36v36H6z M11 15h22v10h7 M14 19h15v11h11m-8 4 3 3 5-5M17 19v17h-6",
    "home-access": "M6 9h36v31H6z M17 9v10m0 11v10 M10 25h18m-6-5 6 5-6 5M36 20a5 5 0 1 0 0 10 5 5 0 1 0 0-10",
    "home-lifecycle": "M7 39V9m0 30h35 M12 32l6-5 6 2 7-12 10-4 M32 12l9 1-3 8 M14 36h3m6 0h3m6 0h3",
    "home-load-study": "M5 22 24 7l19 15M10 20v21h28V20 M16 28h8m0-5v10m7-5h4 M15 41v-7h17",
    "heat-pump-study": "M7 11h34v26H7z M11 17h7l4 14 5-14 4 14h6M15 41h18",
    "ventilation-study": "M5 30h17m-5-5 5 5-5 5M25 18h18m-5-5 5 5-5 5 M7 22V9h34v33H7v-7",
    "hvac-commissioning-study": "M9 7h30v34H9z M14 17l2 2 4-5m4 3h11M14 27l2 2 4-5m4 3h11M14 36h21",
    "battery-study": "M5 13h34v22H5z M39 20h4v8h-4 M12 24h6m-3-3v6m9-3h7",
    "motor-study": "M8 11h24v26H8z M32 20h9v8h-9 M13 29h14M13 18l4 7 3-6 3 6 4-7",
    "chassis-study": "M12 6v36m24-36v36M8 12h32M8 36h32M11 18h26v12H11z",
    "network-study": "M6 22h36M7 12h9v8H7z M31 12h9v8h-9z M19 28h10v9H19z M11 20v2m25-2v2m-12 0v6",
    "sensor-study": "M8 20h13v16H8z M21 24l7-4v16l-7-4 M31 19c5 4 5 11 0 15 M36 15c8 7 8 17 0 23",
    "fusion-study": "M6 11h8v8H6z M6 29h8v8H6z M33 18h9v12h-9z M14 15h5l7 9h7m-19 9h5l7-9",
    "map-study": "M6 12l12-4 12 4 12-4v28l-12 4-12-4-12 4z M18 8v28m12-24v28 M11 31l10-11 13 2",
    "planning-study": "M8 38h11l6-13 10-9 7-1 M8 38h10l7-5h11l6-7 M36 10l6 5-5 4",
    "validation-study": "M7 8h34v33H7z M7 17h34M19 17v24m12-24v24M7 28h34 M22 22l3 3 4-5",
    "interface-study": "M6 10h36v23H6z M16 39h16m-8-6v6 M24 16l7 12H17z M24 21v2",
    "production-study": "M5 33h38v6H5z M8 10h12v19H8z M24 16h15v13H24z M13 19h2m14 3h6",
    "defensive-study": "M24 6l15 6v10c0 10-7 16-15 20-8-4-15-10-15-20V12z M18 23h12v9H18z M21 23v-4a3 3 0 0 1 6 0v4",
    "autonomy-perception": "M5 31l4-11h20l4 11v6H5z M5 31h28 M9 37v4m20-4v4 M12 34h4m8 0h4 M11 14c5-5 11-5 16 0M7 10c7-7 17-7 24 0 M36 21h8v8h-8z M40 18v4m0 6v4",
    "nanoscale-grid": "M7 35h26m-25 0v5m6-5v3m6-3v5m6-5v3m6-3v5 M10 10h2m7 0h2m7 0h2 M10 17h2m7 0h2m7 0h2 M10 24h2m7 0h2m7 0h2 M39 10a6 6 0 1 1-8.5 8.5A6 6 0 0 1 39 10zm0 8 5 5",
    "quantum-circuit": "M4 15h10m10 0h8m8 0h4 M4 32h17m7 0h16 M14 9h10v12H14z M32 10h8v10h-8z M21 32h7m-3.5-3.5v7 M24.5 21v7.5",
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
