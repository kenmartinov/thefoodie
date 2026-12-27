"""Read Vomar, Spar and DekaMarkt prices from their own webshops and put them in the checkjebon price file
as shops "vomar", "spar" and "dekamarkt" (in place of checkjebon's own lists, which stand still), for fetch_prices.py.

Usage: python3 vomar_spar.py supermarkets.json
update.sh runs every day, but each shop is read once a week: the last reading is kept in shop_cache/ (not in git)
and used until it is 6 days old. A reading that fails or comes back too small is not used: the last one stays for
at most 14 days. After that the shop's list is empty, so fetch_prices.py keeps the last known prices and marks them old.
- Vomar: the product list per aisle that www.vomar.nl loads itself (about 45 requests).
- Spar: the pages of the categories in spar_categories.json (about 160). Spar shops set their own prices: these are
  the ones www.spar.nl shows before you choose a shop.
- DekaMarkt: the category pages of its food groups (about 100). The products are in a JSON block on each page.
Requests are 1.5 s apart, with an honest User-Agent. robots.txt of all three (checked 27 Dec 2026) allows these pages;
Spar's /remote/ addresses are not allowed and not used."""
import datetime, html, json, os, re, sys, time, unicodedata, urllib.parse, urllib.request

UA = "thefoodie-price-check/0.1 (personal, weekly)"
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "shop_cache")
REFRESH_DAYS, KEEP_DAYS = 6, 14

def get(url):
    time.sleep(1.5)
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
        return r.read().decode("utf-8", "replace")

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def clean(s):
    return re.sub(r"\s+", " ", html.unescape(s or "")).strip()

def vomar():
    base = "https://www.vomar.nl/"
    out = {}
    for d in json.loads(get(base + "api/departments"))["departments"]:
        if not re.match(r"Vers|Voorraad|Diepvries|Frisdrank", d["departmentDescription"]):
            continue
        for m in d["mainGroups"]:
            try:
                r = json.loads(get(f"{base}api/products?department={d['departmentNumber']}&mainGroup={m['mainGroupNumber']}"))
            except Exception as e:
                print("skip vomar", m["mainGroupDescription"], e)
                continue
            for p in r["products"]:
                n = clean(p.get("description"))
                if not n or not p.get("price"):
                    continue
                # the label is the only sign that some products are organic
                if "BIO" in (p.get("labels") or []) and not n.lower().startswith("bio"):
                    n = "Bio " + n
                out[p["articleNumber"]] = {"n": n, "p": float(p["price"]), "s": clean(f"{p.get('contents') or ''} {p.get('unit') or ''}"),
                    # the shop's site turns this into the full address of the product
                    "l": f"producten/{slug(d['departmentDescription'])}/{slug(m['mainGroupDescription'])}/x/{p['articleNumber']}"}
    return {"n": "vomar", "c": "Vomar", "u": base, "d": list(out.values())}

TILE = re.compile(r'<div id="product-tile-\d+"')
def spar():
    base = "https://www.spar.nl/"
    out = {}
    for c in json.load(open(os.path.join(HERE, "spar_categories.json"))):
        page = 1
        while page <= 40:
            url = f"{base}boodschappen/{c}/" + (f"?p={page}" if page > 1 else "")
            try:
                t = get(url)
            except Exception as e:
                print("skip spar", c, page, e)
                break
            for tile in TILE.split(t)[1:]:
                a = re.search(r'<a href="/([^"]+)"[^>]*data-ga-product-data="([^"]*)"', tile)
                size = re.search(r'<span class="spar-paragraph__14-400[^"]*">([^<]*)</span>', tile)
                try:
                    q = json.loads(html.unescape(a[2]))
                except (TypeError, ValueError):
                    continue
                if q.get("Price") and q.get("ProductName"): # price 0 = this product has no price online
                    out[q["ProductNr"]] = {"n": clean(q["ProductName"]), "p": float(q["Price"]), "s": clean(size[1] if size else ""), "l": urllib.parse.quote(html.unescape(a[1]), safe="/-%")}
            if f"?p={page+1}" not in t:
                break
            page += 1
    return {"n": "spar", "c": "Spar", "u": base, "d": list(out.values())}

