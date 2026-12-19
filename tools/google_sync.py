"""Pull each café's Google rating, review count, and opening hours into data/google.json.

Runs daily from .github/workflows/google-sync.yml. Needs the GOOGLE_PLACES_KEY secret
(a Google Cloud API key with "Places API (New)" turned on).

Run by hand:  GOOGLE_PLACES_KEY=... python3 tools/google_sync.py
"""
import datetime, json, os, sys, urllib.request

KEY = os.environ.get('GOOGLE_PLACES_KEY', '').strip()
OUT = 'data/google.json'
# How to find each café the first time; the place id is then saved and reused.
SEARCH = {
    'cmu': 'Red Panda Cafè (CNX) 100/70-71 Huay Kaew Road Chiang Mai',
    'santitham': 'Red Panda Cafe (Santitham) 34/5 Hussadhisawee Rd Chiang Mai',  # the café's own listing, not the hostel's
}
FIELDS = 'id,displayName,rating,userRatingCount,regularOpeningHours,currentOpeningHours'


def call(url, body=None, mask=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 method='POST' if body else 'GET')
    req.add_header('X-Goog-Api-Key', KEY)
    req.add_header('Content-Type', 'application/json')
    if mask:
        req.add_header('X-Goog-FieldMask', mask)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def hm(p):
    return f'{p.get("hour", 0):02d}:{p.get("minute", 0):02d}'


def weekly(periods):
    """Google day 0 = Sunday. Ours: index 0 = Monday ... 6 = Sunday."""
    days = [None] * 7
    for p in periods or []:
        o, c = p.get('open'), p.get('close')
        if not o:
            continue
        i = (o['day'] + 6) % 7
        close = hm(c) if c else '23:59'
        if close == '00:00':
            close = '23:59'
        if days[i]:
            days[i] = [min(days[i][0], hm(o)), max(days[i][1], close)]
        else:
            days[i] = [hm(o), close]
    return days


def special(cur, regular):
    """Dates in the coming week whose hours differ from the usual week (holidays, closures)."""
    out = {}
    if not cur:
        return out
    by_date = {}
    for p in cur.get('periods', []):
        o, c = p.get('open'), p.get('close')
        if not o or 'date' not in o:
            continue
        d = o['date']
        key = f'{d["year"]:04d}-{d["month"]:02d}-{d["day"]:02d}'
        close = hm(c) if c else '23:59'
        by_date[key] = [hm(o), '23:59' if close == '00:00' else close]
    for sd in cur.get('specialDays', []):
        d = sd['date']
        key = f'{d["year"]:04d}-{d["month"]:02d}-{d["day"]:02d}'
        h = by_date.get(key)
        wd = datetime.date(d['year'], d['month'], d['day']).weekday()
        if h != regular[wd]:
            out[key] = h  # None = closed that day
    return out


def main():
    if not KEY:
        print('GOOGLE_PLACES_KEY is not set; nothing to do.')
        return 0
    data = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for bid, query in SEARCH.items():
        entry = data.get(bid, {})
        try:
            pid = entry.get('place_id')
            if not pid:
                res = call('https://places.googleapis.com/v1/places:searchText',
                           {'textQuery': query, 'languageCode': 'en'}, 'places.id,places.displayName')
                pid = res['places'][0]['id']
            d = call(f'https://places.googleapis.com/v1/places/{pid}?languageCode=en', mask=FIELDS)
        except Exception as e:  # keep yesterday's numbers if Google is unreachable
            print(f'{bid}: skipped ({e})')
            continue
        regular = weekly((d.get('regularOpeningHours') or {}).get('periods'))
        before = {k: v for k, v in entry.items() if k != 'updated'}
        entry.update(
            place_id=pid,
            name=(d.get('displayName') or {}).get('text', ''),
            rating=f'{d["rating"]:.1f}' if 'rating' in d else entry.get('rating'),
            reviews=str(d.get('userRatingCount', entry.get('reviews', ''))),
            hours=regular if any(regular) else entry.get('hours'),
            special=special(d.get('currentOpeningHours'), regular),
        )
        if {k: v for k, v in entry.items() if k != 'updated'} != before or 'updated' not in entry:
            entry['updated'] = datetime.datetime.utcnow().strftime('%Y-%m-%d')  # only changes when Google's data does
        data[bid] = entry
        print(f'{bid}: {entry["name"]} · {entry["rating"]} from {entry["reviews"]} · {entry["hours"]} · special {entry["special"]}')
    os.makedirs('data', exist_ok=True)
    with open(OUT, 'w') as f:
        json.dump(data, f, ensure_ascii=False, indent=2, sort_keys=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
