# thefoodie.nl

Everyday Dutch dinners with the price per portion at Albert Heijn, Jumbo, Lidl and Aldi, the calories, and a slider from cheapest to most organic.

## How it works

- `site/index.html` is the whole website. Cloudflare Pages publishes the `site` folder.
- `update.sh` runs once a week on the mini PC:
  1. downloads AH, Jumbo and Lidl prices (checkjebon open price file),
  2. reads Aldi prices from aldi.nl (`aldi_prices.py`),
  3. updates `data.json` (`fetch_prices.py`),
  4. builds the site in Dutch, German, English, French and Turkish: `site/index.html`, `site/de/`, `site/en/`, `site/fr/`, `site/tr/` (`build_site.py` + `template.html`; page texts in `i18n_ui.py`, dinner translations in `i18n_de.py`, `i18n_en.py`, `i18n_fr.py`; everything Turkish in `i18n_tr.py`),
  5. commits and pushes, so Cloudflare publishes the new week.

## Where to change things

- Turkish: one file, `i18n_tr.py`, for all texts, dinners, ingredients, day meals, sides and Thermomix steps. A text that is missing there shows in English and the build prints its key, so new work never has to wait for Turkish. A text that *changes* in the other languages must be changed there by hand (the privacy page above all).
- Dinners, grams per portion, chosen products, cooking steps, affiliate links: `foodie_data.py`
- Vegetable sides on the dish page (names, steps, which side goes with which dinner): `sides.py`
- Thermomix steps ("I have a Thermomix" on the dish page, 21 dinners, four languages): `thermomix.py`. The build stops if the languages do not match.
- Numbers line on the homepage: counted live by `nums()` in `template.html` (all recipes, all real products with a price) and rounded down to whole hundreds with a plus, so "100+" and "1.000+" are always true.
- Look and text of the site: `template.html`
- Tone of voice: the site is one character, an honest cook with dry Dutch humour who says "I" ("ik", "ich", "je"). One joke at most per text, never about the reader's body, diet, money or children. Allergy, health, privacy and delete texts stay plain. It never claims to have tasted or cooked a dish. Every dinner line (`BLURB` and the `DISH` lists) first says what is on the plate, then the joke.
- Tab logo: `site/favicon.svg`. Preview card for shared links: `site/share-<lang>.jpg`. After changing the logo or the headline, run `node brand/make_images.js` (needs Playwright), then build.

