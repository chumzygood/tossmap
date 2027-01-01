#!/usr/bin/env python3
"""Fail if any count displayed on the built TossMap site disagrees with data/facilities.json.

Usage (from the repo root, after scripts/build.py):
    python3 scripts/check_counts.py            # checks docs/
    python3 scripts/check_counts.py <site_dir> # checks another built or fetched copy

Exit code 0 = every displayed count matches the data; 1 = at least one stale count.
Counts covered: material hubs (sites and metros), city pages, state pages, the home/data
pages, "City (N sites)" labels, standing-site/collection-event splits, guide links that
name another metro's site count ("... guide — N sites"), and llms.txt / llms-full.txt.
"""
import json, re, html as H, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "docs")
D = json.load(open(os.path.join(ROOT, "data/facilities.json")))
MAT = ["paint", "e-waste", "tires", "batteries", "motor-oil", "household-chemicals"]
KEYS = {"e-waste": "e_waste", "motor-oil": "motor_oil", "household-chemicals": "household_chemicals"}
MATNAME = {"Paint": "/paint/", "Electronics (e-waste)": "/e-waste/", "Tires": "/tires/",
           "Batteries": "/batteries/", "Motor oil": "/motor-oil/", "Household chemicals": "/household-chemicals/"}

def slug(x): return re.sub(r"[^a-z0-9]+", "-", x.lower()).strip("-")
def mats(f): return [s for s in MAT if f["questions"][KEYS.get(s, s)]["answer"] == "yes"]
def is_event(f):
    h = f.get("hours") or ""
    if re.search(r"Event:\s*(?:Sat|Sun|Mon|Tue|Wed|Thu|Fri)\s+(Nov|Dec|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct)\s+(\d{1,2}),\s*(20\d{2})", h):
        return True
    return bool(re.match(r"Collection days:", h, re.I))

metros, states = {}, {}
for m in D:
    metros[f"/{m['st'].lower()}/{slug(m['city'])}/"] = m
    states.setdefault(f"/{m['st'].lower()}/", []).append(m)
metro_by_city = {m["city"].lower(): m for m in D}
TOTAL_F = sum(len(m["facilities"]) for m in D)
TOTAL_M = len(D)
TOTAL_S = len(states)
matc = {}
for s in MAT:
    fs = [(m, f) for m in D for f in m["facilities"] if s in mats(f)]
    matc["/" + s + "/"] = dict(sites=len(fs), metros=len({id(m) for m, _ in fs}))

SITE_NOUN = r"(?:sites?|locations?|facilit(?:y|ies)|listings?|convenience centers?|recycling centers?|drop-offs|collection centers?|centers?)"

def site_file(path):
    if path.endswith(".html"):
        return os.path.join(SITE, path.lstrip("/"))
    return os.path.join(SITE, path.strip("/"), "index.html")

def pages():
    sm = open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8").read()
    out = []
    for loc in re.findall(r"<loc>([^<]+)</loc>", sm):
        out.append(loc.replace("https://tossmap.com", "") or "/")
    return out

