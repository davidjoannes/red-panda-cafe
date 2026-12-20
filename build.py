# Builds the Red Panda Café website (static pages for GitHub Pages).
# Edit the facts below or menu_data.py, then run:  python3 build.py
import html, os, json
from menu_data import CATS, MENUS, SHOP

OUT = os.path.dirname(os.path.abspath(__file__))
VER = '20261220c'
DOMAIN = 'https://redpanda.business'  # used for share links and canonical URLs
SHOW_PRICES = True       # set False to hide prices on the menu

def t(en, th):
    return f'<span lang="en">{en}</span><span lang="th">{th}</span>'

def esc(s):
    return html.escape(s, quote=True)

# ---------------------------------------------------------------- branches
# Add a new Red Panda here and it appears on Locations, the menu switcher, the footer, and the home page.
# hours: Mon..Sun, each [open, close] in 24h text, or None when closed.
BRANCHES = [
    dict(
        id='cmu', menu='cmu', status='open',
        en='Red Panda Café · CMU', th='เรดแพนด้าคาเฟ่ · มช.',
        short_en='Across from CMU', short_th='ตรงข้าม มช.',
        area_en='Huay Kaew Road, Chiang Mai', area_th='ถนนห้วยแก้ว เชียงใหม่',
        addr_en='100/70-71 Huay Kaew Road, Chang Phueak, Mueang Chiang Mai 50300. Across the road from Chiang Mai University, in the Fusion Center.',
        addr_th='100/70-71 ถนนห้วยแก้ว ต.ช้างเผือก อ.เมืองเชียงใหม่ 50300 ตรงข้ามมหาวิทยาลัยเชียงใหม่ ในอาคารฟิวชั่นเซ็นเตอร์',
        about_en='Our flagship: three floors with burgers and coffee downstairs, co-working rooms, a free game room with a slide, and a mural you can see from the street.',
        about_th='สาขาหลัก สามชั้น มีเบอร์เกอร์และกาแฟชั้นล่าง ห้องทำงาน ห้องเกมฟรีพร้อมสไลเดอร์ และภาพวาดผนังที่มองเห็นได้จากถนน',
        hours=[['09:00', '20:00']] * 6 + [None],
        hours_note_en='Last orders 7:30 PM. Closed Sundays.', hours_note_th='รับออเดอร์สุดท้าย 19:30 น. ปิดวันอาทิตย์',
        phone='+66 92 409 2704', tel='+66924092704', email='redpanda.cnx@gmail.com',
        maps='https://maps.app.goo.gl/kydpeEmPuFSHrFXv5',
        embed='https://maps.google.com/maps?q=18.8089178,98.953815&z=17&hl=en&output=embed',
        grab='https://r.grab.com/o/NpmogwjZ',
        ig='https://www.instagram.com/redpanda.cnx', fb='https://www.facebook.com/redpanda.cnx', tt='https://www.tiktok.com/@redpandacafe_cnx',
        rating='5.0', reviews='350',
        photo='photos/storefront-trio', feats=[('Burgers', 'เบอร์เกอร์'), ('Free game room', 'ห้องเกมฟรี'), ('Co-working', 'โคเวิร์กกิ้ง'), ('GrabFood delivery', 'สั่งผ่าน GrabFood')],
    ),
    dict(
        id='santitham', menu='hostel', status='open',
        en='Red Panda Café · Santitham', th='เรดแพนด้าคาเฟ่ · สันติธรรม',
        short_en='At Red Panda Hostel', short_th='ที่เรดแพนด้าโฮสเทล',
        area_en='Hussadhisawee Road, Chiang Mai', area_th='ถนนหัสดิเสวี เชียงใหม่',
        addr_en='34/5 Hussadhisawee Road, Si Phum, Mueang Chiang Mai 50200. At Red Panda Hostel near Chiang Mai Old City, across from Wat Santitham.',
        addr_th='34/5 ถนนหัสดิเสวี ต.ศรีภูมิ อ.เมืองเชียงใหม่ 50200 ที่เรดแพนด้าโฮสเทล ใกล้เมืองเก่าเชียงใหม่ ตรงข้ามวัดสันติธรรม',
        about_en='A small, calm café at our hostel near the Old City, on the other side of town from the CMU café. Specialty coffee, homemade sodas, cakes, and the breakfast our guests keep writing about.',
        about_th='คาเฟ่เล็กๆ เงียบสงบ ที่โฮสเทลของเรา ใกล้เมืองเก่า คนละที่กับสาขามช. กาแฟพิเศษ โซดาโฮมเมด เค้ก และอาหารเช้าที่แขกพูดถึง',
        hours=[['09:00', '16:00']] * 5 + [None, None],
        hours_note_en='Hostel guests get breakfast every day.', hours_note_th='ผู้เข้าพักโฮสเทลรับอาหารเช้าทุกวัน',
        phone='', tel='', email='redpandahostel@gmail.com',
        maps='https://maps.app.goo.gl/93bPWGRK7kcnpus56',
        embed='https://maps.google.com/maps?q=Red+Panda+Hostel+%26+Cafe,+34/5+Hussadhisawee+Rd,+Si+Phum,+Chiang+Mai&z=17&hl=en&output=embed',
        grab='',
        ig='https://www.instagram.com/redpanda_hostel', fb='https://www.facebook.com/redpandahostel',
        rating='4.8', reviews='18', site='https://redpandahostel.com',
        photo='hostel/cafe-christmas', feats=[('Specialty coffee', 'กาแฟพิเศษ'), ('Homemade sodas', 'โซดาโฮมเมด'), ('Cakes', 'เค้ก'), ('Near the Old City', 'ใกล้เมืองเก่า')],
    ),
    # Future branch example: copy a block above, set status='soon' to show it as "coming soon".
]
# Daily Google sync (tools/google_sync.py) writes data/google.json; its numbers win over the ones above.
if os.path.exists('data/google.json'):
    _g = json.load(open('data/google.json'))
    for _b in BRANCHES:
        _x = _g.get(_b['id'], {})
        for _k in ('rating', 'reviews', 'hours'):
            if _x.get(_k):
                _b[_k] = _x[_k]
        _b['special'] = _x.get('special', {})
MAIN = BRANCHES[0]

BOOK = 'https://thefusion.center/book'
SPACES_URL = 'https://thefusion.center/spaces'
GRAB_W = '<img class="grab" src="images/logos/grab-white.png" alt="Grab" width="300" height="104">'
GRAB_G = '<img class="grab" src="images/logos/grab-green.png" alt="Grab" width="300" height="104">'
FUSION_RP = 'https://thefusion.center/redpanda'

# ---------------------------------------------------------------- specials
# Shown on the home page and the Specials page. 'until' (YYYY-MM-DD) hides a special after that day.
PROMOS = [
    dict(id='xmas', until='2027-01-05', color='brick', where='cmu', img='photos/lemon-soda-gameroom',
         en='Christmas drinks are back', th='เมนูคริสต์มาสกลับมาแล้ว',
         d_en='Christmas Fizz (green apple and strawberry soda), Mint White Mocha, and Mint Cocoa. Only through the holidays.',
         d_th='คริสต์มาสฟิซ (โซดาแอปเปิ้ลเขียวและสตรอว์เบอร์รี่) มินต์ไวท์มอคค่า และมินต์โกโก้ เฉพาะช่วงเทศกาล',
         tag_en='From ฿65', tag_th='เริ่มต้น ฿65', cta_en='See seasonal drinks', cta_th='ดูเมนูตามฤดูกาล', href='menu.html#season'),
    dict(id='sets', until='', color='orange', where='cmu', img='photos/krapow-top',
         en='Make it a set', th='จัดเป็นเซ็ต',
         d_en='Any burger plus crinkle fries and a Coke, Coke Zero, Sprite, or water. Sets start at ฿225.',
         d_th='เบอร์เกอร์ทุกแบบ พร้อมเฟรนช์ฟรายส์และโค้ก โค้กซีโร่ สไปรท์ หรือน้ำเปล่า เซ็ตเริ่มต้น ฿225',
         tag_en='Fries + drink', tag_th='ฟรายส์ + เครื่องดื่ม', cta_en='See burger sets', cta_th='ดูเซ็ตเบอร์เกอร์', href='menu.html#sets'),
    dict(id='game', until='', color='char', where='cmu', img='photos/switch',
         en='The game room is free', th='ห้องเกมเล่นฟรี',
         d_en='Third floor: Nintendo Switch, ping pong, a slide, and shelves of board games. Free with your order. Groups can book it.',
         d_th='ชั้น 3 มี Nintendo Switch ปิงปอง สไลเดอร์ และบอร์ดเกมเพียบ เล่นฟรีเมื่อสั่งเครื่องดื่ม จองเป็นกลุ่มได้',
         tag_en='Free', tag_th='ฟรี', cta_en='Book for a group', cta_th='จองสำหรับกลุ่ม', href=SPACES_URL),
    dict(id='students', until='', color='leaf', where='cmu', img='photos/laptop-window',
         en='Student study room, ฿100 an hour', th='ห้องติวนักศึกษา ชั่วโมงละ ฿100',
         d_en='The Glass Room is ฿175 an hour, or ฿100 for students. Quiet, cold A/C, fast WiFi, and drinks from downstairs.',
         d_th='ห้องกระจกชั่วโมงละ ฿175 นักศึกษาเหลือ ฿100 เงียบ แอร์เย็น WiFi เร็ว สั่งเครื่องดื่มจากชั้นล่างได้',
         tag_en='Students', tag_th='นักศึกษา', cta_en='Book the Glass Room', cta_th='จองห้องกระจก', href=SPACES_URL),
    dict(id='voucher', until='', color='yellow', where='all', img='',
         en='Give a Red Panda gift voucher', th='บัตรของขวัญเรดแพนด้า',
         d_en='Vouchers for ฿150, ฿800, or ฿1,000, sold at the counter. Good for food, drinks, and merch.',
         d_th='บัตรของขวัญ ฿150 ฿800 หรือ ฿1,000 ซื้อได้ที่เคาน์เตอร์ ใช้ได้กับอาหาร เครื่องดื่ม และสินค้า',
         tag_en='Gift', tag_th='ของขวัญ', cta_en='See the shop', cta_th='ดูร้านค้า', href='shop.html'),
]

