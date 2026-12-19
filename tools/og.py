"""Make 1200x630 share images (images/og/share-*.jpg) in the Fusion Center card style.

Run from the repo root:  python3 tools/og.py
Needs: playwright + a Chrome, and the site served at http://localhost:8766 (python3 -m http.server 8766).
"""
import asyncio, os, sys
from playwright.async_api import async_playwright

BASE = 'http://localhost:8766/'
FONTS = sys.argv[1] if len(sys.argv) > 1 else ''  # optional @font-face css file for offline fonts

C = dict(yellow='#F4C21B', orange='#E8641E', brick='#8D1711', char='#1E1E21', leaf='#2E5B3A', cream='#FFF6EA')

# (file, bg, headline html, pill, watermark, photos [(img, label)], cutouts)
CARDS = [
    ('index', 'yellow', 'Burgers, coffee &amp; a <mark>free game room</mark>', 'Across from Chiang Mai University', 'REDPANDA',
     [('photos/mural-cheers-sm', ''), ('photos/interior-hall-sm', ''), ('photos/krapow-top-sm', '')], []),
    ('menu', 'orange', 'Burgers, matcha &amp; <mark>sodas</mark>', 'Burger sets from ฿225', 'MENU',
     [], ['menu/strawberry-matcha', 'menu/red-panda-burst', 'menu/khao-soi']),
    ('specials', 'brick', 'What’s on <mark>right now</mark>', 'Seasonal drinks · burger sets · vouchers', 'SPECIALS',
     [('hostel/cafe-christmas-sm', 'Christmas drinks'), ('photos/krapow-top-sm', 'Burger sets'), ('photos/lemon-soda-gameroom-sm', 'Free game room')], []),
    ('spaces', 'leaf', 'Play, study &amp; <mark>meet</mark>', 'Free game room · Glass Room from ฿175/hr', 'ROOMS',
     [('photos/switch-sm', 'Game room'), ('photos/pingpong-serve-sm', 'Ping pong'), ('photos/interior-slide-sm', 'The slide')], []),
    ('shop', 'yellow', 'Take a red panda <mark>home</mark>', 'Plushies · bags · coffee beans · vouchers', 'SHOP',
     [('shop/merch-slide-sm', ''), ('shop/fluffy-plush-sm', 'Plush'), ('shop/coffee-bag-sm', 'Coffee beans')], []),
    ('reviews', 'char', '5.0 stars on <mark>Google</mark>', '350 reviews · Best Western Food 2026/27', 'REVIEWS',
     [('photos/storefront-trio-sm', ''), ('photos/student-front-sm', ''), ('photos/mural-friends-sm', '')], []),
    ('locations', 'orange', 'Two cafés in <mark>Chiang Mai</mark>', 'Across from CMU · at Red Panda Hostel', 'CAFÉS',
     [('photos/storefront-trio-sm', 'CMU'), ('hostel/cafe-christmas-sm', 'Santitham'), ('photos/interior-counter-sm', '')], []),
    ('photos', 'leaf', 'Inside <mark>Red Panda</mark>', 'Plants, a slide, and good coffee', 'PHOTOS',
     [('photos/interior-lounge-sm', ''), ('photos/mural-cheers-sm', ''), ('photos/interior-hall-sm', '')], []),
]

def card_html(bg, head, pill, wm, photos, cuts):
    light = bg in ('yellow',)
    fg = C['char'] if light else '#fff'
    mark_bg, mark_fg = (C['char'], '#fff') if light else (C['yellow'], C['char'])
    pill_bg, pill_fg = (C['char'], '#fff') if light else ('#fff', C['char'])
    if bg == 'char':
        pill_bg, pill_fg = C['yellow'], C['char']
    pos = [(640, 40, -4, 300, 220), (920, 70, 5, 250, 190), (700, 300, 3, 300, 260)]
    pics = ''.join(
        f'<figure style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({r}deg)"><img src="{BASE}images/{p}.jpg">'
        + (f'<figcaption>{lab}</figcaption>' if lab else '') + '</figure>'
        for (p, lab), (x, y, r, w, h) in zip(photos, pos))
    cpos = [(650, 96, 215, 1), (985, 96, 205, 1), (770, 52, 340, 2)]  # left, bottom, width, layer: all stand on the same table line
    cut = ''.join(f'<img class="cut" src="{BASE}images/{c}.webp" style="left:{x}px;bottom:{y}px;width:{w}px;z-index:{z}">' for c, (x, y, w, z) in zip(cuts, cpos))
    if cuts: cut = '<div class="table"></div>' + cut
    logo = 'logo-red-panda.png'
    return f'''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Bowlby+One&family=Albert+Sans:wght@600;800&display=swap" rel="stylesheet">
<style>{open(FONTS).read() if FONTS else ''}
*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:{C[bg]};color:{fg};font-family:'Albert Sans',sans-serif;position:relative}}
.wm{{position:absolute;left:-20px;bottom:-70px;font:400 250px/1 'Bowlby One';color:{fg};opacity:.07;letter-spacing:-4px;white-space:nowrap}}
.logo{{position:absolute;left:60px;top:52px;background:#fff;border-radius:18px;padding:12px 20px}}
.logo img{{height:58px;display:block}}
h1{{position:absolute;left:60px;top:170px;width:560px;font:400 62px/1.2 'Bowlby One';letter-spacing:-1px}}
mark{{background:{mark_bg};color:{mark_fg};padding:0 12px 2px;border-radius:10px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.pill{{position:absolute;left:60px;bottom:64px;background:{pill_bg};color:{pill_fg};font-weight:800;font-size:23px;padding:12px 22px;border-radius:999px}}
figure{{position:absolute;background:#fff;padding:9px;border-radius:18px;box-shadow:0 14px 34px rgba(0,0,0,.28)}}
figure img[src*=mural],figure img[src*=storefront]{{object-position:50% 85%}}
figure img{{width:100%;height:100%;object-fit:cover;border-radius:11px;display:block}}
figcaption{{position:absolute;left:22px;bottom:22px;background:{C['char']};color:#fff;font-weight:800;font-size:17px;padding:6px 13px;border-radius:999px}}
.cut{{position:absolute;filter:drop-shadow(0 18px 16px rgba(0,0,0,.28))}}
.table{{position:absolute;left:600px;right:-20px;bottom:0;height:120px;background:rgba(0,0,0,.12);border-radius:40px 0 0 0}}
</style></head><body>
<div class="wm">{wm}</div>
<div class="logo"><img src="{BASE}images/logos/{logo}"></div>
<h1>{head}</h1>
<div class="pill">{pill}</div>
{pics}{cut}
</body></html>'''

async def main():
    os.makedirs('images/og', exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1200, 'height': 630})
        if FONTS:
            await pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
        for name, bg, head, pill, wm, photos, cuts in CARDS:
            await pg.set_content(card_html(bg, head, pill, wm, photos, cuts), wait_until='networkidle')
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'images/og/share-{name}.jpg', type='jpeg', quality=86)
            print('made', name)
        await b.close()

asyncio.run(main())
