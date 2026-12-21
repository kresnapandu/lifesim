"""Build one lifesim timelapse frame: 8 dioramas (one per person) for a single year.

Flow:
  yearly reports (runs/<run>/reports/<year>/*.md)
    -> each person's situation (parse_report)
    -> one Sculta-Pipe script per person (build_room) -> sculta eval --scene -> glb
    -> frame_data.js (data + base64 glb), read by frame.html (three.js)

Usage:
  python video/build_frame.py --run run2 --year 2036
Then render frame.html?data=out/run2_2036/frame_data.js with a headless browser
(see video/render.ps1).
"""
import argparse, base64, json, math, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LIFESIM = ROOT.parent
GENDER = {"andi": "M", "dimas": "M", "fajar": "M", "hadi": "M",
          "bunga": "F", "citra": "F", "eka": "F", "gita": "F"}
ORDER = ["andi", "bunga", "citra", "dimas", "eka", "fajar", "gita", "hadi"]
MAJOR_SHORT = {
    "Computer Science": "Computer Science", "Medicine": "Medicine", "Accounting": "Accounting",
    "Civil Engineering": "Civil Eng.", "Law": "Law", "Business Management": "Business Mgmt",
    "Visual Communication Design (VCD)": "VCD", "Education (Teacher)": "Education",
}
# wall colours per person (back wall, left wall)
WALLS = {
    "andi": ("#bfd7f5", "#a9c7ee"), "bunga": ("#cfe8ef", "#bcdde6"), "citra": ("#ffe0b8", "#f9d0a2"),
    "dimas": ("#d4efc8", "#c2e4b4"), "eka": ("#ddd8cb", "#cfc9ba"), "fajar": ("#eef0cf", "#e1e5b9"),
    "gita": ("#f8d8cc", "#f2c6b6"), "hadi": ("#f3d6ad", "#ebc797"),
}


# ---------------------------------------------------------------- parsing
def num(s):
    return float(s.replace(",", ""))


def mn(amount, unit):
    return num(amount) * (1000 if unit == "bn" else 1)


def parse_report(path: Path, pid: str) -> dict:
    t = path.read_text(encoding="utf-8")
    g = lambda pat, default="": (m.group(1).strip() if (m := re.search(pat, t, re.M)) else default)
    title = re.search(r"^# Annual Report — (\w+) — (\w+) (\d{4}) \(age (\d+)\) — turn (\d+)/(\d+)", t, re.M)
    status = g(r"^- Status: \*\*(.+?)\*\*")
    living = g(r"^- Living in: (.+)$")
    pattern = g(r"^- Spending pattern: (.+)$")
    family = g(r"^- Family: (.+)$")
    major = g(r"^- Major: ([^;]+);")
    attr = dict((k.strip(), int(v)) for k, v in re.findall(r"([A-Za-z ]+?) (\d+)(?:,|$)", g(r"^- Attributes \(0–100\): (.+)$")))
    m = re.search(r"≈ (-?)Rp([\d\.,]+) (mn|bn) in 2027 rupiah", t)
    real = (-1 if m.group(1) else 1) * mn(m.group(2), m.group(3)) if m else 0.0
    m = re.search(r"^- \*\*Net worth: (-?)Rp([\d\.,]+) (mn|bn)", t, re.M)
    nominal = (-1 if m.group(1) else 1) * mn(m.group(2), m.group(3)) if m else 0.0
    if m and m.group(1) and real > 0:
        real = -real
    pinjol = re.search(r"online lender \(pinjol\) Rp([\d\.,]+) mn", t)

    spouse = re.search(r"married to (\w+)", family)
    partner = re.search(r"dating (\w+)", family)
    kids = [int(a) for a in re.findall(r"(\d+) yrs", family)]

    lv = living.lower()
    if "with parents" in lv:
        home = "parents"
    elif "budget boarding" in lv:
        home = "kos_budget"
    elif "boarding" in lv or "dorm" in lv:
        home = "kos"
    elif "own house" in lv:
        home = "house"
    elif "apartment" in lv:
        home = "apartment"
    else:
        home = "rented"
    st = status.lower()
    if "unemployed" in st or "job hunting" in st:
        work = "unemployed"
    elif "student" in st:
        work = "student"
    elif "doctor" in st or "koas" in st or "practitioner" in st:
        work = "doctor"
    elif "civil servant" in st or "pppk" in st:
        work = "civil"
    else:
        work = "private"
    return {
        "id": pid, "name": title.group(1), "year": int(title.group(3)), "age": int(title.group(4)),
        "turn": int(title.group(5)), "turn_total": int(title.group(6)),
        "gender": GENDER[pid], "major": MAJOR_SHORT.get(major, major), "status": status, "work": work,
        "living": living.split(";")[0], "home": home, "family": family,
        "city": city_of(living),
        "spouse": spouse.group(1) if spouse else None, "partner": partner.group(1) if partner else None,
        "divorced": bool(kids) and not spouse, "kids": kids,
        "motorbike": "transport motorbike" in pattern, "car": "transport car" in pattern,
        "stress": attr.get("stress", 0), "happiness": attr.get("happiness", 0),
        "wealth_real_mn": real, "wealth_nominal_mn": nominal,
        "pinjol": bool(pinjol and num(pinjol.group(1)) > 0),
    }