# ---------------------------------------------------------------- reviews (Google Maps, copied Dec 19, 2026)
REVIEWS = [
    ('Emily Berlin', 'cmu', 'Delicious coffee, friendly barista, beautiful atmosphere! Such a unique and stunning, yet playful, space. My husband and I tried their specialty burger flavors, and they were both incredible!'),
    ('Amy Rhodes', 'cmu', 'The Khao soi burger really impressed me! I couldn’t believe how much it actually tasted like the famous Northern Thai noodle dish… The place has a lot of seating and is also a great place for studying or meetings.'),
    ('Yannick S.', 'cmu', 'Really nice and chilled cafe… Above they have a co-working area which you can book and a game room with Nintendo Switch, ping pong table, board games etc. Staff is very friendly, prices are totally ok.'),
    ('Chris McIntosh', 'cmu', 'If you’re looking for the best hamburgers in Thailand, Red Panda is unbeatable. The patties are juicy, packed with flavor, and cooked exactly right. Fresh toppings, great buns, and amazing service.'),
    ('Daniel Konold', 'cmu', 'I love red pandas! And to have a fun cafe and game room around the theme is right up my alley. Good tables to get work done with fast WiFi. Oh, and my Orange Americano drink was delicious.'),
    ('Don Caguiat', 'cmu', 'I just dropped by for a quick caffeine fix, but ended up staying much longer than planned… I tried their iced caramel macchiato and iced es-yen and it was amazing, not too sweet, and you could still taste the espresso.'),
    ('Lauren Braatz', 'cmu', 'Great burger and great space! My friend and I tried the khao soi and pad gra pao burger and it was such a great blend of flavors! I’ve never tasted anything like this and it was delicious!'),
    ('Tanapa Palmer', 'cmu', 'I rent a space for gathering with my old friends, a group of around 20 people, and it was an unforgettable experience… We got drinks and brownies which were absolutely delicious!'),
    ('Ai Kar Pao', 'cmu', 'It’s an awesome place for University students where we can play game for free and the coffee menus are great. Above all all the staff are really friendly.'),
    ('Anna Webel', 'cmu', 'From the moment you walk in, Red Panda has a captivating environment! It is calm, peaceful, and a very good spot to hangout. The food is delicious and everyone there is so friendly. And don’t even get me started on the slide!!!'),
    ('Jared Lenhart', 'cmu', 'Best local burgers in Chiangmai, chill spot, free WiFi, good coffee, great people. You won’t be disappointed.'),
    ('Phumiphat Thammueanyong', 'cmu', 'Good vibes. I went here a couple of times and have never had a bad experience. Highly recommend.'),
    ('Allie Rains', 'santitham', 'Such wonderful service! I have so many good things to say about it! It feels like home away from home and the coffee is delicious!'),
    ('Kaya', 'santitham', 'It’s not just a hostel, it also doubles as a café, and their coffee and drinks are truly delightful.'),
    ('Breanna G.', 'santitham', 'The hostel staff were absolutely amazing… Breakfast was yummy; the home-made sodas were my favorite.'),
    ('Karen N.', 'santitham', 'Such a lovely staff. The breakfast was really yummy… There’s a cafe with yummy coffee and matcha! I will come back definitely.'),
]

# Signature drinks and burgers (cut-out photos on their own colors)
SIGS = [
    ('khao-soi', '#F2B12E', 'Khao Soi Burger', 'ข้าวซอยเบอร์เกอร์', 'Northern Thai curry on a burger. Our best seller.', 'แกงข้าวซอยบนเบอร์เกอร์ ขายดีที่สุด'),
    ('krapow', '#2E5B3A', 'Krapow Burger', 'กะเพราเบอร์เกอร์', 'Holy basil heat, crispy basil on top.', 'เผ็ดหอมกะเพรา ใบกะเพรากรอบด้านบน'),
    ('double-cheese', '#8D1711', 'Double Cheese', 'ดับเบิลชีส', 'Two patties, two slices. No notes.', 'เนื้อสองชั้น ชีสสองแผ่น'),
    ('orange-americano', '#E8641E', 'Orange Americano', 'อเมริกาโน่ส้ม', 'Espresso floated on fresh orange juice.', 'เอสเพรสโซบนน้ำส้มคั้น'),
    ('red-panda-burst', '#C8243B', 'Red Panda Burst', 'เรดแพนด้าเบิร์สต์', 'Berry tea, lime, and a lot of fizz.', 'ชาเบอร์รี่ มะนาว และโซดาซ่าๆ'),
    ('strawberry-matcha', '#7FA65A', 'Strawberry Matcha', 'สตรอว์เบอร์รี่มัทฉะ', 'Yame matcha over strawberry milk.', 'มัทฉะยาเมะบนนมสตรอว์เบอร์รี่'),
    ('thai-tea-cocoa', '#7A3E22', 'Thai Tea Cocoa', 'ชาไทยโกโก้', 'Thai tea, cocoa, whipped cream.', 'ชาไทย โกโก้ วิปครีม'),
    ('blue-paradise', '#1F6FC5', 'Blue Lemon Soda', 'บลูเลมอนโซดา', 'Blue, cold, and very photogenic.', 'สีฟ้า เย็นฉ่ำ ถ่ายรูปสวย'),
]

GALLERY = [
    ('photos/mural-cheers', 'Students raising drinks under the Red Panda mural', 'cmu'),
    ('photos/krapow-burger', 'Krapow burger with crinkle fries', 'food'),
    ('photos/switch', 'Playing Nintendo Switch in the game room', 'cmu'),
    ('photos/orange-americano', 'Orange Americano in a Red Panda cup', 'drinks'),
    ('photos/storefront-trio', 'Three students outside the Red Panda storefront', 'cmu'),
    ('photos/grill', 'Smashing patties on the grill', 'food'),
    ('photos/matcha-plants', 'Iced matcha latte on a glass table', 'drinks'),
    ('photos/pingpong', 'Ping pong in the game room', 'cmu'),
    ('photos/bacon-burger', 'Bacon cheeseburger', 'food'),
    ('photos/laptop-window', 'Studying by the window with an iced latte', 'cmu'),
    ('photos/strawberry-matcha-study', 'Strawberry matcha on a study table', 'drinks'),
    ('photos/mural-friends', 'Friends walking past the mural', 'cmu'),
    ('photos/croissants', 'Butter and ham-and-cheese croissants', 'food'),
    ('photos/student-front', 'Student with an iced matcha outside', 'cmu'),
    ('photos/lemon-soda-gameroom', 'Lemon honey soda in the game room', 'drinks'),
    ('photos/pingpong-serve', 'Serving at the ping pong table', 'cmu'),
    ('photos/krapow-top', 'Krapow burger from above', 'food'),
    ('photos/mural-solo', 'Posing in front of the mural', 'cmu'),
    ('photos/student-matcha-sign', 'Student under the Red Panda sign', 'cmu'),
    ('hostel/cafe-christmas', 'Drinks by the Christmas tree at the Santitham café', 'santitham'),
    ('hostel/breakfast-table', 'Breakfast with friends at the Santitham café', 'santitham'),
    ('hostel/barista', 'Barista at the Santitham café', 'santitham'),
    ('hostel/iced-coffee', 'Iced coffee with honey', 'drinks'),
    ('hostel/exterior-sign', 'Red Panda sign at the hostel', 'santitham'),
]