def fields(fp):
    h = open(fp, encoding="utf-8").read()
    tm = re.search(r"<title>(.*?)</title>", h, re.S)
    def meta(name):
        m = re.search(r'<meta (?:name|property)="%s" content="([^"]*)"' % re.escape(name), h)
        return H.unescape(m.group(1)) if m else ""
    h1m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)
    b = re.sub(r"(?s)<script.*?<\/script>|<style.*?</style>", "", h)
    res = [("title", H.unescape(tm.group(1)).strip() if tm else "")]
    for k in ("description", "og:title", "og:description", "twitter:title", "twitter:description"):
        res.append((k, meta(k)))
    res.append(("h1", H.unescape(re.sub(r"<[^>]+>", "", h1m.group(1))).strip() if h1m else ""))
    res.append(("body", re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", b)))))
    for jm in re.finditer(r'<script type="application/ld\+json">(.*?)<\/script>', h, re.S):
        res.append(("jsonld", jm.group(1)))
    # guide links: keep the href so the count can be tied to the metro it describes
    res.append(("links", h))
    return res

checked, findings = [], []
def add(path, where, kind, shown, expected, ctx):
    rec = dict(path=path, where=where, kind=kind, shown=shown, expected=expected, context=re.sub(r"\s+", " ", ctx).strip()[:220])
    checked.append(rec)
    if shown != expected:
        findings.append(rec)

def scope_sites(path):
    if path in matc: return "material sites", matc[path]["sites"]
    if path in metros: return "metro sites", len(metros[path]["facilities"])
    if path in states: return "state sites", sum(len(x["facilities"]) for x in states[path])
    return "sitewide sites", TOTAL_F

missing = []
for path in pages():
    fp = site_file(path)
    if not os.path.exists(fp):
        missing.append(path); continue
    for where, text in fields(fp):
        if not text: continue
        if where == "links":
            for m in re.finditer(r'<a href="(/[a-z]{2}/[a-z0-9\-]+/)">[^<]*</a>\s*(?:—|-)\s*(\d+) sites', text):
                if m.group(1) in metros:
                    add(path, "body", "guide link sites", int(m.group(2)), len(metros[m.group(1)]["facilities"]), m.group(0))
            # unfilled count placeholders must never ship
            for m in re.finditer(r"\{[a-z_]+_(?:sites|metros)\}", text):
                add(path, "html", "unfilled placeholder", 1, 0, m.group(0))
            continue
        split_spans = []
        for m in re.finditer(r"(\d+) official standing drop-off sites? and (\d+) scheduled collection events?", text):
            split_spans.append((m.start(), m.end()))
            if path in metros:
                fs = metros[path]["facilities"]; ev = sum(1 for f in fs if is_event(f))
                add(path, where, "standing sites", int(m.group(1)), len(fs) - ev, text[m.start():m.end()])
                add(path, where, "collection events", int(m.group(2)), ev, text[m.start():m.end()])
        for m in re.finditer(r"(?<![\d\-])(\d+)\s+(?:official\s+|verified\s+)?(?:[\w\-]+\s+){0,3}?" + SITE_NOUN + r"\b", text):
            if any(a <= m.start() < b for a, b in split_spans): continue
            if not re.search(r"official|verified|drop-off sites|convenience centers|recycling drop-offs|has \d+ ", text[max(0, m.start() - 4):m.end()]):
                continue
            if "sample" in text[max(0, m.start() - 30):m.start()].lower(): continue
            if re.match(r"\s*listings in \d+ metro", text[m.end():]): continue
            kind, exp = scope_sites(path)
            add(path, where, kind, int(m.group(1)), exp, text[max(0, m.start() - 60):m.end() + 60])
        for m in re.finditer(r"([A-Z][\w\.\' ]{1,30}?) \((\d+) sites?\)", text):
            name = m.group(1).strip().lower()
            if name in metro_by_city:
                add(path, where, "named metro sites", int(m.group(2)), len(metro_by_city[name]["facilities"]), m.group(0))
        for m in re.finditer(r"(Paint|Electronics \(e-waste\)|Tires|Batteries|Motor oil|Household chemicals)(?:\]\([^)]*\))?\s*:\s*(\d+) (?:official )?listings in (\d+) metros?(?: areas?)?", text):
            key = MATNAME[m.group(1)]
            add(path, where, "material listings", int(m.group(2)), matc[key]["sites"], m.group(0))
            add(path, where, "material metros", int(m.group(3)), matc[key]["metros"], m.group(0))
        for m in re.finditer(r"(?<![\d\-])(\d+)\s+(?:US\s+)?metro(?:s|\s+areas?)\b", text):
            if re.search(r"facilities:\s*$", text[max(0, m.start() - 14):m.start()]): continue
            if re.search(r"listings in \d+ metro", text[max(0, m.start() - 25):m.end()]): continue
            n = int(m.group(1)); ctx = text[max(0, m.start() - 80):m.end() + 20]
            if path in matc: add(path, where, "material metros", n, matc[path]["metros"], ctx)
            elif path in states: add(path, where, "state metros", n, len(states[path]), ctx)
            elif path in metros: continue
            else: add(path, where, "sitewide metros", n, TOTAL_M, ctx)
        for m in re.finditer(r"facilities:\s*(\d+)", text):
            add(path, where, "sitewide sites", int(m.group(1)), TOTAL_F, m.group(0))
        for m in re.finditer(r"\bmetros:\s*(\d+)", text):
            add(path, where, "sitewide metros", int(m.group(1)), TOTAL_M, m.group(0))
        for m in re.finditer(r"\bstates:\s*(\d+)", text):
            add(path, where, "sitewide states", int(m.group(1)), TOTAL_S, m.group(0))

for lf in ("llms.txt", "llms-full.txt"):
    fp = os.path.join(SITE, lf)
    if not os.path.exists(fp): continue
    text = open(fp, encoding="utf-8").read()
    for m in re.finditer(r"(Paint|Electronics \(e-waste\)|Tires|Batteries|Motor oil|Household chemicals)(?:\]\([^)]*\))?\s*:\s*(\d+) (?:official )?listings in (\d+) metros?(?: areas?)?", text):
        key = MATNAME[m.group(1)]
        add("/" + lf, "text", "material listings", int(m.group(2)), matc[key]["sites"], m.group(0))
        add("/" + lf, "text", "material metros", int(m.group(3)), matc[key]["metros"], m.group(0))
    for m in re.finditer(r"(?:Each of the|lists)\s+(\d+)\s+(?:sites|drop-off sites)", text):
        add("/" + lf, "text", "sitewide sites", int(m.group(1)), TOTAL_F, text[max(0, m.start() - 20):m.end() + 40])
    for m in re.finditer(r"across (\d+) US metro areas", text):
        add("/" + lf, "text", "sitewide metros", int(m.group(1)), TOTAL_M, text[m.start():m.end() + 20])

seen, uniq = set(), []
for x in findings:
    k = (x["path"], x["where"], x["kind"], x["shown"], x["expected"])
    if k in seen: continue
    seen.add(k); uniq.append(x)

print(f"data: {TOTAL_F} facilities, {TOTAL_M} metros, {TOTAL_S} states; site: {SITE}")
print(f"count claims checked: {len(checked)}; stale counts: {len(uniq)}; pages with stale counts: {len({x['path'] for x in uniq})}")
if missing:
    print("sitemap URLs missing from site dir:", missing)
for x in uniq:
    print(f"STALE {x['path']} | {x['where']} | {x['kind']} | shown {x['shown']} | data {x['expected']} | {x['context']}")
sys.exit(1 if uniq or missing else 0)