def city_of(living: str) -> str:
    t = living.lower()
    if "jakarta" in t:
        return "jakarta"
    if "rural" in t or "district" in t or "village" in t:
        return "rural"
    return "midsize"   # mid-sized city, Yogyakarta, hometown


# ---------------------------------------------------------------- sculta builder
def rgb(hexc):
    h = hexc.lstrip("#")
    return "(%.3f, %.3f, %.3f)" % tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".") if isinstance(v, float) else str(v)


class Scene:
    def __init__(self):
        self.lines, self.n, self.prefix = [], 0, "p"

    def add(self, expr, color, emissive=None, xf=""):
        self.n += 1
        name = "m_" + color.lstrip("#") + ("_e" if emissive else "")
        m = f'mat("{name}", color={rgb(color)}, roughness=0.85'
        if emissive:
            m += f", emissive={rgb(emissive)}, emissive_strength=1.0"
        m += ")"
        self.lines.append(f"{self.prefix}{self.n} = {expr}{xf} | {m}")

    # primitives (Z-up, metres). box/cyl sit on z0, sphere is centred
    def box(self, sx, sy, sz, x, y, z0, c, bevel=0.0, em=None, xf=""):
        e = f"box({f(sx)}, {f(sy)}, {f(sz)}, at=({f(x)}, {f(y)}, 0), z0={f(z0)})"
        if bevel:
            e += f" | bevel(vertical, {f(bevel)}, segs=2)"
        self.add(e, c, em, xf)

    def cyl(self, r, h, x, y, z0, c, segs=24, em=None, xf=""):
        self.add(f"cyl({f(r)}, {f(h)}, segs={segs}, at=({f(x)}, {f(y)}, 0), z0={f(z0)})", c, em, xf)

    def sph(self, r, x, y, z, c, segs=20, em=None, xf=""):
        self.add(f"sphere({f(r)}, segs={segs}, at=({f(x)}, {f(y)}, {f(z)}))", c, em, xf)

    def script(self):
        return "\n".join(self.lines) + "\n"


def tf(s=1.0, rz=0.0, x=0.0, y=0.0, z=0.0, rx=0.0):
    out = ""
    if s != 1.0:
        out += f" | scale({f(s)}, {f(s)}, {f(s)})"
    if rx:
        out += f" | rot({f(rx)}, 0, 0)"
    if rz:
        out += f" | rot(0, 0, {f(rz)})"
    out += f" | move({f(x)}, {f(y)}, {f(z)})"
    return out


SKIN = ["#f1c27d", "#e0ac69", "#d29b62"]
HAIR = "#2b2118"


def person(S, x, y, z, shirt, pants, female, s=1.0, rz=45.0, skin=SKIN[0], bag=None):
    """Chibi character, built at the origin facing -y, then turned toward the camera."""
    X = tf(s, rz, x, y, z)
    for sx in (-0.08, 0.08):
        S.cyl(0.065, 0.28, sx, 0, 0, pants, segs=12, xf=X)
    S.add("cyl(0.17, 0.36, segs=24, at=(0, 0, 0), z0=0.26) | scale(1, 0.78, 1)", shirt, xf=X)
    for sx in (-0.215, 0.215):
        S.cyl(0.05, 0.3, sx, 0, 0.3, shirt, segs=12, xf=X)
    S.sph(0.25, 0, 0, 0.86, skin, segs=28, xf=X)
    S.add("sphere(0.265, segs=28) | scale(1, 1, 0.85) | move(0, 0.035, 0.93)", HAIR, xf=X)
    if female:
        S.add("box(0.42, 0.1, 0.4, at=(0, 0.17, 0), z0=0.55) | bevel(vertical, 0.04, segs=2)", HAIR, xf=X)
    for sx in (-0.085, 0.085):
        S.sph(0.035, sx, -0.232, 0.86, "#1b1b1b", segs=10, xf=X)
    S.sph(0.03, 0, -0.245, 0.79, "#e5989b", segs=8, xf=X)
    if bag:
        S.box(0.22, 0.08, 0.18, 0.3, -0.02, 0.22, bag, xf=X)


def baby(S, x, y, z):
    S.add(f"box(0.18, 0.32, 0.12, at=({f(x)}, {f(y + 0.05)}, 0), z0={f(z)}) | bevel(vertical, 0.05, segs=2)", "#ffcad4")
    S.sph(0.11, x, y - 0.17, z + 0.1, SKIN[0], segs=16)
    S.sph(0.115, x, y - 0.14, z + 0.14, HAIR, segs=12)


