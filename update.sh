#!/bin/sh
# Weekly update for thefoodie.nl (runs on the mini PC).
# 1. download AH/Jumbo prices  2. add Aldi, and Vomar, Spar and DekaMarkt and the German shops HIT and Globus (read once a week)  3. update data  4. build  5. publish via git
set -e
cd "$(dirname "$0")"
if [ -z "$FOODIE_PULLED" ]; then
  git pull -q --rebase
  # start again with the version that was just downloaded: sh keeps running the old one, and would skip a new shop's step
  FOODIE_PULLED=1 exec sh ./update.sh "$@"
fi
curl -sf -A "thefoodie-price-check/0.1 (personal, weekly)" -o supermarkets.json \
  https://raw.githubusercontent.com/supermarkt/checkjebon/main/data/supermarkets.json
python3 aldi_prices.py supermarkets.json
python3 vomar_spar.py supermarkets.json
python3 german_shops.py supermarkets.json || echo 'HIT and Globus not read, the last prices stay'
python3 fetch_prices.py supermarkets.json data.json data.json
python3 build_site.py data.json template.html site/index.html
git add data.json site/index.html site/de/index.html site/en/index.html site/fr/index.html site/tr/index.html
git commit -m "Weekly prices $(date +%F)" || exit 0
git push