# ---------------------------------------------------------------- shared pieces
NAV = [('menu', 'Menu', 'เมนู'), ('specials', 'Specials', 'โปรโมชั่น'), ('spaces', 'Spaces', 'พื้นที่'),
       ('shop', 'Shop', 'ร้านค้า'), ('reviews', 'Reviews', 'รีวิว'), ('locations', 'Locations', 'สาขา')]

STAR = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1.5l2.6 5.5 6 .8-4.4 4.1 1.1 5.9L10 15l-5.3 2.8 1.1-5.9L1.4 7.8l6-.8z"/></svg>'
GOOGLE_G = '<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>'

def img(name, alt, cls='', eager=False, sm=True):
    src = f'images/{name}{"-sm" if sm else ""}.jpg'
    c = f' class="{cls}"' if cls else ''
    return f'<img src="{src}" alt="{esc(alt)}"{c} loading="{"eager" if eager else "lazy"}" decoding="async">'

def hours_text(b, lang='en'):
    days_en = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    days_th = ['จ.', 'อ.', 'พ.', 'พฤ.', 'ศ.', 'ส.', 'อา.']
    days = days_en if lang == 'en' else days_th
    groups = []
    for i, h in enumerate(b['hours']):
        if groups and groups[-1][2] == h:
            groups[-1][1] = i
        else:
            groups.append([i, i, h])
    out = []
    for a, z, h in groups:
        if h is None: continue
        d = days[a] if a == z else f'{days[a]}–{days[z]}'
        if lang == 'en':
            def f(x):
                hh, mm = map(int, x.split(':')); s = 'AM' if hh < 12 else 'PM'; hh = hh % 12 or 12
                return f'{hh}{":%02d" % mm if mm else ""} {s}'
            out.append(f'{d} {f(h[0])}–{f(h[1])}')
        else:
            out.append(f'{d} {h[0]}–{h[1]} น.')
    return ', '.join(out)

def open_badge(b):
    return f'<span class="open-badge" data-hours=\'{json.dumps(b["hours"])}\' data-special=\'{json.dumps(b.get("special") or {})}\'><i></i><span class="ob-t">{t("Hours", "เวลาเปิด")}</span></span>'

def page(slug, title, desc, body, og=None, extra_js=''):
    og = f'og/share-{slug}'
    nav = '\n'.join(
        f'<a href="{s}.html"{" aria-current=\"page\"" if s == slug else ""}>{t(en, th)}</a>' for s, en, th in NAV)
    canon = f'{DOMAIN}/{"" if slug == "index" else slug + ".html"}' if DOMAIN else ''
    ogimg = f'{DOMAIN}/images/{og}.jpg' if DOMAIN else f'images/{og}.jpg'
    return f'''<!doctype html>
<html lang="en" data-lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Website for Red Panda Café, a burger and coffee café across from Chiang Mai University with a second café at Red Panda Hostel. Visitors browse the full menu with prices for each café, current specials, the free game room and study rooms, merch, Google reviews, and maps. Brick red, panda orange, and charcoal with chunky display type, English and Thai.">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Red Panda Café">
<meta property="og:image" content="{ogimg}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
{f'<link rel="canonical" href="{canon}">' if canon else ''}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#8D1711">
<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="assets/favicon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bowlby+One&family=Albert+Sans:wght@400;500;600;700;800&family=Kanit:wght@600;700;800&family=Anuphan:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/cafe.css?v={VER}">
{SCHEMA if slug == 'index' else ''}
</head>
<body class="pg-{slug}">
<a href="#main" class="skip">{t("Skip to content", "ข้ามไปที่เนื้อหา")}</a>
<header class="hdr">
<div class="wrap hdr-in">
<a href="./" class="logo" aria-label="Red Panda Café home"><img src="images/logos/logo-red-panda.png" alt="Red Panda" width="600" height="182"></a>
<nav class="nav" id="nav" aria-label="Main">
{nav}
</nav>
<div class="hdr-act">
<button type="button" class="lang-btn" aria-label="เปลี่ยนเป็นภาษาไทย">ไทย</button>
<a href="{MAIN['grab']}" class="btn btn-brick hdr-order" target="_blank" rel="noopener">{t("Order on", "สั่งผ่าน")} {GRAB_W}</a>
<button type="button" class="menu-btn" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span></span><span></span><span></span></button>
</div>
</div>
</header>
<main id="main">
{body}
</main>
{footer()}
<div class="lb" hidden><button type="button" class="lb-x" aria-label="Close">×</button><button type="button" class="lb-prev" aria-label="Previous photo">‹</button><img alt=""><button type="button" class="lb-next" aria-label="Next photo">›</button></div>
<script src="assets/cafe.js?v={VER}"></script>
{extra_js}
</body>
</html>
'''

SCHEMA = '<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "CafeOrCoffeeShop", "name": "Red Panda Café",
    "servesCuisine": ["Burgers", "Coffee", "Thai"], "priceRange": "฿50–฿325",
    "award": "Best Western Food in Chiang Mai, Chiang Mai Local Awards 2026/27",
    "sameAs": [MAIN['ig'], MAIN['fb'], MAIN['tt']],
    "department": [{"@type": "CafeOrCoffeeShop", "name": b['en'].replace(' · ', ' – '), **({"telephone": b['tel']} if b['tel'] else {}),
                    "address": {"@type": "PostalAddress", "streetAddress": b['addr_en'].split('. ')[0], "addressLocality": "Chiang Mai", "addressCountry": "TH"},
                    "aggregateRating": {"@type": "AggregateRating", "ratingValue": b['rating'], "reviewCount": b['reviews']}} for b in BRANCHES if b['status'] == 'open'],
}, ensure_ascii=False) + '</script>'

def footer():
    cols = ''.join(f'''<div class="f-br">
<h3>{t(b["en"], b["th"])}</h3>
<p>{t(b["addr_en"].split(". ")[0], b["addr_th"].split(" ตรงข้าม")[0].split(" ที่เรดแพนด้า")[0])}</p>
<p>{t(hours_text(b, "en"), hours_text(b, "th"))}</p>
<p>{(f'<a href="tel:{b["tel"]}">' + t("Call", "โทร") + '</a> · ') if b["phone"] else ''}<a href="{b["maps"]}" target="_blank" rel="noopener">{t("Map", "แผนที่")}</a></p>
</div>''' for b in BRANCHES if b['status'] == 'open')
    links = ''.join(f'<a href="{s}.html">{t(en, th)}</a>' for s, en, th in NAV) + f'<a href="photos.html">{t("Photos", "รูปภาพ")}</a>'
    return f'''<footer class="ftr">
<div class="tail" aria-hidden="true"></div>
<div class="wrap ftr-in">
<div class="f-brand">
<img src="images/logos/logo-red-panda-sticker.png" alt="Red Panda" width="628" height="210">
<p>{t("Burgers, coffee, and a place to belong in Chiang Mai.", "เบอร์เกอร์ กาแฟ และที่ที่คุณเป็นส่วนหนึ่ง ในเชียงใหม่")}</p>
<div class="soc"><a href="{MAIN["ig"]}" target="_blank" rel="noopener">Instagram</a><a href="{MAIN["fb"]}" target="_blank" rel="noopener">Facebook</a><a href="{MAIN["tt"]}" target="_blank" rel="noopener">TikTok</a><a href="{MAIN["grab"]}" target="_blank" rel="noopener" class="soc-grab">{GRAB_W}<span>Food</span></a></div>
</div>
<div class="f-locs">{cols}</div>
<nav class="f-links" aria-label="Footer">{links}<a href="https://redpandahostel.com" target="_blank" rel="noopener">{t("Red Panda Hostel", "เรดแพนด้าโฮสเทล")}</a><a href="https://thefusion.center" target="_blank" rel="noopener">{t("The Fusion Center", "ฟิวชั่นเซ็นเตอร์")}</a></nav>
</div>
<p class="copy wrap">© 2026 Fusion Global Co., Ltd. {t("Red Panda Café, Chiang Mai.", "เรดแพนด้าคาเฟ่ เชียงใหม่")}</p>
</footer>'''

def quote(r, hidden=False):
    name, bid, text = r
    b = next(x for x in BRANCHES if x['id'] == bid)
    return f'''<figure class="q"{' aria-hidden="true"' if hidden else ''}><div class="q-stars" aria-label="5 stars">{STAR * 5}</div><blockquote>{esc(text)}</blockquote>
<figcaption><b>{esc(name)}</b><span>{GOOGLE_G}{t("Google review · " + b["short_en"], "รีวิว Google · " + b["short_th"])}</span></figcaption></figure>'''

