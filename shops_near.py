"""Which of our shops are near each Dutch postcode (the 4 digits), for "shops near you" on the site. Writes near.json.

Usage: python3 shops_near.py   (by hand, about once a year, or after adding a shop to SHOPS)
Shop places: OpenStreetMap (ODbL, credited in the page's sources). Postcode places: CBS postcode4 via PDOK (CC BY 4.0).
Near = within 5 km of the middle of the postcode area, as the crow flies; if fewer than two of our shops are that close,
10 km counts, then 15, then 25. Left out: petrol station, "to go", campus and pick-up shops, with their small range."""
import collections, json, math, re, time, urllib.parse, urllib.request

UA = "thefoodie-shop-map/0.1 (personal, by hand)"
KEYS = ["ah", "jumbo", "aldi", "vomar", "spar", "dekamarkt"]
QUERY = '[out:json][timeout:120];area["ISO3166-1"="NL"][admin_level=2]->.nl;nwr["shop"~"^(supermarket|convenience)$"](area.nl);out center tags;'
YEAR = 2024
# one character per set of shops: 64, so room for 6 shops. The page (nearOf in template.html) uses the same row; "-" is not in it
CHARS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_."

def get(url, data=None):
    with urllib.request.urlopen(urllib.request.Request(url, data, {"User-Agent": UA}), timeout=180) as r:
        return json.load(r)

def chain(tags):
    b = (tags.get("brand") or tags.get("name") or "").lower().strip()
    if re.search(r"to go|pick ?up|city$", b) and not b.startswith("spar"): return None
    for k, pat in (("ah", r"albert heijn\b"), ("jumbo", r"jumbo\b"), ("aldi", r"aldi\b"), ("vomar", r"vomar\b"), ("spar", r"spar( city)?$"), ("dekamarkt", r"deka ?markt\b")):
        if re.match(pat, b): return k

def shops():
    out = collections.defaultdict(list)
    for e in get("https://overpass-api.de/api/interpreter", urllib.parse.urlencode({"data": QUERY}).encode())["elements"]:
        k, c = chain(e["tags"]), e.get("center", e)
        if k: out[k].append((c["lon"], c["lat"]))
    return out

def middle(g):
    """middle of the largest part of an area"""
    best = (0, 0, 0)
    for poly in g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]:
        a = x = y = 0
        for (x0, y0), (x1, y1) in zip([q[:2] for q in poly[0]], [q[:2] for q in poly[0][1:]]):
            c = x0*y1 - x1*y0; a += c; x += (x0+x1)*c; y += (y0+y1)*c
        if abs(a) > best[0]: best = (abs(a), x/(3*a), y/(3*a))
    return best[1:]

def postcodes():
    url, out = f"https://api.pdok.nl/cbs/postcode4/ogc/v1/collections/postcode4/items?f=json&limit=1000&jaarcode={YEAR}", {}
    while url:
        d = get(url)
        for f in d["features"]: out[int(f["properties"]["postcode"])] = middle(f["geometry"])
        url = next((l["href"] for l in d["links"] if l["rel"] == "next"), None)
        time.sleep(1)
    return out

def km(a, b):
    return math.hypot((a[0]-b[0])*111.32*math.cos(math.radians((a[1]+b[1])/2)), (a[1]-b[1])*110.57)

if __name__ == "__main__":
    S, P = shops(), postcodes()
    print({k: len(S[k]) for k in KEYS}, len(P), "postcodes")
    assert all(len(S[k]) > 50 for k in KEYS) and len(P) > 3900, "too little data, near.json is not changed"
    mask, seen = [], collections.Counter()
    for pc in range(1000, 10000):
        if pc not in P: mask.append("-"); continue
        d = [min(km(P[pc], s) for s in S[k]) for k in KEYS]
        r = next((r for r in (5, 10, 15) if sum(x <= r for x in d) > 1), 25)
        m = sum(1 << i for i, x in enumerate(d) if x <= r); seen[r] += 1
        mask.append(CHARS[m])
    print("radius used:", dict(seen))
    # one character per postcode from 1000 to 9999: which of "shops" are near (bits, first shop = 1), "-" = no such postcode
    json.dump({"shops": KEYS, "near": "".join(mask)}, open("near.json", "w"))