def heart(S, x, y, z, size=0.012):
    pts = []
    for i in range(36):
        t = 2 * math.pi * i / 36
        pts.append((16 * math.sin(t) ** 3 * size, (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) * size))
    poly = ", ".join(f"({f(a)}, {f(b)})" for a, b in pts)
    S.add(f"extrude2d([{poly}], -0.03, 0.03)", "#ff4d6d", emissive="#ff4d6d", xf=tf(1, 45, x, y, z, rx=90))


def coins(S, wealth_jt, x, y, z0):
    """Stack of gold coins: 1 coin = Rp10 mn real, at most 10 coins per column."""
    n = max(1, round(wealth_jt / 10))
    cols = math.ceil(n / 10)
    items = []
    for c in range(cols):
        cx = x + (c % 3) * 0.27 - 0.27
        cy = y + (c // 3) * 0.27
        for k in range(min(10, n - c * 10)):
            items.append(f"cyl(0.11, 0.032, segs=20, at=({f(cx)}, {f(cy)}, 0), z0={f(z0 + k * 0.036)})")
    S.add("union([" + ", ".join(items) + "])", "#f6bd16")


def motorbike(S, x, y, z0, color="#e63946"):
    X = tf(0.85, 0, x, y, z0)
    for wx in (-0.42, 0.42):
        S.add(f"torus(0.2, 0.065, segs=24, rings=10) | rot(90, 0, 0) | move({wx}, 0, 0.2)", "#222222", xf=X)
    S.box(0.7, 0.16, 0.22, 0, 0, 0.26, color, bevel=0.05, xf=X)
    S.box(0.42, 0.2, 0.08, -0.1, 0, 0.5, "#1b1b1b", bevel=0.04, xf=X)
    S.cyl(0.025, 0.42, 0.36, 0, 0.3, "#555555", segs=8, xf=X)
    S.box(0.06, 0.46, 0.04, 0.36, 0, 0.72, "#555555", xf=X)


SQ2 = math.sqrt(2)


def sb(s, b):
    """Iso-screen coords -> world. s = left/right on screen, b = larger means further behind the room."""
    return (s - b) / SQ2, (s + b) / SQ2


def city(S, kind, pid):
    """City backdrop as a skyline silhouette behind the diorama.

    An orthographic camera has no horizon, so one is built: a wide 'ground wall' behind the room
    whose top sits exactly at screen height VH. Buildings stand behind it (their bases far below,
    hidden by the ground wall), so from the camera they read as a skyline.
    v = height on screen (world units): v = 0.866*z + 0.5*b.
    """
    import random
    R = random.Random("kota-" + pid)  # seed string kept so skylines stay the same
    VH, ZB = 0.0, -14.0
    zv = lambda v, b: (v - 0.5 * b) / 0.866
    rot45 = "| rot(0, 0, 45)"

    def slab(s, b, w, d, v_top, c, z_bottom=ZB):
        x, y = sb(s, b)
        top = zv(v_top, b)
        S.add(f"box({f(w)}, {f(d)}, {f(top - z_bottom)}, z0={f(z_bottom)}) {rot45} | move({f(x)}, {f(y)}, 0)", c)
        return x, y, top

    ground = {"jakarta": "#cfc9bd", "midsize": "#c6d3b3", "rural": "#afd196"}[kind]
    slab(0, 8.0, 30, 0.3, VH, ground)                       # horizon line

    def tower(s, b, w, v_top, c, style):
        x, y, top = slab(s, b, w, w, v_top, c)
        if style == "crown":
            S.add(f"box({f(w * 0.55)}, {f(w * 0.55)}, 0.35, z0={f(top)}) {rot45} | move({f(x)}, {f(y)}, 0)", c)
        elif style == "stripes":
            z, k = top - 0.3, 0
            while z > zv(VH, b) and k < 12:
                S.add(f"box({f(w + 0.03)}, {f(w + 0.03)}, 0.07, z0={f(z)}) {rot45} | move({f(x)}, {f(y)}, 0)", "#a8bfd2")
                z -= 0.42; k += 1
        elif style == "antenna":
            S.cyl(0.025, 0.8, x, y, top, "#9aa5b1", segs=6)

    def house(s, b, w, c):
        x, y = sb(s, b)
        base = zv(VH, b)
        S.add(f"box({f(w)}, {f(w)}, {f(w * 0.6)}, z0={f(base)}) {rot45} | move({f(x)}, {f(y)}, 0)", c)
        S.add(f"cone({f(w * 0.8)}, 0.01, {f(w * 0.5)}, segs=4) | move({f(x)}, {f(y)}, {f(base + w * 0.6)})", "#c8553d")

    def tree(s, b, k=1.0):
        x, y = sb(s, b)
        base = zv(VH, b)
        S.cyl(0.05 * k, 0.45 * k, x, y, base, "#8d6e63", segs=6)
        S.sph(0.3 * k, x, y, base + 0.6 * k, "#7fae72", segs=10)

    def mountain(s, b, r, v_top, c):
        x, y = sb(s, b)
        base, top = zv(VH - 0.6, b), zv(v_top, b)
        S.add(f"cone({f(r)}, {f(r * 0.06)}, {f(top - base)}, segs=11) | move({f(x)}, {f(y)}, {f(base)})", c)

    if kind == "jakarta":
        pal = ["#c3ced8", "#b3c0cc", "#d5dbe2", "#bfc6d1", "#cbc4b8", "#aebccb"]
        s = -7.2
        while s < 7.5:
            w = R.uniform(0.6, 1.0)
            tower(s, R.uniform(9.0, 12.0), w, R.uniform(1.0, 3.4), R.choice(pal),
                  R.choice(["crown", "stripes", "stripes", "antenna", None]))
            s += w * 0.85 + R.uniform(0.0, 0.35)
        # Monas
        mx, my = sb(-4.6, 8.6)
        base = zv(VH, 8.6)
        S.add(f"box(1.2, 1.2, 0.3, z0={f(base)}) {rot45} | move({f(mx)}, {f(my)}, 0)", "#ece6d6")
        S.add(f"cone(0.17, 0.1, {f(zv(2.7, 8.6) - base - 0.3)}, segs=4) | move({f(mx)}, {f(my)}, {f(base + 0.3)})", "#f3efe4")
        S.sph(0.17, mx, my, zv(2.85, 8.6), "#e9c46a", segs=12)
    elif kind == "midsize":
        mountain(-3.0, 16.0, 6.0, 2.4, "#a7c0a2")
        mountain(4.5, 17.0, 5.0, 1.7, "#b9cdb4")
        pal = ["#efe0c8", "#e8d3c0", "#d9e4ea", "#f2e6d8", "#dcd2c4"]
        s = -7.2
        while s < 7.5:
            w = R.uniform(0.7, 1.15)
            if not (3.6 < s < 5.6):
                tower(s, R.uniform(9.0, 11.0), w, R.uniform(0.35, 1.3), R.choice(pal), R.choice([None, "crown", None]))
            s += w * 0.9 + R.uniform(0.05, 0.4)
        # mosque + minaret
        qx, qy, qtop = slab(4.6, 9.2, 1.4, 1.4, 0.75, "#f4f1ea")
        S.add(f"sphere(0.6, segs=20) | scale(1, 1, 0.9) | move({f(qx)}, {f(qy)}, {f(qtop)})", "#5fa77a")
        nx, ny, ntop = slab(5.7, 9.4, 0.24, 0.24, 2.0, "#f4f1ea")
        S.add(f"cone(0.17, 0.01, 0.45, segs=10) | move({f(nx)}, {f(ny)}, {f(ntop)})", "#5fa77a")
        for s in (-6.3, -2.9, 2.6, 6.6):
            tree(s, 8.5)
    else:  # rural district
        mountain(-2.0, 15.0, 6.5, 2.6, "#9dbd96")
        mountain(5.0, 16.0, 5.0, 1.8, "#b0caa9")
        for i in range(7):
            house(-6.8 + i * 2.2 + R.uniform(-0.3, 0.3), R.uniform(8.6, 9.6), 0.75, "#f1e3cc")
        for i in range(11):
            tree(-7.5 + i * 1.5 + R.uniform(-0.3, 0.3), R.uniform(8.4, 10.0), R.uniform(0.8, 1.25))


def build_room(p: dict) -> str:
    S = Scene()
    pid = p["id"]
    S.prefix = "bg"          # city backdrop: no shadows (see frame.html)
    city(S, p["city"], pid)
    S.prefix = "p"
    small = p["home"] in ("kos", "kos_budget")
    W = D = 3.0 if small else 4.0
    H, T, FL = 2.4, 0.14, 0.05
    hw, hd = W / 2, D / 2
    wb, wl = WALLS[pid]
    married = bool(p["spouse"])

    # ---- diorama base + yard
    if p["home"] in ("house", "parents"):
        lot, lotc, soil = 0.7, "#9fd27b", "#8d6e63"
    elif p["home"] == "rented":
        lot, lotc, soil = 0.45, "#b9d98f", "#8d6e63"
    else:
        lot, lotc, soil = 0.3, "#c9c4b8", "#8a8478"
    LW, LD = W + lot, D + lot
    lx, ly = lot / 2, -lot / 2  # yard sticks out to the front and right
    S.box(LW, LD, 0.18, lx - 0.0, ly, -0.18, lotc)
    S.box(LW, LD, 0.32, lx, ly, -0.5, soil)

    floor = {"house": "#efe4d2", "parents": "#b07d4f", "rented": "#d9c6a5",
             "kos": "#f1eee8", "kos_budget": "#b9b6ae", "apartment": "#e6e1da"}[p["home"]]
    S.box(W, D, FL, 0, 0, 0, floor)
    # back wall (y+) and left wall (x-)
    S.box(W + T, T, H, -T / 2, hd + T / 2, 0, wb)
    S.box(T, D, H, -hw - T / 2, 0, 0, wl)
    S.box(W + T, T + 0.02, 0.08, -T / 2, hd + T / 2, 0, "#ffffff")       # skirting
    # window in the back wall
    winw = 0.6 if p["home"] == "kos_budget" else 1.0
    wx = 0.15 if small else -0.1
    S.box(winw + 0.12, 0.05, 0.86, wx, hd - 0.02, 1.15, "#ffffff")
    S.box(winw, 0.06, 0.74, wx, hd - 0.03, 1.21, "#bfe6ff", em="#6fb7e8")
    if p["home"] == "parents":   # parents' house: paintings and family photos
        for i, c in enumerate(["#c9a227", "#9c6644", "#c9a227"]):
            S.box(0.36, 0.04, 0.3, -1.4 + i * 0.45, hd - 0.02, 1.55 + (i % 2) * 0.12, c)
            S.box(0.28, 0.05, 0.22, -1.4 + i * 0.45, hd - 0.03, 1.59 + (i % 2) * 0.12, "#f2e8cf")

    # ---- bed (back left)
    bed_w = 1.5 if married else 0.95
    bx, by = -hw + bed_w / 2 + 0.05, hd - 1.05
    if p["home"] == "kos_budget":
        S.box(bed_w, 1.9, 0.14, bx, by, FL, "#e9ecef", bevel=0.05)
        S.box(bed_w * 0.9, 1.0, 0.05, bx, by - 0.4, FL + 0.14, "#8d99ae")
        S.box(0.55, 0.32, 0.1, bx, by + 0.72, FL + 0.14, "#ffffff", bevel=0.04)
    else:
        frame = "#7f5539" if p["home"] != "parents" else "#5e3b23"
        S.box(bed_w + 0.08, 2.0, 0.32, bx, by, FL, frame, bevel=0.04)
        S.box(bed_w + 0.08, 0.1, 0.75, bx, by + 1.0, FL, frame)
        S.box(bed_w, 1.9, 0.14, bx, by, FL + 0.32, "#ffffff", bevel=0.05)
        blanket = {"andi": "#4361ee", "bunga": "#ff8fab", "citra": "#f4a261", "dimas": "#2a9d8f",
                   "eka": "#8d99ae", "fajar": "#e76f51", "gita": "#9b5de5", "hadi": "#6a994e"}[pid]
        S.box(bed_w + 0.02, 1.15, 0.06, bx, by - 0.38, FL + 0.46, blanket)
        for k in range(2 if married else 1):
            px = bx + (k - (0.5 if married else 0)) * (bed_w / 2 if married else 0)
            S.box(0.5, 0.3, 0.1, px, by + 0.72, FL + 0.46, "#ffffff", bevel=0.04)

    # ---- desk (back right) + major props
    dx, dy = (hw - 0.75, hd - 0.42)
    major, work = p["major"], p["work"]
    wood = "#a47148"

    def desk(w=1.2, h=0.72, c=wood):
        S.box(w, 0.6, 0.05, dx, dy, h, c)
        for ox in (-w / 2 + 0.05, w / 2 - 0.05):
            for oy in (-0.25, 0.25):
                S.box(0.05, 0.05, h, dx + ox, dy + oy, FL, c)
        # chair
        S.box(0.42, 0.42, 0.05, dx, dy - 0.6, 0.42, "#495057")
        S.box(0.42, 0.05, 0.42, dx, dy - 0.82, 0.47, "#495057")
        S.cyl(0.03, 0.4, dx, dy - 0.6, FL, "#343a40", segs=8)

    top = 0.77
    if work == "unemployed":
        desk()
        S.box(0.4, 0.28, 0.02, dx, dy, top, "#adb5bd")
        S.add(f"box(0.4, 0.02, 0.26, z0=0) | rot(-12, 0, 0) | move({f(dx)}, {f(dy + 0.14)}, {top})", "#dee2e6", emissive="#9bd1f0")
        for i in range(6):  # crumpled job applications
            S.sph(0.06, dx - 0.6 + (i * 0.37) % 0.9, dy - 1.0 + (i * 0.23) % 0.5, FL + 0.06, "#f8f9fa", segs=10)
        S.box(0.55, 0.4, 0.012, -0.2, -0.9, FL, "#e9ecef")   # job-ads newspaper on the floor
        for k in range(4):
            S.box(0.45, 0.04, 0.014, -0.2, -0.78 - k * 0.08, FL, "#6c757d")
    elif major == "Computer Science":
        desk(1.3)
        for ox in (-0.3, 0.3):
            S.box(0.5, 0.04, 0.32, dx + ox, dy + 0.12, top + 0.12, "#212529")
            S.box(0.46, 0.05, 0.28, dx + ox, dy + 0.11, top + 0.14, "#4cc9f0", em="#4cc9f0")
            S.box(0.05, 0.05, 0.12, dx + ox, dy + 0.15, top, "#212529")
        S.box(0.2, 0.42, 0.45, dx + 0.75, dy, FL, "#343a40")
        S.box(0.02, 0.3, 0.04, dx + 0.64, dy - 0.05, FL + 0.32, "#00f5d4", em="#00f5d4")
    elif major == "VCD":
        desk(1.3, c="#f8f9fa")
        S.box(0.8, 0.04, 0.48, dx, dy + 0.12, top + 0.12, "#212529")
        S.box(0.76, 0.05, 0.44, dx, dy + 0.11, top + 0.14, "#ff99c8", em="#f15bb5")
        S.box(0.05, 0.05, 0.12, dx, dy + 0.15, top, "#212529")
        S.box(0.4, 0.28, 0.02, dx - 0.2, dy - 0.15, top, "#212529")
        for i, c in enumerate(["#ff595e", "#ffca3a", "#1982c4", "#8ac926"]):  # colourful posters
            S.box(0.4, 0.04, 0.55, -hw + 0.5 + i * 0.55 + (0.6 if i > 1 else 0), hd - 0.02, 1.25 + (i % 2) * 0.2, c)
    elif major == "Civil Eng.":
        S.add(f"box(1.1, 0.7, 0.04, z0=0) | rot(18, 0, 0) | move({f(dx)}, {f(dy)}, 0.78)", "#f8f9fa")
        S.add(f"box(1.0, 0.6, 0.012, z0=0.04) | rot(18, 0, 0) | move({f(dx)}, {f(dy)}, 0.78)", "#3a86ff")
        for ox in (-0.48, 0.48):
            S.box(0.05, 0.05, 0.78, dx + ox, dy, FL, "#6c757d")
        for i in range(3):
            S.add(f"cyl(0.04, 0.7, segs=12, axis=x, at=({f(dx)}, {f(dy - 0.45 - i * 0.09)}, {f(FL + 0.04)}))", "#a2d2ff")
        S.add(f"sphere(0.16, segs=20) | scale(1, 1, 0.75) | move({f(dx - 0.85)}, {f(dy - 0.05)}, {f(FL + 0.02)})", "#ffbe0b")
        S.cyl(0.21, 0.025, dx - 0.85, dy - 0.05, FL, "#ffbe0b")
    elif major == "Law":
        S.box(0.5, 0.4, 0.45, dx + 0.2, dy, FL, wood)
        S.cyl(0.08, 0.03, dx + 0.2, dy, FL + 0.45, "#c9a227")
        S.cyl(0.015, 0.45, dx + 0.2, dy, FL + 0.48, "#c9a227", segs=8)
        S.box(0.5, 0.02, 0.02, dx + 0.2, dy, FL + 0.9, "#c9a227")
        for ox in (-0.24, 0.24):
            S.cyl(0.09, 0.015, dx + 0.2 + ox, dy, FL + 0.7, "#c9a227")
        for i, c in enumerate(["#9d0208", "#1d3557", "#6a040f", "#283618", "#9d0208"]):  # stack of law books
            S.box(0.42, 0.3, 0.09, dx - 0.5, dy - 0.05, FL + i * 0.09, c)
    elif major == "Accounting":
        desk()
        S.box(0.16, 0.22, 0.03, dx - 0.3, dy - 0.05, top, "#343a40")
        S.box(0.12, 0.08, 0.012, dx - 0.3, dy + 0.02, top + 0.03, "#90e0ef", em="#90e0ef")
        S.box(0.4, 0.3, 0.02, dx + 0.15, dy - 0.05, top, "#ffffff")
        S.box(0.9, 0.3, 0.04, dx, hd - 0.17, 1.45, wood)
        for i, c in enumerate(["#e63946", "#457b9d", "#2a9d8f", "#f4a261", "#e63946", "#457b9d"]):
            S.box(0.1, 0.24, 0.32, dx - 0.35 + i * 0.13, hd - 0.17, 1.49, c)
    elif major == "Medicine":
        desk(1.0)
        for i, c in enumerate(["#2a9d8f", "#e9c46a", "#264653"]):
            S.box(0.3, 0.22, 0.07, dx - 0.2, dy, top + i * 0.07, c)
        S.box(0.5, 0.04, 0.5, dx + 0.05, hd - 0.02, 1.35, "#ffffff")   # red-cross poster
        S.box(0.3, 0.05, 0.09, dx + 0.05, hd - 0.03, 1.555, "#e63946")
        S.box(0.09, 0.05, 0.3, dx + 0.05, hd - 0.03, 1.45, "#e63946")
    elif major == "Education":
        S.box(0.06, 1.5, 0.9, -hw + 0.02, -0.35, 1.05, "#8d6e63")       # blackboard on the left wall
        S.box(0.07, 1.4, 0.8, -hw + 0.03, -0.35, 1.1, "#2d6a4f")
        for k in range(3):
            S.box(0.075, 0.9 - k * 0.2, 0.02, -hw + 0.04, -0.45, 1.65 - k * 0.15, "#f8f9fa")
        desk(1.0)
        for i in range(4):
            S.box(0.3, 0.22, 0.04, dx - 0.15, dy, top + i * 0.04, "#f8f9fa" if i % 2 else "#e9ecef")
    else:  # Business Management
        desk()
        S.box(0.4, 0.28, 0.02, dx, dy, top, "#adb5bd")
        S.add(f"box(0.4, 0.02, 0.26, z0=0) | rot(-12, 0, 0) | move({f(dx)}, {f(dy + 0.14)}, {top})", "#dee2e6", emissive="#9bd1f0")
        S.box(0.6, 0.04, 0.45, dx, hd - 0.02, 1.4, "#ffffff")
        for i, hgt in enumerate([0.12, 0.2, 0.28, 0.36]):
            S.box(0.08, 0.05, hgt, dx - 0.18 + i * 0.12, hd - 0.03, 1.45, "#2a9d8f")

    # ---- front-left slot: crib / sofa / wardrobe / fan
    sx, sy = -hw + 0.45, -hd + 0.95 if not small else -hd + 0.75
    babies = [a for a in p["kids"] if a < 2]
    kids = [a for a in p["kids"] if a >= 2]
    if babies:
        cx, cy = -hw + 0.45, -0.35
        S.box(0.6, 0.95, 0.3, cx, cy, FL + 0.12, "#f8f9fa")
        for ox in (-0.28, 0.28):
            for oy in (-0.45, 0.45):
                S.box(0.04, 0.04, 0.7, cx + ox, cy + oy, FL, "#ffffff")
        S.box(0.04, 0.95, 0.04, cx - 0.28, cy, FL + 0.66, "#ffffff")
        S.box(0.04, 0.95, 0.04, cx + 0.28, cy, FL + 0.66, "#ffffff")
        for i in range(6):
            S.box(0.02, 0.02, 0.24, cx + 0.28, cy - 0.38 + i * 0.15, FL + 0.42, "#ffffff")
        baby(S, cx, cy, FL + 0.42)
    elif p["home"] in ("house", "parents", "rented"):
        sofa = "#bc6c25" if p["home"] == "parents" else "#6d6875"
        cx, cy = -hw + 0.4, -0.55
        S.box(0.65, 1.4, 0.38, cx, cy, FL, sofa, bevel=0.06)
        S.box(0.2, 1.4, 0.45, cx - 0.22, cy, FL + 0.38, sofa, bevel=0.06)
        for oy in (-0.62, 0.62):
            S.box(0.65, 0.16, 0.25, cx, cy + oy, FL + 0.38, sofa, bevel=0.05)
        S.box(0.18, 0.3, 0.28, cx - 0.05, cy + 0.3, FL + 0.38, "#ffd166", bevel=0.05)
    elif p["home"] == "kos":
        S.box(0.55, 0.8, 1.7, -hw + 0.3, -hd + 0.6, FL, "#f8f9fa", bevel=0.04)    # wardrobe
        S.box(0.9, 0.22, 0.28, 0.2, hd - 0.12, 1.95, "#ffffff", bevel=0.05)          # AC
        S.box(0.7, 0.02, 0.03, 0.2, hd - 0.24, 1.98, "#adb5bd")
    if p["home"] == "kos_budget":
        fx, fy = hw - 0.4, hd - 0.4
        S.cyl(0.14, 0.03, fx, fy, FL, "#6c757d")
        S.cyl(0.02, 0.9, fx, fy, FL, "#6c757d", segs=8)
        S.add(f"cyl(0.2, 0.08, segs=24) | rot(90, 0, 0) | rot(0, 0, 45) | move({f(fx)}, {f(fy)}, {f(FL + 1.0)})", "#3a86ff")
        S.cyl(0.008, 0.45, 0, 0, H - 0.45, "#333333", segs=6)      # light bulb
        S.sph(0.07, 0, 0, H - 0.5, "#fff3b0", em="#ffd60a")
        S.add(f"cyl(0.008, {f(W - 0.2)}, segs=6, axis=x, at=({f(-0.1)}, {f(hd - 0.6)}, 1.95))", "#6c757d")  # clothesline
        for i, c in enumerate(["#ef476f", "#118ab2", "#06d6a0"]):
            S.box(0.3, 0.03, 0.38, -0.9 + i * 0.5, hd - 0.6, 1.56, c)

    # ---- plant, rug
    if not small:
        S.cyl(0.95, 0.015, 0.45, -0.35, FL, {"parents": "#9b2226"}.get(p["home"], "#e9c46a"), segs=40)
        S.cyl(0.18, 0.32, hw - 0.3, hd - 1.25, FL, "#bc6c25", segs=16)
        S.sph(0.3, hw - 0.3, hd - 1.25, FL + 0.55, "#52b788", segs=16)
    if p["home"] == "rented":   # moving boxes: a rented home
        for i, (ox, oz) in enumerate([(0, 0), (0.42, 0), (0.2, 0.36)]):
            S.box(0.4, 0.35, 0.36, hw - 0.5 + ox - 0.2, -hd + 1.6, FL + oz, "#c8a27a")

    # ---- the people
    uniform = {"civil": ("#c2a878", "#5b4636"), "doctor": ("#f8f9fa", "#4a6fa5"),
               "unemployed": ("#90be6d", "#577590"), "student": ("#ffd166", "#264653")}
    if work in uniform:
        shirt, pants = uniform[work]
    elif major == "Law":
        shirt, pants = "#2b2d42", "#2b2d42"
    elif major == "VCD":
        shirt, pants = "#ff8fab", "#264653"
    else:
        shirt, pants = "#4361ee", "#2b2d42"
    female = p["gender"] == "F"
    ppx, ppy = (0.35, -0.25) if not small else (0.35, -0.3)
    person(S, ppx, ppy, FL, shirt, pants, female, s=1.25, bag="#7f5539" if major == "Law" else None)
    other_f = not female
    if married:
        person(S, ppx + 0.75, ppy + 0.55, FL, "#2a9d8f" if other_f else "#457b9d", "#3d405b", other_f, s=1.22, skin=SKIN[1])
    elif p["partner"]:
        person(S, ppx + 0.7, ppy + 0.5, FL, "#f4a261" if other_f else "#577590", "#3d405b", other_f, s=1.2, skin=SKIN[1])
        heart(S, ppx + 0.4, ppy + 0.2, 1.95)
    for i, a in enumerate(kids):
        kx, ky = ppx - 0.55 - i * 0.4, ppy - 0.6
        person(S, kx, ky, FL, "#ffbe0b", "#3a86ff", i % 2 == 1, s=0.55 + min(a, 12) * 0.04, skin=SKIN[0])
        for k, c in enumerate(["#ef476f", "#118ab2", "#06d6a0"]):   # toy blocks
            S.box(0.12, 0.12, 0.12, kx + 0.3 + k * 0.14, ky - 0.15, FL + (0.12 if k == 1 else 0), c)
    if p["stress"] >= 60:   # stress cloud
        for i, (ox, oz, r) in enumerate([(0, 0, 0.2), (0.22, 0.03, 0.16), (-0.2, 0.02, 0.15)]):
            S.sph(r, ppx + ox, ppy, 2.15 + oz, "#6c757d", segs=16)

    # ---- vehicle in the front yard
    if (p["motorbike"] or p["car"]) and lot >= 0.45:
        motorbike(S, 0.6, -hd - lot / 2 - 0.02, 0)
    # ---- fence along the front of the yard (own house)
    if p["home"] == "house":
        posts = [f"box(0.06, 0.06, 0.3, at=({f(-hw + 0.1 + i * 0.4)}, {f(-hd - lot + 0.05)}, 0), z0=0)" for i in range(int((W + lot) / 0.4))]
        S.add("union([" + ", ".join(posts) + "])", "#ffffff")
        S.box(W + lot - 0.1, 0.04, 0.04, lx, -hd - lot + 0.05, 0.22, "#ffffff")

    # ---- wealth: gold coin stack at the front
    coins(S, p["wealth_real_mn"], (-hw + 0.55) if not small else (-hw + 0.45), -hd + 0.4 if not small else -hd + 0.35, FL)
    return S.script()


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default="run2")
    ap.add_argument("--year", type=int, default=2036)
    ap.add_argument("--out", default=str(ROOT / "out"))
    a = ap.parse_args()
    rep = LIFESIM / "runs" / a.run / "reports" / str(a.year)
    out = Path(a.out) / f"{a.run}_{a.year}"
    (out / "sculta").mkdir(parents=True, exist_ok=True)
    people = [parse_report(rep / f"{pid}.md", pid) for pid in ORDER]
    for p in people:   # ties share a rank (e.g. everyone starts with the same Rp10 mn)
        p["rank"] = 1 + sum(q["wealth_real_mn"] > p["wealth_real_mn"] for q in people)
        src = out / "sculta" / f"{p['id']}.sculta"
        glb = out / "sculta" / f"{p['id']}.glb"
        src.write_text(build_room(p), encoding="utf-8")
        r = subprocess.run(["sculta", "eval", "--strict", "--scene", "--out", str(glb), str(src)],
                           capture_output=True, text=True, shell=(sys.platform == "win32"))
        head = r.stdout.splitlines()[0] if r.stdout else ""
        if r.returncode != 0:
            print(r.stdout[-3000:], r.stderr[-3000:])
            sys.exit(f"sculta failed for {p['id']}")
        print(f"{p['id']:6} {head}  ({glb.stat().st_size // 1024} KB)")
        p["glb"] = base64.b64encode(glb.read_bytes()).decode()
    meta = {"run": a.run, "year": a.year, "age": people[0]["age"],
            "turn": people[0]["turn"], "turn_total": people[0]["turn_total"]}
    js = "window.FRAME = " + json.dumps({"meta": meta, "people": people}, ensure_ascii=False) + ";\n"
    (out / "frame_data.js").write_text(js, encoding="utf-8")
    print("wrote", out / "frame_data.js")


if __name__ == "__main__":
    main()