def promo_card(p, big=False):
    pic = f'<div class="pr-pic">{img(p["img"], p["en"])}</div>' if p['img'] else '<div class="pr-pic pr-voucher" aria-hidden="true"><span>฿1,000</span><span>฿800</span><span>฿150</span></div>'
    ext = p['href'].startswith('http')
    return f'''<article class="pr pr-{p["color"]}" data-until="{p["until"]}">
{pic}
<div class="pr-body">
<span class="pr-tag">{t(p["tag_en"], p["tag_th"])}</span>
<h3>{t(p["en"], p["th"])}</h3>
<p>{t(p["d_en"], p["d_th"])}</p>
<a class="pr-cta" href="{p["href"]}"{' target="_blank" rel="noopener"' if ext else ''}>{t(p["cta_en"], p["cta_th"])}</a>
</div></article>'''

def sig_strip():
    cards = ''.join(f'''<a class="sig" href="menu.html" style="--c:{c}"><img src="images/menu/{k}.webp" alt="" loading="lazy" width="640" height="456">
<h3>{t(en, th)}</h3><p>{t(de, dt)}</p></a>''' for k, c, en, th, de, dt in SIGS)
    return f'<div class="sig-row" tabindex="0" aria-label="Signature menu">{cards}</div>'

def branch_card(b, wide=False):
    pic = img(b['photo'], b['en'], sm=not wide)
    feats = ''.join(f'<li>{t(a, c)}</li>' for a, c in b['feats'])
    soon = b['status'] == 'soon'
    acts = '' if soon else f'''<div class="row">
<a class="btn btn-brick" href="{b["maps"]}" target="_blank" rel="noopener">{t("Get directions", "นำทาง")}</a>
<a class="btn btn-line" href="menu.html?b={b["id"]}">{t("See this menu", "ดูเมนูสาขานี้")}</a>
{f'<a class="btn btn-line" href="{b["grab"]}" target="_blank" rel="noopener">{t("Order on", "สั่งผ่าน")} {GRAB_G}</a>' if b.get("grab") else ''}
</div>'''
    return f'''<article class="br{" br-wide" if wide else ""}" id="{b["id"]}">
<div class="br-pic">{pic}{'' if soon else open_badge(b)}</div>
<div class="br-body">
<h3>{t(b["en"], b["th"])}</h3>
<p class="br-addr">{t(b["addr_en"], b["addr_th"])}</p>
{f'<p class="br-about">{t(b["about_en"], b["about_th"])}</p>' if wide else ''}
<ul class="chips">{feats}</ul>
<p class="br-hours"><b>{t(hours_text(b, "en"), hours_text(b, "th"))}</b><br>{t(b["hours_note_en"], b["hours_note_th"])}</p>
<p class="br-rate">{GOOGLE_G}<b>{b["rating"]}</b>{STAR}<span>{t(f'{b["reviews"]} Google reviews', f'{b["reviews"]} รีวิวบน Google')}</span></p>
{acts}
</div></article>'''

# ---------------------------------------------------------------- pages
HERO = [  # (desktop photo or None = phone only, phone photo or None = desktop only, alt, phone focal point, desktop focal point)
    ('photos/mural-cheers', 'photos/student-front', 'Friends raising iced matcha by the Red Panda mural', '50% 30%', '50% 78%'),
    ('hostel/iced-coffee', 'photos/orange-americano', 'Iced coffee with honey in a Red Panda cup', '50% 85%', '50% 50%'),
    ('photos/interior-hall', None, 'Inside Red Panda Café under the hanging plant lamps', '', '50% 60%'),
    ('photos/krapow-top', 'photos/krapow-burger', 'Krapow burger with crinkle fries', '50% 85%', '50% 40%'),
    (None, 'photos/laptop-window', 'Studying by the window with an iced latte', '50% 80%', ''),
    (None, 'shop/merch-slide', 'Red Panda plush toys by the café slide', '50% 80%', ''),
]

