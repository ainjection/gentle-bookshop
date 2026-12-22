"""Builds index.html (the 3D shop). Book list and quiz questions come from home-data.json. Run: python make_home.py"""
import json, re, html, pathlib
D = json.load(open('home-data.json', encoding='utf8')); BOOKS, QA = D['books'], D['qa']
TAG = '?tag=gentlebooksho-20'
name = lambda s: html.escape(re.sub(r'\s*\(new\)$', '', BOOKS[s]['short']))
us = lambda s: s.replace('colour', 'color').replace('Colour', 'Color')

def card(s):
    b = BOOKS[s]; n = name(s); buy = b.get('url') or f"https://www.amazon.com/dp/{b['asin']}{TAG}"
    return f'''<article class="bk"><a class="foil cardlink" href="books/{s}.html" aria-label="Look inside {n}"><span class="art"><img src="assets/{b['cover']}" alt="{n} cover" loading="lazy" decoding="async"></span><i class="holo"></i></a>
<h3><a class="cardlink" href="books/{s}.html">{n}</a></h3><div class="acts"><a class="buy" href="{buy}" target="_blank" rel="noopener">Amazon</a><a class="look peek" href="books/{s}.html">Look inside</a></div></article>'''

OLD = {'Bold and easy coloring':'coloring','Bedtime stories':'stories','Detailed grayscale coloring':'grayscale','Puzzles and activity books':'puzzles-games mosaics seekfind','Gentle exercise and care':'seniors','Birthday and gift books':'gifts','Halloween books':'halloween'}  # names the book pages link to
def shelf(title, books):
    b = books.split(',')
    return ''.join(f'<i id="{i}"></i>' for i in OLD.get(title,'').split()) + f'''<div class="shelf"><div class="shead"><h3>{title}</h3><div class="ctl"><button type="button" class="ar" data-d="-1" aria-label="Previous books">&#8249;</button><button type="button" class="ar" data-d="1" aria-label="More books">&#8250;</button><button type="button" class="all" aria-pressed="false">See all {len(b)}</button></div></div>
<div class="flow">{''.join(map(card, b))}</div></div>'''

def world(id, art, col, deep, kick, h, p, body, extra='', side='r', label=''):
    return f'''<section class="world {side}" id="{id}" style="--c:{col};--deep:{deep};--w:url(packs/art/{art}-w.webp)" data-c="{col}" aria-label="{label or kick}">
<div class="gate"><div class="bg"><img src="packs/art/{art}-w.webp" srcset="packs/art/{art}-w.webp 900w, packs/art/{art}-w2.webp 1536w" sizes="100vw" alt="" loading="lazy" decoding="async"></div>
<img class="hero" src="packs/art/{art}-s.webp" alt="" loading="lazy" decoding="async">
<div class="say"><div class="kick">{kick}</div><h2>{h}</h2><p>{p}</p>{extra}</div></div>
<div class="in">{body}</div></section>'''

PORTALS = [('christmas','reindeer','#6af0d0','Christmas'),('little','star','#ffd76a','Little ones'),('curious','alien','#2fe0d0','Curious kids'),('learning','quill','#7fb4ff','Handwriting'),
           ('nook','owl','#3fe0a0','Coloring and puzzles'),('golden','gramophone','#ffb347','Golden years'),('mystery','detective','#ff6a5a','Mysteries'),('poetry','moth','#e6a8ff','Poetry')]
portals = ''.join(f'<a class="portal" href="#{i}" style="--c:{c}"><span class="pw"><img src="packs/art/{a}-w.webp" alt="" loading="lazy"></span><img class="ps" src="packs/art/{a}-s.webp" alt="" loading="lazy"><b>{t}</b></a>' for i,a,c,t in PORTALS)

