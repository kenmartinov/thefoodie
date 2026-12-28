"""Read Aldi Belgium prices from www.aldi.be and put them in the checkjebon price file as shop "aldibe", for fetch_prices.py.
Same rules as german_shops.py: once a week, the last reading in shop_cache/ (not in git), a refusal stops the reading for a week.

Usage: python3 aldi_be.py supermarkets.json
aldi_be_products.json says what is read: the category pages, and in each the numbers of the chosen products (the end of their page address).
Choosing another product in foodie_data.py: add its number there too, or it shows up as stale.
The site is built like aldi.nl, so hits() comes from aldi_prices.py. robots.txt (checked 28 Dec 2026) allows these pages.
Aldi gives no price for many loose vegetables. Those products have no Belgian price at all, and the page says so."""
import datetime, json, os, re, sys
from aldi_prices import hits
from german_shops import Site, careful, weighed
from vomar_spar import HERE, clean

LIST = json.load(open(os.path.join(HERE, "aldi_be_products.json")))
KG = {"butternutpompoen": 1000} # weighed goods count per 500 g, but a pumpkin is bigger

def number(h):
    return (h.get("productSlug") or "").split("-")[-1]

def item(h, today=None):
    """name, normal price and size of a product; None without a price that is valid now.
    "o": 1 = the shop only shows the offer price."""
    cp, today = h.get("currentPrice") or {}, today or datetime.date.today().isoformat()
    p, s = cp.get("priceValue"), clean(h.get("salesUnit"))
    if p is None or not h.get("name"):
        return None
    out = {"n": clean(h["name"]), "p": float(p), "s": s, "l": h["productSlug"] + ".html"}
    before = (cp.get("strikePrice") or {}).get("strikePriceValue")
    label = " ".join(str(v) for v in (cp.get("priceTagLabels") or {}).values() if v)
    if before and (h.get("promotionPrices") or label):
        out["p"] = float(before)
        # "1+1 gratis", "2e aan halve prijs", "2+1 gratis": the price before is for all packs of the deal together
        n = 3 if re.search(r"2\s?\+\s?1", label) else 2 if re.search(r"1\s?\+\s?1|\b2\s?(d?e)\s+aan|\b2 voor\b", label) else 1
        if n > 1:
            out["p"], out["s"] = round(out["p"] / n, 2), re.sub(rf"^{n}\s*x\s*", "", s)
    elif not before:
        if str(date_of(cp.get("validFrom")) or "") > today: # a price for later
            return None
        if label and h.get("promotionPrices"): # some labels stay for years ("discountprijs"): then it is the normal price
            out["o"] = 1
    # a price before without an offer is a lasting price cut: the new price counts
    if out["s"].lower() == "per kg":
        weighed(out, KG.get(out["n"].lower(), 500))
    return out

def date_of(v):
    """validFrom is a date, or a number of (milli)seconds"""
    if isinstance(v, (int, float)):
        return datetime.date.fromtimestamp(v / (1000 if v > 1e11 else 1)).isoformat()
    return v[:10] if isinstance(v, str) else None

def aldi_be():
    site, out = Site("https://www.aldi.be/"), {}
    for path, chosen in LIST.items():
        found = {number(h): h for h in hits(site.get(path))}
        for k in chosen:
            x = item(found[k]) if k in found else None
            if x:
                out[k] = x
            else:
                print("no price aldibe", path, k)
    return {"n": "aldibe", "c": "Aldi België", "u": site.base + "product/", "d": list(out.values())}

def main(path):
    shops = json.load(open(path))
    entry = careful("aldibe", aldi_be, sum(map(len, LIST.values())) * .7)
    shops = [s for s in shops if s["n"] != "aldibe"] + [entry]
    print(f"aldibe: {len(entry['d'])} products, read {entry.get('read', 'never')}")
    json.dump(shops, open(path, "w"), ensure_ascii=False)

if __name__ == "__main__":
    main(sys.argv[1])