def home():
    slides = ''.join(f'<picture class="{"on" if i == 0 else ""}"{" data-phone-only" if d is None else (" data-desk-only" if m is None else "")} style="--mpos:{pos};--dpos:{dp}">{f'<source media="(max-width:700px)" srcset="images/{m}.jpg">' if m else ''}<img src="images/{d or m}.jpg" alt="{esc(a)}"{" fetchpriority=\"high\"" if i == 0 else " loading=\"lazy\""}></picture>' for i, (d, m, a, pos, dp) in enumerate(HERO))
    ticker_items = [t('Christmas Fizz is here', 'คริสต์มาสฟิซมาแล้ว'), t('Burger sets come with fries and a drink', 'เซ็ตเบอร์เกอร์มาพร้อมเฟรนช์ฟรายส์และเครื่องดื่ม'),
                    t('Free game room on the third floor', 'ห้องเกมฟรีชั้น 3'), t('Students study for ฿100 an hour', 'นักศึกษาใช้ห้องติว ชั่วโมงละ ฿100'),
                    t('Delivery on GrabFood', 'สั่งเดลิเวอรีผ่าน GrabFood'), t('Gift vouchers at the counter', 'บัตรของขวัญที่เคาน์เตอร์')]
    tick = ''.join(f'<span>{x}</span><i aria-hidden="true"></i>' for x in ticker_items)
    quotes = ''.join(quote(r) for r in REVIEWS[:10])
    quotes2 = ''.join(quote(r, True) for r in REVIEWS[:10])
    promos = ''.join(promo_card(p) for p in PROMOS[:4])
    body = f'''
<section class="hero">
<div class="hero-slides">{slides}</div>
<div class="wrap hero-in">
<h1 class="h-xl">{t('Burgers, coffee, and a <mark class="hl">free game room</mark>', 'เบอร์เกอร์ กาแฟ และ<mark class="hl">ห้องเกมฟรี</mark>')}</h1>
<p class="hero-sub">{t('Across from Chiang Mai University, with a second café at Red Panda Hostel near the Old City.', 'ตรงข้ามมหาวิทยาลัยเชียงใหม่ และอีกสาขาที่เรดแพนด้าโฮสเทล ใกล้เมืองเก่า')}</p>
<div class="hero-proof">
<a class="proof" href="reviews.html">{GOOGLE_G}<b>{MAIN["rating"]}</b><span class="stars">{STAR * 5}</span><small>{t(f'{MAIN["reviews"]} Google reviews', f'{MAIN["reviews"]} รีวิว Google')}</small></a>
<span class="proof award"><b>{t("Best Western Food", "อาหารตะวันตกยอดเยี่ยม")}</b><small>{t("Chiang Mai Local Awards 2026/27", "Chiang Mai Local Awards 2026/27")}</small></span>
</div>
</div>
</section>

<nav class="quick wrap" aria-label="Quick actions">
<a class="qk qk-order" href="{MAIN["grab"]}" target="_blank" rel="noopener"><span class="qk-t"><b>{t("Order delivery", "สั่งเดลิเวอรี")}</b><span>{t("Burgers and drinks on GrabFood", "เบอร์เกอร์และเครื่องดื่มบน GrabFood")}</span></span>{GRAB_G}</a>
<a class="qk" href="menu.html"><b>{t("Full menu", "เมนูทั้งหมด")}</b><span>{t("Prices for both cafés", "ราคาของทั้งสองสาขา")}</span></a>
<a class="qk" href="{BOOK}" target="_blank" rel="noopener"><b>{t("Book a room", "จองห้อง")}</b><span>{t("Glass Room or Game Room", "ห้องกระจกหรือห้องเกม")}</span></a>
<a class="qk" href="locations.html"><b>{t("Find us", "แผนที่ร้าน")}</b><span class="qk-open">{open_badge(MAIN)}</span></a>
</nav>

<div class="ticker" aria-label="Today at Red Panda"><div class="ticker-track">{tick}{tick}</div></div>

<section class="sec">
<div class="wrap">
<div class="sec-head"><h2 class="h-lg">{t('What’s <mark class="hl">on</mark> right now', 'โปรโมชั่น<mark class="hl">ตอนนี้</mark>')}</h2>
<a href="specials.html" class="btn btn-line">{t("All specials", "โปรโมชั่นทั้งหมด")}</a></div>
<div class="pr-grid">{promos}</div>
</div>
</section>

<section class="sec sec-char">
<div class="wrap">
<div class="sec-head"><h2 class="h-lg">{t('The ones people <mark class="hl">come back</mark> for', 'เมนูที่ทำให้<mark class="hl">กลับมาอีก</mark>')}</h2>
<a href="menu.html" class="btn btn-cream">{t("See the full menu", "ดูเมนูทั้งหมด")}</a></div>
</div>
{sig_strip()}
</section>

<section class="sec">
<div class="wrap split">
<div class="stack-pics">
{img("photos/krapow-burger", "Krapow burger with crinkle fries", "sp-a", sm=False)}
{img("photos/grill", "Smashing patties on the flat-top grill", "sp-b")}
</div>
<div>
<h2 class="h-lg">{t('Smashed to order, <mark class="hl">Thai at heart</mark>', 'ทำสดทุกออเดอร์ <mark class="hl">หัวใจไทย</mark>')}</h2>
<p class="lead">{t("Every patty is smashed on the flat-top when you order. Try the Khao Soi or Krapow burger for a Northern Thai twist, or keep it classic with a double cheese.", "เนื้อทุกชิ้นกดบนเตาร้อนเมื่อคุณสั่ง ลองข้าวซอยหรือกะเพราเบอร์เกอร์สำหรับรสชาติเหนือ หรือดับเบิลชีสแบบคลาสสิก")}</p>
<ul class="ticks">
<li>{t("Sets add crinkle fries and a Coke, Coke Zero, Sprite, or water", "เซ็ตเพิ่มเฟรนช์ฟรายส์และโค้ก โค้กซีโร่ สไปรท์ หรือน้ำเปล่า")}</li>
<li>{t("Pick your sauce on every burger except Khao Soi and Krapow", "เลือกซอสได้ทุกเบอร์เกอร์ ยกเว้นข้าวซอยและกะเพรา")}</li>
<li>{t("Burgers from ฿169, sets from ฿225", "เบอร์เกอร์เริ่มต้น ฿169 เซ็ตเริ่มต้น ฿225")}</li>
</ul>
<div class="row"><a href="menu.html#burgers" class="btn btn-brick">{t("See the burgers", "ดูเบอร์เกอร์")}</a><a href="{MAIN["grab"]}" class="btn btn-line" target="_blank" rel="noopener">{t("Order on", "สั่งผ่าน")} {GRAB_G}</a></div>
</div>
</div>
</section>

<section class="sec sec-orange">
<div class="wrap split rev">
<div>
<h2 class="h-lg">{t('Stay all afternoon. <mark class="hl">Upstairs is yours.</mark>', 'นั่งได้ทั้งบ่าย <mark class="hl">ชั้นบนเป็นของคุณ</mark>')}</h2>
<p class="lead">{t("Three floors across from CMU: a café with couches and big tables, a quiet Glass Room for studying, and a game room with Nintendo Switch, ping pong, board games, and a slide.", "สามชั้นตรงข้าม มช. คาเฟ่พร้อมโซฟาและโต๊ะใหญ่ ห้องกระจกเงียบๆ สำหรับอ่านหนังสือ และห้องเกมที่มี Nintendo Switch ปิงปอง บอร์ดเกม และสไลเดอร์")}</p>
<div class="space-list">
<div><b>{t("Game Room", "ห้องเกม")}</b><span>{t("Free with any order · groups can book", "ฟรีเมื่อสั่งเครื่องดื่ม · จองเป็นกลุ่มได้")}</span></div>
<div><b>{t("Glass Room", "ห้องกระจก")}</b><span>{t("฿175 an hour · students ฿100", "ชั่วโมงละ ฿175 · นักศึกษา ฿100")}</span></div>
<div><b>{t("Café floor", "ชั้นคาเฟ่")}</b><span>{t("Free WiFi and plugs", "WiFi ฟรีและปลั๊กไฟ")}</span></div>
</div>
<div class="row"><a href="{BOOK}" class="btn btn-char" target="_blank" rel="noopener">{t("Book a room", "จองห้อง")}</a><a href="spaces.html" class="btn btn-line-dark">{t("See the spaces", "ดูพื้นที่")}</a></div>
</div>
<div class="duo">{img("photos/switch", "Game room with an orange feature wall")}{img("photos/pingpong", "Student playing ping pong")}</div>
</div>
</section>

<section class="sec">
<div class="wrap sec-head"><h2 class="h-lg">{t(f'<mark class="hl">{MAIN["rating"]} stars</mark> from {MAIN["reviews"]} Google reviews', f'<mark class="hl">{MAIN["rating"]} ดาว</mark> จาก {MAIN["reviews"]} รีวิวบน Google')}</h2>
<a href="reviews.html" class="btn btn-line">{t("Read more reviews", "อ่านรีวิวเพิ่ม")}</a></div>
<div class="marquee"><div class="marquee-track">{quotes}{quotes2}</div></div>
</section>

<section class="sec sec-cream">
<div class="wrap">
<div class="sec-head"><h2 class="h-lg">{t('Two cafés in Chiang Mai. <mark class="hl">More coming.</mark>', 'สองสาขาในเชียงใหม่ <mark class="hl">และกำลังจะมีอีก</mark>')}</h2>
<a href="locations.html" class="btn btn-line">{t("Maps and hours", "แผนที่และเวลาเปิด")}</a></div>
<div class="br-grid">{''.join(branch_card(b) for b in BRANCHES)}</div>
</div>
</section>

<section class="sec">
<div class="wrap split">
<div>
<h2 class="h-lg">{t('Take a <mark class="hl">red panda</mark> home', 'พา<mark class="hl">เรดแพนด้า</mark>กลับบ้าน')}</h2>
<p class="lead">{t("Plush pandas, backpacks, tees, keychains, our own coffee beans, and gift vouchers. All at the counter.", "ตุ๊กตาแพนด้า กระเป๋าเป้ เสื้อยืด พวงกุญแจ เมล็ดกาแฟของเรา และบัตรของขวัญ ซื้อได้ที่เคาน์เตอร์")}</p>
<div class="row"><a href="shop.html" class="btn btn-brick">{t("Browse the shop", "ดูสินค้า")}</a></div>
</div>
<div class="mosaic">
<a href="images/shop/merch-slide.jpg" data-lb="home" class="m-tall">{img("shop/merch-slide", "Red Panda plush toys and a hand bag by the café slide")}</a>
<a href="images/shop/arm-plush.jpg" data-lb="home">{img("shop/arm-plush", "Red Panda arms plush hugging a wrist")}</a>
<a href="images/shop/hand-bag.jpg" data-lb="home">{img("shop/hand-bag", "Red Panda hand bag")}</a>
</div>
</div>
</section>'''
    return page('index', 'Red Panda Café · Burgers, coffee, and a free game room in Chiang Mai',
                'Award-winning Khao Soi and Krapow burgers, coffee, matcha, and homemade sodas across from Chiang Mai University, plus a free game room. Rated 5.0 on Google. Order on GrabFood.', body)

def price_html(p):
    if not SHOW_PRICES: return ''
    if isinstance(p, (int, float)):
        return f'<span class="pz">฿{p:,}</span>'
    th = p.replace('Hot', 'ร้อน').replace('Iced', 'เย็น')
    p2 = ' '.join(('฿' + w) if w.isdigit() else w for w in p.split(' '))
    th2 = ' '.join(('฿' + w) if w.isdigit() else w for w in th.split(' '))
    return f'<span class="pz">{t(p2, th2)}</span>'

SET_PANEL = f'''<section class="mcat" id="sets" data-cat="sets"><h3 class="mcat-h">{t("Make it a set", "จัดเป็นเซ็ต")}</h3>
<div class="setbox">
<ol class="set-steps">
<li class="mi" data-s="set burger fries drink coke sprite water เซ็ต"><b>{t("Pick any burger", "เลือกเบอร์เกอร์")}</b><span>{t("All eight burgers come as a set, from ฿225", "เบอร์เกอร์ทั้งแปดแบบสั่งเป็นเซ็ตได้ เริ่มต้น ฿225")}</span></li>
<li class="mi" data-s="fries เฟรนช์ฟรายส์"><b>{t("Add crinkle fries", "รับเฟรนช์ฟรายส์")}</b><span>{t("Golden and crispy, with ketchup", "กรอบสีทอง พร้อมซอสมะเขือเทศ")}</span></li>
<li class="mi" data-s="drink coke zero sprite water โค้ก สไปรท์ น้ำ"><b>{t("Choose a drink", "เลือกเครื่องดื่ม")}</b><span class="set-chips"><i>Coke</i><i>Coke Zero</i><i>Sprite</i><i>{t("Water", "น้ำเปล่า")}</i></span></li>
</ol>
<p class="set-note">{t("Pick your sauce on every burger except Khao Soi and Krapow, which have their own.", "เลือกซอสได้ทุกเบอร์เกอร์ ยกเว้นข้าวซอยและกะเพราที่มีซอสเฉพาะ")}</p>
<img src="images/photos/krapow-top-sm.jpg" alt="Krapow burger set with crinkle fries" loading="lazy">
</div></section>'''

