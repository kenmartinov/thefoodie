"""Read HIT and Globus prices (Germany) from their own websites and put them in the checkjebon price file as shops "hit" and "globus",
for fetch_prices.py. Same rules as vomar_spar.py: each shop once a week, the last reading in shop_cache/ (not in git).

Usage: python3 german_shops.py supermarkets.json
german_products.json says what is read: the HIT product pages (one per chosen product) and per Globus category the numbers of the
chosen products in it (a category is read page by page until they are all found).
Choosing another product in foodie_data.py: add its page or number there too, or it shows up as stale.
- HIT: the prices of one shop, HIT Mönchengladbach. The site's own link "Als meinen Markt festlegen" sets a cookie, and then every product
  page has that shop's price in a JSON block. Other HIT shops can have other prices.
  "hit_try" lists likely pages for ingredients that have no HIT price yet. After the first reading: choose from them in foodie_data.py, move
  the chosen pages to "hit" and empty "hit_try".
- Globus: the category pages of produkte.globus.de. Those are "from" prices ("Ab 1,39 €") without the name of a shop.
A product on offer gets "o": 1 when the shop does not show the normal price; fetch_prices.py then keeps the last normal price it knows.
Requests are 1.5 s apart, with an honest User-Agent. robots.txt is read first at every reading, and a page it closes is not opened.
A refusal (403, 429, 503), or two server errors in a row, stops the reading at once; the shop is left alone for a week and the last prices stay."""
import datetime, html, http.cookiejar, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from vomar_spar import UA, HERE, CACHE, REFRESH_DAYS, cached, clean

LIST = json.load(open(os.path.join(HERE, "german_products.json")))
HIT_SHOP, HIT_ID = "moenchengladbach", 1780

class Refused(Exception):
    pass

class Site:
    """one website: its robots.txt, its cookies and the pause between two pages"""
    def __init__(self, base):
        self.base, self.rules, self.errors = base, [], 0
        self.web = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
        self.rules = self.robots(self.load("robots.txt", errors=(404,))) # hit.de sends its robots.txt with status 404

    def load(self, path, errors=()):
        time.sleep(1.5)
        try:
            with self.web.open(urllib.request.Request(self.base + path, headers={"User-Agent": UA}), timeout=60) as r:
                self.errors = 0
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code in errors:
                return e.read().decode("utf-8", "replace")
            self.errors += e.code >= 500
            if e.code in (401, 403, 429, 503) or self.errors > 1: # an overloaded server is left alone too
                raise Refused(f"{self.base}{path} answers {e.code}")
            raise

    @staticmethod
    def robots(text):
        """[(allowed, pattern)] of the group for everyone (*)"""
        if not re.search(r"(?im)^\s*user-agent\s*:", text):
            raise Refused("no robots.txt that can be read")
        out, mine, before = [], False, ""
        for line in text.splitlines():
            m = re.match(r"\s*([A-Za-z-]+)\s*:\s*([^#]*)", line)
            if not m:
                continue
            k, v = m[1].lower(), m[2].strip()
            if k == "user-agent":
                mine = (mine and before == k) or v == "*"
            elif k in ("allow", "disallow") and mine and v:
                out.append((k == "allow", v))
            before = k
        return out

    def allowed(self, path):
        """the longest rule that fits wins, * and $ as search engines read them"""
        best = (0, True)
        for ok, rule in self.rules:
            pat = "".join(".*" if c == "*" else re.escape(c) for c in rule.rstrip("$")) + ("$" if rule.endswith("$") else "")
            if re.match(pat, "/" + path):
                best = max(best, (len(rule), ok))
        return best[1]

    def get(self, path):
        if not self.allowed(path):
            raise Refused("robots.txt closes /" + path)
        return self.load(path)

def weighed(item, lots):
    """Loose goods have a price per kilo. Nobody buys a whole kilo of ham, so they count per 100 g (meat, fish, ginger, hot peppers) or 500 g (vegetables, fruit)."""
    if lots:
        item["p"], item["s"] = round(item["p"] * lots / 1000, 2), f"{lots} g"
    return item

def hit_item(t, path):
    """the product of a page, with the price of the chosen shop; None when that shop does not sell it"""
    for m in re.finditer(r'data-leaflet="([^"]*)"', t):
        try:
            x = json.loads(html.unescape(m[1]))
        except ValueError:
            continue
        if not str(x.get("url", "")).endswith("/" + path) or x.get("storeId") != HIT_ID or not x.get("price"):
            continue
        tag = x.get("priceTag") or {}
        size = next((s for s in (x.get("overview") or "").split("\n") if re.match(r"(\d+\s*x\s*)?\d+([.,]\d+)?\s*\w", s)), "")
        item = {"n": clean(x["headline"]), "p": float(x["price"]), "s": clean(size), "l": path}
        if tag.get("type") not in ("standard", "discount"): # "discount" is their lasting low price, not an offer
            try:
                before = float(tag["priceStrikeThroughText"]) # last week's price
            except (KeyError, TypeError, ValueError):
                before = 0
            if before > item["p"]:
                item["p"] = before
            else: # none given, or the offer ran last week too
                item["o"] = 1
        loose = re.match(r"1 ?KG\b|1 ?kg Lose", item["s"])
        return weighed(item, loose and (100 if re.search("Ingwer|Peperoni", item["n"]) else 500))