toy_color = '''<div class="toy"><div class="toyhead"><h3>Color a real page</h3><p>Tap a color, then tap the picture.</p></div><div class="toyrow"><div class="canvas-wrap"><canvas id="cpage" width="800" height="800" aria-label="Coloring page"></canvas></div>
<div class="side"><div class="palette" id="palette" role="group" aria-label="Colors"></div><div class="picker" id="picker" role="group" aria-label="Choose a page"></div><div class="btns"><button class="soft" id="cclear" type="button">Start again</button><a class="soft" id="cbook" href="https://www.amazon.com/dp/B0H4C8BW8Z?tag=gentlebooksho-20" target="_blank" rel="noopener">Get the whole book</a></div></div></div></div>'''
toy_q = '''<div class="toy"><div class="toyhead"><h3>Flip a question</h3><p>Real questions from the books, answered in plain words a child can repeat at the dinner table.</p></div><div class="qgrid" id="qgrid"></div><button class="soft" id="deal" type="button">Deal new questions</button></div>'''
toy_trace = '''<div class="toy"><div class="toyhead"><h3>Trace the letter in light</h3><p id="tracepct">Follow the dots.</p></div><div class="toyrow"><div class="canvas-wrap dark"><canvas id="tcanvas" width="600" height="600" aria-label="Letter tracing pad"></canvas><div id="star" aria-hidden="true">&#9733;</div></div><div class="side"><p class="note">Slow is fine. Our workbooks use the same big, clear dots, with plenty of room for hands that find writing hard.</p><div class="btns"><button class="soft" id="tclear" type="button">Try again</button><button class="soft" id="tnext" type="button">Next letter</button></div></div></div></div>'''
toy_brush = '''<div class="toy"><div class="toyhead"><h3>Bring the page to life</h3><p>The gray shading does the hard work. Slide your finger or mouse over the page to pour in the color.</p></div><div class="brushpage" id="brushpage"><img src="assets/samples/into-the-wild/3.jpg" alt="Grayscale coloring page from Into the Wild" loading="lazy"><div class="tint" aria-hidden="true"></div></div></div>'''
YEARS = {'1946':['women-1946'],'1951':['women-1951','born-1951'],'1956':['born-1956'],'1957':['women-1957'],'1960':['born-1960'],'1966':['born-1966'],'1967':['women-1967'],'1977':['women-1977']}
toy_year = '<div class="toy"><div class="toyhead"><h3>The time machine</h3><p>Pick the year they were born.</p></div><div class="years" id="years">' + ''.join(f'<button type="button" data-y="{y}" aria-pressed="{str(y=="1951").lower()}">{y}</button>' for y in YEARS) + '</div><div class="ybooks">' + ''.join(f'<div class="yset" data-y="{y}"{"" if y=="1951" else " hidden"}>{"".join(map(card,b))}</div>' for y,b in YEARS.items()) + '</div></div>'
KIT = [('B00006IEEV','kit-pencils-48','Open tin of soft colored pencils on a grayscale pumpkin page','Main set','Prismacolor Premier, 48','Soft, creamy, blends over the gray in one pass.'),
 ('B07Q47C1WD','kit-pencils-72','Box of 72 colored pencils, one drawing a fine line on a lace page','Budget set','Staedtler 146C, 72','Harder lead, crisp detail, fewer snapped tips.'),
 ('B00006RVSF','kit-blender','Colorless blender pencil smoothing orange shading on a pumpkin','Secret weapon','Colorless blender, 12','Melts strokes together so the page looks painted.'),
 ('B004ZDL0K2','kit-sharpener','Two-hole sharpener, sharpened pencil and shavings on a haunted house page','Small essential','Two-hole sharpener','A long point for edges, a blunt one for shading.'),
 ('B01HCWOZTA','kit-case','Open 72-slot pencil case beside a witch coloring page','Keep them in order','72-slot pencil case','A set you can see is a set you use.')]