TAGS = {'sig': ('Signature', 'เมนูเด็ด'), 'hot': ('Best seller', 'ขายดี'), 'new': ('New', 'ใหม่'), 'season': ('Seasonal', 'ตามฤดูกาล')}

def menu_items(key):
    out = []
    for cat, items in MENUS[key]:
        cen, cth = CATS[cat]
        if cat == 'sets':
            out.append(SET_PANEL); continue
        rows = []
        for en, th, p, den, dth, ph, tags in items:
            tg = ''.join(f'<span class="tg tg-{x}">{t(*TAGS[x])}</span>' for x in tags.split())
            search = esc(f'{en} {th} {den}'.lower())
            d = f'<p>{t(esc(den), esc(dth or den))}</p>' if den else ''
            if ph:
                rows.append(f'''<li class="mi mi-pic" data-s="{search}"><div class="mi-img"><img src="images/menu/{ph}" alt="" loading="lazy" width="640" height="640"></div>
<div class="mi-b"><div class="mi-top"><h4>{t(esc(en), esc(th))}</h4>{price_html(p)}</div>{d}{f'<div class="tgs">{tg}</div>' if tg else ''}</div></li>''')
            else:
                rows.append(f'''<li class="mi" data-s="{search}"><div class="mi-b"><div class="mi-top"><h4>{t(esc(en), esc(th))}</h4>{'<span class="dots" aria-hidden="true"></span>' if SHOW_PRICES else ''}{price_html(p)}</div>{d}{f'<div class="tgs">{tg}</div>' if tg else ''}</div></li>''')
        pics = [r for r in rows if 'mi-pic' in r]; plain = [r for r in rows if 'mi-pic' not in r]
        out.append(f'''<section class="mcat" id="{cat}" data-cat="{cat}"><h3 class="mcat-h">{t(cen, cth)}</h3>
{f'<ul class="mgrid">{"".join(pics)}</ul>' if pics else ''}{f'<ul class="mlist">{"".join(plain)}</ul>' if plain else ''}</section>''')
    return ''.join(out)

def menu():
    panes, tabs = [], []
    for b in BRANCHES:
        if b['status'] != 'open': continue
        cats = [c for c, _ in MENUS[b['menu']]]
        catnav = ''.join(f'<a href="#{c}" class="ctab">{t(*CATS[c])}</a>' for c in cats)
        tabs.append(f'<button type="button" class="btab" data-b="{b["id"]}" aria-pressed="false"><b>{t(b["short_en"], b["short_th"])}</b><span>{t(b["area_en"], b["area_th"])}</span></button>')
        panes.append(f'''<div class="mpane" data-b="{b["id"]}" hidden>
<div class="mpane-info"><span>{t(hours_text(b, "en"), hours_text(b, "th"))}</span>{open_badge(b)}<a href="{b["maps"]}" target="_blank" rel="noopener">{t("Map", "แผนที่")}</a>{f'<a href="{b["grab"]}" target="_blank" rel="noopener">{t("Order on", "สั่งผ่าน")} {GRAB_G}</a>' if b.get("grab") else ''}</div>
<nav class="ctabs" aria-label="Menu sections">{catnav}</nav>
{menu_items(b["menu"])}
</div>''')
    body = f'''
<section class="phero phero-menu">
<div class="wrap">
<h1 class="h-xl">{t('The <mark class="hl">menu</mark>', '<mark class="hl">เมนู</mark>')}</h1>
<p class="lead">{t("Pick a café to see its menu and prices. Every drink comes hot or iced unless it says otherwise.", "เลือกสาขาเพื่อดูเมนูและราคา เครื่องดื่มทุกแก้วสั่งได้ทั้งร้อนและเย็น เว้นแต่ระบุไว้")}</p>
<p class="price-note">{t("We update our prices from time to time, so they may differ a little from this page. The price at the counter or on GrabFood is the current one.", "เราอาจปรับราคาเป็นครั้งคราว ราคาในหน้านี้จึงอาจต่างเล็กน้อย ราคาที่หน้าร้านหรือบน GrabFood คือราคาปัจจุบัน")}</p>
<div class="btabs" role="group" aria-label="Choose a café">{''.join(tabs)}</div>
<label class="msearch"><span class="sr">{t("Search the menu", "ค้นหาเมนู")}</span><input type="search" placeholder="Search: matcha, burger, ชาไทย…" autocomplete="off"></label>
</div>
</section>
<div class="wrap mwrap">
{''.join(panes)}
<p class="mempty" hidden>{t("Nothing matches that. Try another word, or clear the search.", "ไม่พบเมนูนี้ ลองคำอื่น หรือล้างคำค้นหา")}</p>
<p class="note">{t("Prices in Thai baht, last checked December 19, 2026. Prices may change over time. Ask us about allergies before you order.", "ราคาเป็นบาท ตามระบบขายวันที่ 19 ธันวาคม 2026 อาจมีการเปลี่ยนแปลง แจ้งพนักงานหากแพ้อาหารก่อนสั่ง")}</p>
</div>'''
    return page('menu', 'Menu and prices · Red Panda Café, Chiang Mai', 'Full menu with prices for Red Panda Café across from CMU and at Red Panda Hostel: burgers, burger sets, coffee, matcha, Thai tea, sodas, smoothies, and bakery.', body, og='photos/krapow-burger')

def specials():
    body = f'''
<section class="phero">
<div class="wrap">
<h1 class="h-xl">{t('Specials and <mark class="hl">deals</mark>', 'โปรโมชั่นและ<mark class="hl">ดีล</mark>')}</h1>
<p class="lead">{t("Seasonal drinks, burger sets, student prices, and gifts. Follow us on Instagram for the next one.", "เครื่องดื่มตามฤดูกาล เซ็ตเบอร์เกอร์ ราคานักศึกษา และของขวัญ ติดตามโปรใหม่ได้ทาง Instagram")}</p>
</div>
</section>
<section class="sec sec-tight">
<div class="wrap"><div class="pr-grid pr-all">{''.join(promo_card(p) for p in PROMOS)}</div>
<p class="note">{t("Specials are for Red Panda Café across from CMU unless the card says otherwise.", "โปรโมชั่นใช้ที่สาขาตรงข้าม มช. เว้นแต่ระบุไว้")}</p>
<div class="row center"><a href="{MAIN["ig"]}" class="btn btn-brick" target="_blank" rel="noopener">{t("Follow @redpanda.cnx", "ติดตาม @redpanda.cnx")}</a></div>
</div>
</section>'''
    return page('specials', 'Specials · Red Panda Café, Chiang Mai', 'Current deals at Red Panda Café: seasonal drinks, burger sets with fries and a drink, a free game room, student study-room prices, and gift vouchers.', body, og='photos/lemon-soda-gameroom')