- Shortcut on the home screen (`#hs` in `template.html`, texts `hs_*`): a card under "Mijn week" plus a link in the footer. Android and Chrome/Edge open their own install window through `app.webmanifest` (one per language, written by the build). An iPhone gives a web app its own empty storage, so there the site has no manifest and the steps say to switch "Open as Web App" off: a plain bookmark that opens the browser with the saved week. "No, thanks" is kept in `foodie-hs`.
- Day planner (`#mijn-dag`): breakfasts, lunches and snacks in all four languages are in `day_data.py`. The daily calorie goal is `st.goal` in the browser's `foodie` storage (0 = 2000). It is sent to the account only when the person ticked the box for that. "Mijn week" (`#week`) shows the same seven days (`st.dy.days`); `st.dy.eat` holds which meals the person eats (`b`, `l`, `d`, `s`) and the goal is spread over those.
- "What matters to you" on the profile page (`#mijn`): `st.me` in the browser's `foodie` storage. `f` = the number that comes first (empty = veg, `prot`, `carb`), `few` = little or no veg (at most 100 g), `off` = paused. The diet is the planner's `st.dy.diet`, so there is one diet setting for the whole site. `b` = sex, age, height, weight and activity for the daily need: Henry (2005) resting energy × activity, as in the Dutch Health Council's advice 2022/19; under 18 its table of averages, without weight. `st.goal` (set by hand in Mijn dag) wins over it. `fam` = family members (age and sex, optional name, `no` = allergens, `di` = one diet; the table shares one dish, so `noAll()` and `dyHas()` add these to your own choices everywhere, also when another number of persons is chosen; `ownHas()` is only yours): `portN()` portions on the dish page (1 = an average adult, 2400 kcal), `planN()` in the planners; choosing another number of persons by hand wins. `#start` walks through the same choices step by step. It is sent to the account only when the person ticked the box for that.
- Profile page, "Your week at a glance" (`weekSum()`, texts `pw_*`): the same seven days as "Mijn week". Averages are held against advice only for days that have breakfast, lunch and dinner. Remarks about veg are left out for people who chose protein, carbs, little veg or meat only.
- Profile page, "What your choices mean" (`meanings()`, texts `pm_*`): one card per choice, counted live from the dinners that fit. Advice used, checked in December 2026: veg 250 g, fruit 200 g, fish 100 g a week, meat at most 300 g a week (Voedingscentrum); fibre 12.6 to 14.6 g per 1000 kcal and no target for carbs (Gezondheidsraad, July 2026); protein 0.83 g per kilo, 1.08 for vegans (Voedingscentrum). A new diet shows its `di_<key>_p` text until it gets its own `pm_d_<key>`.
- Own recipes and the new-recipe form are folded away in a drop-down at the bottom of the profile page (`#mrec`); the address `#mijn-recepten` opens it.
- Swipe card in the hero: `st.sw` (`yes` / `no`, dinner ids) in the browser's `foodie` storage, synced to the account. Yes puts the dinner on the next open evening of "Mijn week"; no means it is never suggested again (undo on the card, or on the profile page). `deck()` picks the next card: never one that is in the week or was swiped away, a new order every day, another protein than the card before. `taste()` learns from both and also counts in `autoWeek`. With all evenings chosen, `fillWeek()` adds the other meals and the page goes on to the planner.
- Floating slider ("Cheaper or more organic?", bottom of the screen): `st.bio`, 0 = cheapest to 10 = as organic as possible (default). It sets every price on the site: cards, planners, shopping list and where a dish page opens. Positions are a maximum extra per kilo for organic (`CUT`), so a product is organic or regular in all dishes alike. For a week with "best mix", `mixPick` compares whole weeks at the checkout, so sliding to cheaper never costs more.

- List for in the shop (`#winkel`, "Naar de winkel" on Mijn week, Mijn dag and a dish page): the same `basket()` in walking order. `AISLE` in `foodie_data.py` says in which aisle each ingredient is; the build stops if a new ingredient is missing there. Ticks, own items and the days are in the browser's `foodie-winkel` storage, on the device only; ticks go away 3 days after the last change (7 days after "Klaar"). A tick belongs to the ingredient, so it stays when the shop or the price changes. "Klaar" shows the dishes to cook and takes bought basics off the list. The first visit registers `site/sw.js`, which keeps the page on the phone so it also opens without signal (network first, the kept page after 3 seconds).

- Barcode scanner (button "Scan" in that list): reads EAN codes on the phone with `site/vendor/zxing-reader-*` (npm `zxing-wasm`; iPhones have no scanner built into the browser). A new code is looked up at Open Food Facts (free, ODbL, 15 lookups a minute per visitor), the person confirms which line it is, and the phone remembers it in `foodie-ean`. One scan = one pack. After an update of the reader, change the version in its file names, because phones keep `site/vendor/` for good.

- Own items are added in the bar at the top of the list, which stays in view while scrolling; a comma adds several at once.
- The hunt: the scanner names the next product in walking order (`scGo`), a scan confirms it (`scFound`: tick, beep, a line of text). "Can't find it?" offers swaps from the same shop (`altsOf`): the organic or regular version, then `ALT` in `foodie_data.py`. Swaps that clash with diet or allergies are left out, a new allergen is mentioned, and the build stops when `ALT` offers pork, meat or fish for something without it. Points: +10 for a shop with 5 or more products, once a day (`st.stats.shop`); `st.stats.found` counts products for the badge.

- Leftovers: `basket()` adds up each ingredient over all meals and counts whole packs, once per ingredient (`joinPacks`). "Make me a week" and "Fewer leftovers" run `tuneWeek()`: change one meal at a time while the week gets cheaper at the checkout and leaves less, without losing the calorie goal, veg or variety. Chosen, kept and eaten meals stay. `EAT_SOON` and `FREEZE` in `foodie_data.py` say how long an open pack keeps (the rest keeps for weeks); a new fresh ingredient belongs in one of them. The dish page shows the checkout total, what is left and up to three meals that use it up (`dishLeft`).

