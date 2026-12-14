"""Read Aldi Netherlands prices from aldi.nl category pages and add them to the
checkjebon price file as shop "aldi", so fetch_prices.py can use them.

Usage: python3 aldi_prices.py supermarkets.json
- Reads https://www.aldi.nl/producten.html to find all category pages
  (or only the ones in CATEGORIES below, if that list is not empty).
- Fetches each page 1.5 s apart, with an honest User-Agent.
- Products are in the page's __NEXT_DATA__ JSON.
robots.txt (checked 14 Dec 2026) allows /producten/ and /product/.
"""
import json, re, sys, time, urllib.request

UA = "thefoodie-price-check/0.1 (personal, weekly)"
BASE = "https://www.aldi.nl"
# Leave empty to read every category from /producten.html
CATEGORIES = []

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")

def categories():
    if CATEGORIES:
        return CATEGORIES
    html = get(BASE + "/producten.html")
    # Links appear as relative and absolute hrefs and inside the page's JSON;
    # brand pages (aldi-merken) only repeat products from the categories.
    links = sorted(set(re.findall(r'/producten/[a-z0-9-]+/[a-z0-9-]+\.html', html)))
    links = [l for l in links if not l.startswith("/producten/aldi-merken/")]
    return links

def hits(html):
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        return []
    data = json.loads(m.group(1))
    try:
        res = data["props"]["pageProps"]["algoliaState"]["initialResults"]
    except (KeyError, TypeError):
        return []
    out = []
    for v in res.values():
        for r in v.get("results", []):
            out += r.get("hits", [])
    return out

def product(h):
    cp = h.get("currentPrice") or {}
    price = cp.get("priceValue")
    if price is None or not h.get("name"):
        return None
    name = h["name"].strip()
    if (h.get("brandName") or "").upper() == "BIO" and not name.lower().startswith("bio"):
        name = "Biologisch " + name[0].lower() + name[1:]
    return {"n": name, "l": h.get("productSlug", ""), "p": float(price),
            "s": h.get("salesUnit", "") or "",
            "offer": bool(cp.get("strikePrice"))}

def main(path):
    shops = json.load(open(path))
    seen, items = set(), []
    for i, c in enumerate(categories()):
        if i:
            time.sleep(1.5)
        try:
            for h in hits(get(BASE + c)):
                p = product(h)
                if p and (p["n"], p["s"]) not in seen:
                    seen.add((p["n"], p["s"]))
                    items.append(p)
        except Exception as e:
            print("skip", c, e)
    items.sort(key=lambda p: p["n"].lower())
    entry = {"n": "aldi", "c": "ALDI", "u": BASE + "/product/", "d": items}
    shops = [s for s in shops if s["n"] != "aldi"] + [entry]
    # product links end in .html on aldi.nl
    for p in items:
        if p["l"] and not p["l"].endswith(".html"):
            p["l"] += ".html"
    json.dump(shops, open(path, "w"), ensure_ascii=False)
    print(f"aldi: {len(items)} products added to {path}")

if __name__ == "__main__":
    main(sys.argv[1])
