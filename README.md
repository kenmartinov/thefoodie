# thefoodie.nl

Everyday Dutch dinners with the price per portion at Albert Heijn, Jumbo, Lidl and Aldi, the calories, and a slider from cheapest to most organic.

## How it works

- `site/index.html` is the whole website. Cloudflare Pages publishes the `site` folder.
- `update.sh` runs once a week on the mini PC:
  1. downloads AH, Jumbo and Lidl prices (checkjebon open price file),
  2. reads Aldi prices from aldi.nl (`aldi_prices.py`),
  3. updates `data.json` (`fetch_prices.py`),
  4. builds `site/index.html` (`build_site.py` + `template.html`),
  5. commits and pushes, so Cloudflare publishes the new week.

## Where to change things

- Dinners, grams per portion, chosen products, cooking steps, affiliate links: `foodie_data.py`
- Look and text of the site: `template.html`

## Sources

- Prices: [checkjebon](https://github.com/supermarkt/checkjebon) (MIT), Lidl via boodschaapje.nl, Aldi from aldi.nl category pages (allowed by robots.txt, read weekly with pauses and an honest User-Agent).
- Calories: approximate for now; to be replaced with NEVO online version 2025/9.0, RIVM, Bilthoven.