## Sources

- Prices: [checkjebon](https://github.com/supermarkt/checkjebon) (MIT), Lidl via boodschaapje.nl, Aldi from aldi.nl category pages (allowed by robots.txt, read weekly with pauses and an honest User-Agent).
- Calories: from NEVO-online version 2025/9.0, RIVM, licence CC BY 4.0 (mapping in nevo/map.csv). Cite: "Dutch Food Composition Database, NEVO-online version 2025/9.0, National Institute for Public Health and the Environment (RIVM). License: CC BY 4.0."

## Accounts (Supabase)

- `supabase/setup.sql`: paste once into Supabase (SQL Editor → New query → Run). Creates `profiles` (favourites, persons, shop) and `recipes` (own recipes, private or shared by link). Row level security: everyone can only change their own rows; shared recipes can be read by anyone with the link. Includes `delete_my_account()`.
- Login shows on the site only when `SUPA` (Project URL + publishable key), `OWNER` and `CONTACT` in `foodie_data.py` are all filled in. Never put the secret key in this repo.
- The character card (`charCard()`) is in that menu and on top of the profile page: level ring, own values (only what was filled in), skills, family as the party with diet and allergies, and one next task (`QUEST`, the first badge not earned yet). Who signed in with Google sees their Google picture there (`gPic()`, loaded from Google, not stored by us; the privacy page says so). Skill bars (`SKILL`) count real actions on the site; they say nothing about how good or healthy someone is.
- The account menu (`#dlg`, `acctMenu()`) is a drop-down under the button that opened it: person icon (with the character card, `charCard()`), or a sign-in button on the profile page (sign-in only). No windows over the page.
- Sign in with Google: switch it on in Supabase (Authentication → Sign In / Providers → Google) with a client ID and secret from Google Cloud. The site asks Supabase and hides the button when it is off; the secret stays in Supabase, never in this repo.
- `site/vendor/supabase-2.120.1.js` is the unchanged browser build of `@supabase/supabase-js` (MIT), served from our own site so visitors do not contact another company.
- Cookie note (`#ck`, texts `ck_*` in `i18n_ui.py`): information only, no consent. If the site ever sets cookies or adds ads or affiliate tracking, change the note and the privacy page first; those may need real consent.
- Account sync (`syncAcct` in `template.html`): `st.at` holds when each setting last changed, and the newest change wins on every device. Allergens, diet, goal, body and family (`SYB`) are sent as `prefs.body` only when the person ticked the box on the profile page (`st.sync`); unticking erases them from the account. Run `supabase/setup.sql` again for the larger `prefs` limit; without it only the small settings sync.
- Fonts (Fraunces for headings, Atkinson Hyperlegible for text; SIL Open Font License) are served from `site/fonts/`, so no visitor data goes to Google.
- Photos in `site/img/` are restyled versions (round plate on a cream tile, warm colour) of the Wikimedia Commons photos credited in `IMG`; the site marks them "bewerkt".
- `VEG`, `FISH`, `MEAT`, `PLANT` in `foodie_data.py` list which ingredient ids count as vegetables and protein types, for the veg grams and the balance check.
- Vegan dinners: the filter uses `VEG`-style lists (`MEAT`, `FISH`, `NOTVEGA`) plus the milk and egg allergens and honey.
- Meat only (`meat`): dishes whose ingredients are all in `MEAT` or `WITHMEAT` (egg, fat, herbs, seasoning).
- Halal (`halal`): no ingredient from `NOTHALAL` or `NOTVEGA`. Every other meat is in `HALAL`, with the product from the shop's own halal range (`{}` = none found, the site says "at the halal butcher"); `fetch_prices.py` keeps those prices in `ing[id].h` and `halSync()` swaps them in everywhere. The build stops if a new meat is in neither list. No recipe step may use alcohol or suggest pork as an extra in such a dish. The site never promises a certificate.
- `DRAINED` in `foodie_data.py`: tinned pulses are priced on drained weight (about 60% of the tin).
- `price_drop.py` finds last week's `data.json` in git history (price date at least 6 days older) and lists dinners whose organic price per portion dropped by 3% and at least €0,05, for the "Goedkoper dan vorige week" section. Needs the git history, so build from a git clone.