def spaces():
    rooms = [
        ('photos/switch', 'Game Room', 'ห้องเกม', 'Third floor', 'ชั้น 3',
         'Nintendo Switch on a big screen, a ping pong table, board games, comfy couches, and a slide down to the second floor. Free for customers. Book it for a party, a youth group, or a team night.',
         'Nintendo Switch จอใหญ่ โต๊ะปิงปอง บอร์ดเกม โซฟานุ่ม และสไลเดอร์ลงชั้น 2 ลูกค้าเล่นฟรี จองสำหรับปาร์ตี้ กลุ่มเยาวชน หรือทีมงานได้',
         [('Free with any order', 'ฟรีเมื่อสั่งเครื่องดื่ม'), ('Private booking: ฿1,500 for 3 hours, ฿4,000 full day', 'จองส่วนตัว: ฿1,500 สามชั่วโมง ฿4,000 ทั้งวัน')]),
        ('photos/laptop-window', 'Glass Room', 'ห้องกระจก', 'Second floor', 'ชั้น 2',
         'A quiet, air-conditioned room with glass walls for studying, meetings, and small classes. Fast WiFi, plugs at every seat, and drinks brought up from the café.',
         'ห้องแอร์เงียบๆ ผนังกระจก สำหรับอ่านหนังสือ ประชุม หรือคลาสเล็ก WiFi เร็ว ปลั๊กทุกที่นั่ง และสั่งเครื่องดื่มจากคาเฟ่ได้',
         [('฿175 an hour, students ฿100', 'ชั่วโมงละ ฿175 นักศึกษา ฿100'), ('Full day (8 hours) ฿1,200', 'ทั้งวัน (8 ชั่วโมง) ฿1,200')]),
        ('photos/storefront-trio', 'Red Panda Café floor', 'ชั้นคาเฟ่', 'Ground floor', 'ชั้น 1',
         'Couches, a long wooden table for groups, two-person tables by the window, and the counter. Ask us about using the whole café for an event.',
         'โซฟา โต๊ะไม้ยาวสำหรับกลุ่ม โต๊ะสองที่นั่งริมหน้าต่าง และเคาน์เตอร์ สอบถามการใช้ทั้งคาเฟ่สำหรับจัดงาน',
         [('Free WiFi and plugs', 'WiFi ฟรีและปลั๊กไฟ'), ('Whole café by request', 'ใช้ทั้งคาเฟ่ได้เมื่อแจ้งล่วงหน้า')]),
    ]
    cards = ''.join(f'''<article class="room">
<div class="room-pic">{img(p, en, sm=False)}</div>
<div class="room-b"><p class="room-fl">{t(fl_en, fl_th)}</p><h2 class="h-md">{t(en, th)}</h2><p>{t(den, dth)}</p>
<ul class="ticks">{''.join(f'<li>{t(a, b)}</li>' for a, b in pts)}</ul>
<div class="row"><a class="btn btn-brick" href="{BOOK}" target="_blank" rel="noopener">{t("Check times and book", "เช็คเวลาและจอง")}</a></div></div></article>''' for p, en, th, fl_en, fl_th, den, dth, pts in rooms)
    body = f'''
<section class="phero">
<div class="wrap">
<h1 class="h-xl">{t('Rooms to study, meet, and <mark class="hl">play</mark>', 'ห้องสำหรับอ่านหนังสือ ประชุม และ<mark class="hl">เล่น</mark>')}</h1>
<p class="lead">{t("All at Red Panda Café across from CMU. Bookings are confirmed right away, and you pay at the counter.", "ทั้งหมดอยู่ที่สาขาตรงข้าม มช. ยืนยันการจองทันที ชำระเงินที่เคาน์เตอร์")}</p>
</div>
</section>
<section class="sec sec-tight"><div class="wrap rooms">{cards}</div></section>
<section class="sec sec-cream"><div class="wrap split">
<div><h2 class="h-lg">{t('Group of 10 or more? <mark class="hl">We’ll set it up.</mark>', 'กลุ่ม 10 คนขึ้นไป? <mark class="hl">เราจัดให้</mark>')}</h2>
<p class="lead">{t("Snack boxes, burger sets for the whole team, or the game room for a birthday. Call or message us and we’ll plan it with you.", "ชุดขนม เซ็ตเบอร์เกอร์สำหรับทั้งทีม หรือห้องเกมสำหรับวันเกิด โทรหรือส่งข้อความหาเรา แล้วเราจะวางแผนไปด้วยกัน")}</p>
<div class="row"><a class="btn btn-brick" href="tel:{MAIN["tel"]}">{t("Call us", "โทรหาเรา")}</a><a class="btn btn-line" href="mailto:{MAIN["email"]}?subject=Group%20booking%20at%20Red%20Panda">{t("Email us", "อีเมลหาเรา")}</a></div></div>
<div class="duo">{img("photos/pingpong-serve", "Serving at ping pong")}{img("photos/lemon-soda-gameroom", "Soda in the game room")}</div>
</div></section>'''
    return page('spaces', 'Game room and study rooms · Red Panda Café, Chiang Mai', 'Free game room with Nintendo Switch, ping pong, and a slide, plus a quiet Glass Room for ฿175 an hour (students ฿100) across from Chiang Mai University.', body, og='photos/switch')

def shop():
    def card(en, th, pe, pt, den, dth, ph):
        pic = f'<a class="sh-pic" href="images/shop/{ph}.jpg" data-lb="shop">{img("shop/" + ph, en)}</a>' if ph else ''
        return f'<li class="sh{" sh-photo" if ph else ""}">{pic}<div class="sh-b"><h3>{t(en, th)}</h3><p>{t(den, dth)}</p><span class="pz">{t(pe, pt)}</span></div></li>'
    items = ''.join(card(*x) for x in SHOP if x[6])
    extras = ''.join(card(*x) for x in SHOP if not x[6])
    body = f'''
<section class="phero phero-shop">
<div class="wrap split">
<div>
<h1 class="h-xl">{t('The <mark class="hl">shop</mark>', '<mark class="hl">ร้านค้า</mark>')}</h1>
<p class="lead">{t("Red Panda things to keep or give. Everything is sold at the counter, and most of it at both cafés.", "ของเรดแพนด้าไว้เก็บหรือให้เป็นของขวัญ ซื้อได้ที่เคาน์เตอร์ ส่วนใหญ่มีทั้งสองสาขา")}</p>
</div>
<div class="shop-hero">{img("shop/merch-slide", "Red Panda plush toys and a hand bag by the café slide", sm=False, eager=True)}</div>
</div>
</section>
<section class="sec sec-tight"><div class="wrap">
<div class="shop-top">
<article class="pr pr-yellow"><div class="pr-pic pr-voucher" aria-hidden="true"><span>฿1,000</span><span>฿800</span><span>฿150</span></div>
<div class="pr-body"><h3>{t("Buy a friend a burger", "เลี้ยงเบอร์เกอร์เพื่อน")}</h3><p>{t("Gift vouchers for ฿150, ฿800, or ฿1,000. Good for food, drinks, and merch at both cafés.", "บัตรของขวัญ ฿150 ฿800 หรือ ฿1,000 ใช้ได้กับอาหาร เครื่องดื่ม และสินค้า ทั้งสองสาขา")}</p><a class="pr-cta" href="#gift">{t("How it works", "วิธีใช้")}</a></div></article>
<article class="pr pr-char"><div class="pr-pic">{img("shop/coffee-bag", "Red Panda roasted coffee beans, 250 grams")}</div>
<div class="pr-body"><h3>{t("Red Panda coffee beans", "เมล็ดกาแฟเรดแพนด้า")}</h3><p>{t("100% Arabica, single origin, from Chiang Mai. Dark or medium roast with chocolate, nutty, and caramel notes. ฿250 for 250 g, ฿450 for 500 g.", "อาราบิก้า 100% ซิงเกิลออริจิน จากเชียงใหม่ คั่วเข้มหรือคั่วกลาง กลิ่นช็อกโกแลต ถั่ว และคาราเมล 250 กรัม ฿250 500 กรัม ฿450")}</p></div></article>
</div>
<ul class="sh-grid">{items}</ul>
<h2 class="h-md sh-more">{t("Also at the counter", "มีที่เคาน์เตอร์ด้วย")}</h2>
<ul class="sh-grid sh-small">{extras}</ul>
<p class="note">{t("Prices from our register, December 2026. Stock changes, so message us if you’re coming for something specific.", "ราคาจากระบบขาย ธันวาคม 2026 สินค้าอาจหมด ส่งข้อความหาเราก่อนหากต้องการสินค้าเฉพาะ")}</p>
<div class="row center"><a class="btn btn-brick" href="{MAIN["ig"]}" target="_blank" rel="noopener">{t("Message us on Instagram", "ส่งข้อความทาง Instagram")}</a><a class="btn btn-line" href="{MAIN["fb"]}" target="_blank" rel="noopener">{t("Message us on Facebook", "ส่งข้อความทาง Facebook")}</a></div>
</div></section>
<section class="sec sec-brick gift" id="gift"><div class="wrap split">
<div class="gift-pics"><img src="images/photos/krapow-burger-sm.jpg" alt="Krapow burger with crinkle fries" loading="lazy"><img src="images/photos/orange-americano-sm.jpg" alt="Orange Americano in a Red Panda cup" loading="lazy"></div>
<div>
<h2 class="h-lg">{t('Give a friend a <mark class="hl">burger and a drink</mark>', 'ให้เพื่อนได้กิน<mark class="hl">เบอร์เกอร์กับเครื่องดื่ม</mark>')}</h2>
<p class="lead">{t("Birthday, thank-you, or exam week: a Red Panda voucher is an easy gift. Buy it at the counter, hand it over, and your friend picks what to eat.", "วันเกิด ขอบคุณ หรือช่วงสอบ บัตรของขวัญเรดแพนด้าเป็นของขวัญง่ายๆ ซื้อที่เคาน์เตอร์ ส่งให้เพื่อน แล้วเพื่อนเลือกเมนูเอง")}</p>
<ol class="gift-steps">
<li>{t("Ask for a gift voucher at either café: ฿150, ฿800, or ฿1,000.", "ขอบัตรของขวัญที่สาขาไหนก็ได้ ฿150 ฿800 หรือ ฿1,000")}</li>
<li>{t("Give it to a friend, in person or with a card.", "มอบให้เพื่อน ด้วยตัวเองหรือพร้อมการ์ด")}</li>
<li>{t("They use it on burgers, drinks, or merch. A burger set with fries and a drink starts at ฿225.", "เพื่อนใช้ได้กับเบอร์เกอร์ เครื่องดื่ม หรือสินค้า เซ็ตเบอร์เกอร์พร้อมเฟรนช์ฟรายส์และเครื่องดื่ม เริ่มต้น ฿225")}</li>
</ol>
<div class="row"><a class="btn btn-char" href="locations.html">{t("Find a café", "ค้นหาสาขา")}</a><a class="btn btn-line-dark" href="{MAIN["ig"]}" target="_blank" rel="noopener">{t("Ask us on Instagram", "ถามทาง Instagram")}</a></div>
</div>
</div></section>'''
    return page('shop', 'Shop · Red Panda Café, Chiang Mai', 'Red Panda plush toys, bags, T-shirts, keychains, coffee beans, and gift vouchers at Red Panda Café in Chiang Mai.', body, og='shop/merch-slide')