kit = '<div class="toy" id="kit"><div class="toyhead"><h3>What you\'ll need for grayscale pages</h3><p>Soft, see-through color laid gently over the printed shading. Five things that help, and <a href="https://ainjection.github.io/halloween-books/best-pencils-for-grayscale-coloring.html">a short guide to why</a>.</p></div><div class="kit">' + ''.join(f'<a class="kitem" href="https://www.amazon.com/dp/{a}{TAG}" target="_blank" rel="noopener sponsored"><img src="assets/kit/{i}.jpg" alt="{alt}" loading="lazy" width="640" height="640"><span>{k}</span><strong>{t}</strong><small>{d}</small></a>' for a,i,alt,k,t,d in KIT) + '</div><p class="note">Links go to Amazon. As an Amazon Associate we earn from qualifying purchases.</p></div>'
video = '''<div class="toy vid"><div class="toyhead"><h3>Watch a case get solved</h3><p>No guessing and nothing gory. Every case has exactly one answer, with hints and full solutions at the back.</p><a class="cta" href="books/whodunit-cozy-village.html">Look inside the first book</a></div><video controls playsinline preload="none" poster="assets/video/whodunit-how-to-solve.jpg"><source src="assets/video/whodunit-how-to-solve.mp4" type="video/mp4"></video></div>'''
JK = 'https://ainjection.github.io/janice-kingsley/'
poems = f'''<div class="fan"><a href="{JK}?src=gentle-poetry-books" aria-label="Janice Kingsley's poetry books">{''.join(f'<img src="{JK}assets/cover-{c}.jpg" alt="{a} cover" loading="lazy">' for c,a in (('still-learning-to-leave','Still Learning to Leave'),('where-you-are-now','Where You Are Now'),('you-still-give-me-butterflies','You Still Give Me Butterflies')))}</a></div>'''
HB, XB = 'https://ainjection.github.io/halloween-books/', 'https://ainjection.github.io/christmas-books/'
W = [
 world('christmas','reindeer','#6af0d0','#04161f','The Christmas shelf','Snow outside.<br><em>Color inside.</em>','Twenty four bedtime doors, hidden pictures, and fifty pages of midwinter waiting for your color.',
   shelf('Christmas books','advent-doors,christmas-seek-and-find,christmas-grayscale-vol1,christmas-grayscale-vol2,christmas-grayscale-complete'), f'<a class="cta" href="{XB}?src=gentle-season">Visit the Christmas Shelf</a>'),
 world('little','star','#ffd76a','#0b0a24','Little ones','Bold coloring and<br><em>bedtime stories</em>','Thick lines for small hands, and gentle stories for the last ten minutes of the day.',
   shelf('Bold and easy coloring','capybara,axolotl,axolotls-bold-easy,redpanda,hedgehog,sea-otter,animal-football')+toy_color+shelf('Bedtime stories','advent-doors,goodnight-capybara,little-star,alien-in-my-shed,lonely-badger,jackdaw,mole-worms'), side='l'),
 world('curious','alien','#2fe0d0','#04211f','Curious kids','A thousand questions,<br><em>one answer at a time</em>','Big Books of Why for the child who never stops asking.',
   shelf('The Big Books of Why','big-book-of-why,gross-book-of-why,big-book-of-why-curious-kids,big-book-of-what-if,big-book-of-why-little-ones,bug-facts')+toy_q),
 world('learning','quill','#7fb4ff','#060f2b','Handwriting and learning','When writing<br><em>is hard work</em>','Dysgraphia workbooks for kids, teens and high school, left-handed tracing, grammar, and a planner for busy ADHD brains.',
   shelf('Handwriting, learning and focus','dysgraphia-teens-vol2,dysgraphia-cursive-teens,dysgraphia-print-8-12,dysgraphia-quill-kids,dysgraphia-kids,dysgraphia-teens,dysgraphia-highschool,dysgraphia-cursive,readable-handwriting-adults,middle-school-grammar,left-handed-tracing,left-handed-handwriting,pre-writing-skills,adhd-5-minute-reset')+toy_trace, side='l'),
 world('nook','owl','#3fe0a0','#041a12','The coloring nook','A quiet hour,<br><em>deep in the wild</em>','Detailed grayscale pages, color-by-number mysteries and puzzles for grown-ups.',
   shelf('Detailed grayscale coloring','into-the-wild,mythic-kingdoms,christmas-grayscale-vol1,christmas-grayscale-vol2,christmas-grayscale-complete,halloween-grayscale-vol1,halloween-grayscale-vol2,halloween-grayscale-complete')+toy_brush+shelf('Puzzles and activity books','no-word-list,halloween-pocket-sudoku,dogs-mystery-mosaics,summer-seek-and-find,christmas-seek-and-find,halloween-seek-and-find,halloween-mosaics-complete,halloween-word-search-easy,halloween-word-search-hard')+kit),
 world('golden','gramophone','#ffb347','#241004','Golden years','Happy memories,<br><em>in big print</em>','Birthday books full of the things they will never forget, large print puzzles, and gentle exercise you can do sitting down.',
   toy_year+shelf('Gentle exercise and care','chair-tai-chi,sciatica-relief,dementia,memory-activity,puzzles')+shelf('Birthday and gift books','women-1977,women-1946,women-1967,women-1957,women-1951,born-1951,born-1956,born-1960,born-1966'), side='l'),
 world('mystery','detective','#ff6a5a','#1a0708','The mystery room','Everyone has<br><em>an alibi</em>','Whodunit logic puzzles you solve with a pencil. Place every suspect on the floor plan. Whoever shares a room with the body is the killer.',
   shelf('Whodunit logic puzzles','records-dont-lie,whodunit-naughty-list,whodunit-cozy-village')+video),
 world('poetry','moth','#e6a8ff','#160a26','Poetry by Janice Kingsley','Gentle poems for<br><em>a long night</em>','Short, honest poems for grief, heartbreak and love, with soft watercolor paintings throughout.',
   poems, f'<div class="btns"><a class="cta" href="{JK}?src=gentle-poetry">Visit Janice\'s poetry page</a><a class="cta alt" href="books/where-you-are-now.html">Where You Are Now, on Amazon</a></div>', side='l'),
 world('season','ghost','#a45bff','#12062b','The Halloween shelf','Spooky,<br><em>never scary</em>','Coloring, hidden pictures, color-by-number mysteries and big print word searches. Open all year.',
   shelf('Halloween books','halloween-pocket-sudoku,halloween-mosaics-vol1,halloween-mosaics-vol2,halloween-mosaics-complete,halloween-grayscale-vol1,halloween-grayscale-vol2,halloween-grayscale-complete,halloween-seek-and-find,halloween-word-search-easy,halloween-word-search-hard'), f'<a class="cta" href="{HB}?src=gentle-season">Enter the Halloween Shelf</a>'),
]
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>The Gentle Bookshop: coloring books, bedtime stories and handwriting workbooks</title>
<meta property="og:title" content="The Gentle Bookshop" />
<meta property="og:description" content="Coloring books, bedtime stories, handwriting workbooks and puzzles. Look inside every book before you buy." />
<meta property="og:image" content="https://ainjection.github.io/gentle-bookshop/assets/hero-poster.jpg" />
<meta property="og:type" content="website" />
<meta name="description" content="Gentle books for little ones and golden years: coloring books, bedtime stories, handwriting workbooks, puzzles and gentle exercise for seniors.">
<meta name="theme-color" content="#07060b">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,800&family=Nunito:wght@400;700;800;900&display=swap">
<link rel="stylesheet" href="shop.css">
<!--seo--><link rel="canonical" href="https://ainjection.github.io/gentle-bookshop/" /><!--/seo-->
</head>
<body>
<nav class="nav" aria-label="Main">
<a class="brand" href="#packs-top"><img src="assets/logo.png" alt=""><span>The Gentle Bookshop</span></a>
<div class="links"><a href="#christmas">Christmas</a><a href="#little">Little ones</a><a href="#curious">Curious kids</a><a href="#learning">Handwriting</a><a href="#nook">Coloring</a><a href="#golden">Golden years</a><a href="#mystery">Mysteries</a><a href="#poetry">Poetry</a><a href="#season">Halloween</a></div>
<a class="pill" href="https://amazon.com/author/thegentlebookshop" target="_blank" rel="noopener">All books<span class="hide-sm"> on Amazon</span></a>
</nav>
<section class="packs" id="packs-top" aria-label="Tear open a pack of our books"><iframe id="packsframe" src="packs/index.html" title="Three foil packs of books in 3D. Tear one open."></iframe><a class="down" href="#top">Or choose a world</a></section>
<section class="map" id="top"><h1>Gentle books for <em>little ones</em> and <em>golden years</em></h1><p>Big friendly pages and zero stress. Choose a world and step in.</p><div class="portals">{portals}</div></section>
{chr(10).join(W)}
<footer class="foot"><div><div class="brand2">The Gentle Bookshop</div><p>Gentle books for little ones and golden years. Book links go to Amazon.</p></div>
<div class="flinks"><a href="https://amazon.com/author/thegentlebookshop" target="_blank" rel="noopener">All our books on Amazon</a><a href="about.html">About</a><a href="https://www.youtube.com/@TheGentleBookshop" target="_blank" rel="noopener">YouTube</a><a href="bonus.html">Bonus pictures</a><a href="{HB}?src=gentle-footer">The Halloween Shelf</a><a href="{JK}?src=gentle-footer">Poetry by Janice Kingsley</a><a href="{XB}?src=gentle-footer">The Christmas Shelf</a><a href="#top">Back to the worlds</a></div>
<p class="fine">As an Amazon Associate I earn from qualifying purchases.</p></footer>
<canvas id="embers" aria-hidden="true"></canvas>
<script>window.GENTLE_QA = {us(json.dumps(QA, ensure_ascii=False))}</script>
<script src="shop.js"></script>
<script src="track.js" defer></script>
</body></html>
'''
missing = [s for s in BOOKS if f'books/{s}.html' not in page]; assert not missing, missing
open('index.html', 'w', encoding='utf8', newline='\n').write(page); print('index.html', len(page), 'bytes,', len(BOOKS), 'books')
