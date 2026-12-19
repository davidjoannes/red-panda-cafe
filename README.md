# Red Panda Café website

Static site for Red Panda Café in Chiang Mai (operated by Fusion Global Co., Ltd.). English and Thai on every page.

Pages: `index.html` (home), `menu.html` (full menu with prices for each café), `specials.html`, `spaces.html` (game room and Glass Room, booked through thefusion.center), `shop.html`, `reviews.html`, `locations.html`, `photos.html`.

## Editing
Pages are generated. Change things in these two files, then run `python3 build.py`:

- `menu_data.py`: every menu item, price, Thai name, photo, and tag, for each café. Prices came from the Wongnai POS (owner.foodstory.co) on Dec 19, 2026.
- `build.py`: branches (address, hours, phone, map links, Grab link), specials, reviews, and page text.

Specials have an `until` date and hide themselves the day after.

## Adding a new Red Panda
Copy a block in `BRANCHES` in `build.py`, change the details, and add its menu to `MENUS` in `menu_data.py` (or point `menu` at an existing one). Set `status='soon'` to show it as coming soon. It then appears on Locations, the menu switcher, the home page, and the footer.

## Hosting
GitHub Pages from `main`, root folder. Custom domain: redpanda.business (bought at Porkbun). It's set in `CNAME` and in `DOMAIN` in `build.py`.

## Daily Google sync

`.github/workflows/google-sync.yml` runs every morning (06:17 Bangkok). It calls the Google Places API
for both cafés, saves rating, review count, weekly hours, and holiday hours to `data/google.json`,
rebuilds the pages, and commits only if something changed.

Setup: add a repository secret named `GOOGLE_PLACES_KEY` (Settings → Secrets and variables → Actions)
holding a Google Cloud API key with **Places API (New)** enabled. Run it any time from the Actions tab
("Daily Google sync" → Run workflow). Without the secret the job does nothing and the site keeps the
numbers written in `build.py`.