def reviews():
    scores = ''.join(f'''<a class="score" href="{b["maps"]}" target="_blank" rel="noopener">{GOOGLE_G}<b>{b["rating"]}</b><span class="stars">{STAR * 5}</span><small>{t(f'{b["reviews"]} reviews · {b["short_en"]}', f'{b["reviews"]} รีวิว · {b["short_th"]}')}</small></a>''' for b in BRANCHES if b['status'] == 'open')
    body = f'''
<section class="phero">
<div class="wrap">
<h1 class="h-xl">{t('In our <mark class="hl">guests’ words</mark>', 'จาก<mark class="hl">ปากลูกค้า</mark>')}</h1>
<p class="lead">{t("Real Google reviews. The same things keep coming up: the Khao Soi burger, the staff, and the slide.", "รีวิวจริงจาก Google ที่พูดถึงซ้ำๆ คือ ข้าวซอยเบอร์เกอร์ พนักงาน และสไลเดอร์")}</p>
<div class="scores">{scores}<span class="score award"><b>{t("Best Western Food", "อาหารตะวันตกยอดเยี่ยม")}</b><small>{t("Chiang Mai Local Awards 2026/27", "Chiang Mai Local Awards 2026/27")}</small></span></div>
</div>
</section>
<section class="sec sec-tight"><div class="wrap">
<div class="qgrid">{''.join(quote(r) for r in REVIEWS)}</div>
<p class="note">{t("Copied from Google Maps on December 19, 2026, shortened where you see “…”.", "คัดลอกจาก Google Maps วันที่ 19 ธันวาคม 2026 ตัดให้สั้นลงตรงที่มี “…”")}</p>
</div></section>
<section class="sec sec-brick"><div class="wrap split">
<div><h2 class="h-lg">{t('Been in? <mark class="hl">Tell people.</mark>', 'เคยมาแล้ว? <mark class="hl">บอกต่อหน่อย</mark>')}</h2>
<p class="lead">{t("A quick Google review helps the next student find us.", "รีวิวสั้นๆ บน Google ช่วยให้นักศึกษาคนต่อไปเจอเรา")}</p></div>
<div class="row">{''.join(f'<a class="btn btn-cream" href="{b["maps"]}" target="_blank" rel="noopener">{t("Review the " + b["en"].split(" · ")[1] + " café", "รีวิวสาขา" + b["th"].split(" · ")[1])}</a>' for b in BRANCHES if b["status"] == "open")}</div>
</div></section>'''
    return page('reviews', 'Reviews · Red Panda Café, Chiang Mai', f'Red Panda Café is rated {MAIN["rating"]} on Google from {MAIN["reviews"]} reviews. Read what guests say about the burgers, coffee, and game room.', body, og='photos/storefront-trio')

def locations():
    maps = ''.join(f'''<div class="loc" id="map-{b["id"]}">{branch_card(b, wide=True)}
<div class="mapf"><iframe title="Map of {esc(b["en"])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{b["embed"]}"></iframe><a class="mapf-open" href="{b["maps"]}" target="_blank" rel="noopener">{t("Open in Google Maps", "เปิดใน Google Maps")}</a></div>
<p class="loc-contact">{(f'<a href="tel:{b["tel"]}">' + t("Call", "โทร") + '</a> · ') if b["phone"] else ''}<a href="mailto:{b["email"]}">{t("Email", "อีเมล")}</a> · <a href="{b["ig"]}" target="_blank" rel="noopener">Instagram</a>{f' · <a href="{b["tt"]}" target="_blank" rel="noopener">TikTok</a>' if b.get("tt") else ''}{f' · <a href="{b["site"]}" target="_blank" rel="noopener">{t("Stay at the hostel", "พักที่โฮสเทล")}</a>' if b.get("site") else ''}</p>
</div>''' for b in BRANCHES)
    body = f'''
<section class="phero">
<div class="wrap">
<h1 class="h-xl">{t('Find a <mark class="hl">Red Panda</mark>', 'ค้นหา<mark class="hl">เรดแพนด้า</mark>')}</h1>
<p class="lead">{t("Two cafés in Chiang Mai today. We’re planning more Red Panda student cafés across Thailand.", "วันนี้มีสองสาขาในเชียงใหม่ และเรากำลังวางแผนเปิดเรดแพนด้าสำหรับนักศึกษาอีกทั่วประเทศไทย")}</p>
<div class="row">{''.join(f'<a class="btn btn-line" href="#map-{b["id"]}">{t(b["short_en"], b["short_th"])}</a>' for b in BRANCHES)}</div>
</div>
</section>
<section class="sec sec-tight"><div class="wrap">{maps}</div></section>
<section class="sec sec-char"><div class="wrap split">
<div><h2 class="h-lg">{t('Want a Red Panda <mark class="hl">near your campus?</mark>', 'อยากให้มีเรดแพนด้า<mark class="hl">ใกล้มหาลัยคุณ?</mark>')}</h2>
<p class="lead">{t("Tell us where. We read every message.", "บอกเราว่าที่ไหน เราอ่านทุกข้อความ")}</p></div>
<div><div class="row"><a class="btn btn-cream" href="mailto:info@withinreachglobal.org?subject=Requesting%20a%20Red%20Panda%20in%20our%20area">{t("Email us", "อีเมลหาเรา")}</a><a class="btn btn-line-light" href="{MAIN["ig"]}" target="_blank" rel="noopener">Instagram</a><a class="btn btn-line-light" href="{MAIN["fb"]}" target="_blank" rel="noopener">Facebook</a><a class="btn btn-line-light" href="{MAIN["tt"]}" target="_blank" rel="noopener">TikTok</a></div>
</div>
</div></section>'''
    return page('locations', 'Locations and hours · Red Panda Café, Chiang Mai', 'Red Panda Café across from Chiang Mai University on Huay Kaew Road, and at Red Panda Hostel on Hussadhisawee Road. Maps, hours, and phone numbers.', body, og='photos/storefront-trio')

def photos():
    f = [('all', 'All', 'ทั้งหมด'), ('food', 'Food', 'อาหาร'), ('drinks', 'Drinks', 'เครื่องดื่ม'), ('cmu', 'Across from CMU', 'ตรงข้าม มช.'), ('santitham', 'Santitham', 'สันติธรรม')]
    pills = ''.join(f'<button type="button" class="pill" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t(a, b)}</button>' for k, a, b in f)
    items = ''.join(f'<a href="images/{n}.jpg" data-lb="gal" data-c="{c}">{img(n, a)}</a>' for n, a, c in GALLERY)
    body = f'''
<section class="phero">
<div class="wrap">
<h1 class="h-xl">{t('Have a <mark class="hl">look around</mark>', 'มา<mark class="hl">ชมรอบๆ</mark>')}</h1>
<p class="lead">{t("Tap a photo to see it big.", "แตะรูปเพื่อดูภาพใหญ่")}</p>
</div>
</section>
<section class="sec sec-tight"><div class="wrap">
<div class="pills">{pills}</div>
<div class="gal">{items}</div>
<div class="row center"><a href="{MAIN["ig"]}" class="btn btn-brick" target="_blank" rel="noopener">{t("More on Instagram", "ดูเพิ่มบน Instagram")}</a></div>
</div></section>'''
    return page('photos', 'Photos · Red Panda Café, Chiang Mai', 'Photos of Red Panda Café: burgers, drinks, the game room, the mural, and our café at Red Panda Hostel.', body)

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#8D1711"/><path d="M20 48V22h12.5a8.5 8.5 0 0 1 0 17H27v9z" fill="#fff"/><path d="M40 47c3-1 5-3 6-6" stroke="#E8641E" stroke-width="5" stroke-linecap="round" fill="none"/></svg>'

if __name__ == '__main__':
    for name, fn in [('index', home), ('menu', menu), ('specials', specials), ('spaces', spaces), ('shop', shop),
                     ('reviews', reviews), ('locations', locations), ('photos', photos)]:
        open(os.path.join(OUT, name + '.html'), 'w').write(fn())
    open(os.path.join(OUT, '.nojekyll'), 'w').write('')
    print('built')