def hit():
    site = Site("https://www.hit.de/")
    site.get(f"maerkte/{HIT_SHOP}?mein-markt=1")
    out = []
    # "hit_try": likely pages for ingredients without a HIT price, never opened yet. They come last, so a refusal there costs nothing we use.
    for path in LIST["hit"] + sum(LIST.get("hit_try", {}).values(), []):
        try:
            item = hit_item(site.get(path), path)
        except Refused as e:
            if path in LIST["hit"]:
                raise
            print("hit, extra pages stopped:", e)
            break
        except Exception as e:
            print("skip hit", path, e)
            continue
        if item:
            out.append(item)
    return {"n": "hit", "c": "HIT Mönchengladbach", "u": site.base, "d": out}

def globus_items(t, base):
    for card in t.split('class="product-image-wrapper"')[1:]:
        g = lambda p: (lambda m: clean(re.sub(r"<[^>]+>", " ", m[1])) if m else "")(re.search(p, card, re.S))
        link = re.search(r'href="' + re.escape(base) + r'([^"]+/(?:prd-[a-z0-9-]+|\d+)/[^"]*)"', card)
        price = re.search(r"(\d+(?:\.\d{3})*,\d\d)\s*€", g(r'product-price-info(.*?)product-action').split(")")[-1])
        name, brand = g(r'product-name">(.*?)</a>'), g(r'product-manufacturer"[^>]*>(.*?)</div>')
        if not (link and price and name):
            continue
        item = {"n": name if name.lower().startswith(brand.lower()) else f"{brand} {name}", "p": float(price[1].replace(".", "").replace(",", ".")),
            "s": re.sub(r"\s*\(.*", "", g(r'price-unit-content"[^>]*>(.*?)</div>')), "l": link[1]}
        if "discount-price" in card:
            item["o"] = 1
        if item["s"] == "1 kg":
            counter = re.search(r"theke/|/prd-service|/\d{1,6}/", link[1]) # a short number: weighed in the shop
            weighed(item, 100 if counter or "Ingwer" in name else 500 if re.search(r"\blose$", name) else 0)
        yield link[1].split("/")[-2], item

def globus():
    site = Site("https://produkte.globus.de/")
    out = {}
    for c, chosen in LIST["globus"].items():
        page, last, again = 1, 1, True
        while page <= min(last, 100) and not out.keys() >= set(chosen):
            try:
                t = site.get(f"{c}/" + (f"?p={page}" if page > 1 else ""))
            except Refused:
                raise
            except Exception as e:
                print("skip globus", c, page, e)
                page += 1
                continue
            m = re.search(r"\b\d+ von (\d+)\b", clean(re.sub(r"<[^>]+>", " ", t)))
            last = int(m[1]) if m else last
            items = dict(globus_items(t, site.base))
            if not items and again: # now and then a page comes without its products; one more try
                again = False
                continue
            out.update((k, x) for k, x in items.items() if k in chosen)
            page += 1
        gone = set(chosen) - out.keys()
        if gone:
            print("not found globus", c, *sorted(gone))
    return {"n": "globus", "c": "Globus", "u": site.base, "d": list(out.values())}

def careful(name, read, least):
    """cached(), but a shop that refused is left alone for a week"""
    path, today = os.path.join(CACHE, name + ".refused"), datetime.date.today()
    def once():
        try:
            day = datetime.date.fromisoformat(open(path).read().strip())
        except (OSError, ValueError):
            day = None
        if day and (today - day).days < REFRESH_DAYS:
            raise Refused(f"refused on {day}, not asked again yet")
        try:
            return read()
        except Refused:
            os.makedirs(CACHE, exist_ok=True)
            open(path, "w").write(today.isoformat())
            raise
    return cached(name, once, least)

def main(path):
    shops = json.load(open(path))
    for name, read, least in (("hit", hit, len(LIST["hit"]) * .7), ("globus", globus, sum(map(len, LIST["globus"].values())) * .7)):
        entry = careful(name, read, least)
        shops = [s for s in shops if s["n"] != name] + [entry]
        print(f"{name}: {len(entry['d'])} products, read {entry.get('read', 'never')}")
    json.dump(shops, open(path, "w"), ensure_ascii=False)

if __name__ == "__main__":
    main(sys.argv[1])