DEKA_GROUPS = ("aardappelen-groente-fruit", "brood-beleg-koek", "diepvries", "dranken-sap-koffie-thee", "maaltijden-salades-tapas",
    "snacks-snoep", "vlees(waren)-vis-vega", "voorraadkast", "zuivel-kaas")
DEKA_DATA = re.compile(r'<script[^>]*id="__NUXT_DATA__"[^>]*>(.*?)</script>', re.S)
def loose(name, size, price):
    """vegetables and fruit that DekaMarkt weighs in the shop have a price per kilo: count with 500 g (ginger 100 g), as with Vomar's loose ones"""
    if re.match(r"1 kg \(ca", size) or size == "1 kg" and (name.endswith(" los") or name == "Sperziebonen"):
        g = 100 if name == "Gember los" else 500
        return f"{g} g", round(price * g / 1000 + 1e-9, 2)
    return size, price

def deka():
    base = "https://www.dekamarkt.nl/"
    path = lambda u: urllib.parse.quote(urllib.parse.unquote(html.unescape(u)), safe="/()")
    out = {}
    for group in DEKA_GROUPS:
        top = "producten/" + group
        try:
            cats = sorted({path(c) for c in re.findall(r'href="/(' + re.escape(top) + r'/[^"/]+)"', html.unescape(get(base + top)))})
        except Exception as e:
            print("skip dekamarkt", group, e)
            continue
        for c in cats:
            try:
                d = json.loads(DEKA_DATA.search(get(base + c))[1])
            except Exception as e:
                print("skip dekamarkt", c, e)
                continue
            # one flat list; the values of an object are places in that list
            at = lambda i: d[i] if type(i) is int and 0 <= i < len(d) else None
            for x in d:
                if not (isinstance(x, dict) and "headerText" in x and "productId" in x):
                    continue
                n, s, pid = clean(at(x["headerText"])), clean(at(x.get("packaging"))), at(x["productId"])
                q = next((v for v in map(at, x.values()) if isinstance(v, dict) and "normalPrice" in v), None)
                price = q and at(q["normalPrice"]) # the normal price, not this week's offer
                if not n or not price:
                    continue
                size, price = loose(n, s, float(price))
                out[pid] = {"n": n, "p": price, "s": size, "l": f"{c}/{slug(n)}/{pid}"}
    return {"n": "dekamarkt", "c": "DekaMarkt", "u": base, "d": list(out.values())}

def cached(name, read, least):
    """the shop's products, read again when the last reading is a week old; "read" is the day they were read"""
    path = os.path.join(CACHE, name + ".json")
    today = datetime.date.today()
    try:
        old = json.load(open(path))
        age = (today - datetime.date.fromisoformat(old["read"])).days
    except Exception:
        old, age = None, None
    if old and age < REFRESH_DAYS:
        return old
    try:
        new = read()
        if len(new["d"]) < least:
            raise ValueError(f"only {len(new['d'])} products, expected {least} or more")
        new["read"] = today.isoformat()
        os.makedirs(CACHE, exist_ok=True)
        json.dump(new, open(path + ".tmp", "w"), ensure_ascii=False)
        os.replace(path + ".tmp", path)
        return new
    except Exception as e:
        print(name, "not read:", e)
        return old if old and age <= KEEP_DAYS else {"n": name, "c": name.title(), "u": "", "d": []}

def main(path):
    shops = json.load(open(path))
    for name, read, least in (("vomar", vomar, 3000), ("spar", spar, 2000), ("dekamarkt", deka, 5000)):
        entry = cached(name, read, least)
        shops = [s for s in shops if s["n"] != name] + [entry]
        print(f"{name}: {len(entry['d'])} products, read {entry.get('read', 'never')}")
    json.dump(shops, open(path, "w"), ensure_ascii=False)

if __name__ == "__main__":
    main(sys.argv[1])
