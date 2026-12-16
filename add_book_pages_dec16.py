"""Book landing pages with the advert at the top (16 Dec 2026, branch book-pages).
Extends the four existing pages in place and adds women-1977 from the women-1967 page.
Inside pages come from D:/book-adverts/<book>/refs (real interior pages, numbered by page).
Adverts are encoded separately into assets/video/<slug>-advert.mp4 + .jpg (see BOOK-PAGES.md).
Idempotent. Then run: python seo.py"""
import re, os, json, html as H
from PIL import Image

esc = lambda s: H.escape(s, quote=True)
REFS = 'D:/book-adverts/{}/refs/'

BOOKS = [
 dict(slug='readable-handwriting-adults', refs='adult-handwriting', asin='B0HTHNQYHN', author='Bright Side Learning',
      title='Readable Handwriting for Adults', sub='A 30-Day Print Workbook for Messy Writing', short='Readable Handwriting for Adults',
      summary='For adults whose everyday handwriting has become hard to read on notes, lists, forms and cards. Inside are 30 short daily sessions of about ten minutes: trace, write over a paler model, then write on your own, with Before and After pages and a bonus cursive section.',
      facts=['116 pages', '8.5 x 11 in', 'For adults', '30 daily sessions', 'Plain print, plus a bonus cursive section'],
      about=['A print handwriting workbook made for adults, not for children. There are 30 daily sessions of about ten minutes each, in plain print rather than cursive.',
             'Each day is two facing pages. You trace, then write over a paler model, then write on your own, then use plain lines like a notebook. Every letter is shown with a start dot and an arrow for the first move, and the guide lines get smaller each week until you are writing at everyday size.',
             'Week 1 goes through the letters one family at a time, then numbers. Week 2 works on size. Week 3 works on spacing, staying on the line and upright letters. Week 4 puts it to use on a form, an envelope, phone messages, lists, cards and writing at speed. Before and After pages let you put day 1 beside day 30, and a bonus section at the back introduces joined-up cursive.'],
      video='Short film: a sticky-note shopping list, then the Before page, day 1 tracing, the envelope page and the After page laid beside the Before page.',
      pages=[('02-page009-before-page.png', 9, 'Page 9: Your Before page, with a timed sentence, your address, a short note and your signature in your everyday writing'),
             ('03-page012-day-1-pull-down-letters-trace.png', 12, 'Page 12: Day 1, the pull-down letters, with start dots, arrows and grey letters to trace'),
             ('04-page013-day-1-now-in-real-writing.png', 13, 'Page 13: Day 1, now in real writing, a sentence to trace and then write on plain lines'),
             ('05-page061-envelope-real-life.png', 61, 'Page 61: Day 22, addressing an envelope and writing a return address'),
             ('06-page076-after-page.png', 76, 'Page 76: Day 30, Your After page, the same tasks as the Before page'),
             ('07-page104-bonus-joined-up-cursive.png', 104, 'Page 104: the bonus Joined-Up Cursive section, with warm-up loops and waves')],
      related=[('left-handed-handwriting', 'Left-Handed Handwriting Workbook'), ('middle-school-grammar', 'Middle School Grammar Workbook'), ('adhd-5-minute-reset', 'The 5-Minute Reset')]),
 dict(slug='bug-facts', refs='bug-facts', asin='B0HJP8829L', author='The Gentle Bookshop',
      title='500 Gross and Amazing Bug Facts', sub='An Illustrated Insect and Spider Book for Curious Kids Ages 5-10', short='500 Gross and Amazing Bug Facts',
      summary='For curious kids aged 5 to 10, and the grown-ups reading along. Every page holds four illustrated discoveries about insects, spiders, snails and their tiny neighbours, from a housefly that tastes with its feet to a velvet worm that sprays sticky slime.',
      facts=['144 pages, full colour', '8.5 x 11 in', 'Ages 5 to 10', '500 discoveries, four to a page', 'Glossary, quiz and index'],
      video='Short film: a housefly close up, a child reading the housefly page, quick flips through the book and a look at a snail with a magnifying glass in the garden.',
      pages=[('02-page009-sticky-stinky-defence.png', 9, 'Page 9: Sticky, Stinky Defence, four discoveries including the velvet worm and the hissing cockroach'),
             ('03-page010-disgusting-dinner-club.png', 10, 'Page 10: Disgusting Dinner Club, four strange meals for very small mouths'),
             ('04-page025-monarch-marvels.png', 25, 'Page 25: Monarch Marvels, monarch butterflies wintering in Mexico and California'),
             ('05-page058-housefly-tastes-with-feet.png', 58, 'Page 58: Housefly Hardware, including how a housefly tastes with its feet'),
             ('06-page070-velvet-worm-glue.png', 70, 'Page 70: Velvet Worm World, four discoveries about velvet worms'),
             ('07-page136-discovery-quiz.png', 136, 'Page 136: The discovery quiz, questions about the animals in the book')]),
 dict(slug='big-book-of-why-little-ones', refs='why-little-ones', asin='B0HKBW1Q8G', author='The Gentle Bookshop',
      title='The Big Book of Why for Little Ones', sub='1,000 Questions and Answers for Curious Toddlers - A Fully Illustrated First Encyclopedia of Why, Ages 2 to 5', short='The Big Book of Why for Little Ones',
      summary='For children aged 2 to 5 who ask why about everything, and the parents and grandparents reading with them. 1,000 questions across ten chapters, each with a colourful picture and a short answer written to be read aloud.',
      facts=['184 pages, full colour', '8.5 x 11 in', 'Ages 2 to 5', '1,000 questions, ten chapters'],
      video='Short cartoon film: a toddler asks why, then pages from the book about pets, farm animals, the sun and the moon.',
      pages=[('02-page006-my-amazing-body.png', 6, 'Page 6: My Amazing Body, six questions such as why do I yawn and why do I sneeze'),
             ('03-page024-pets-and-farm.png', 24, 'Page 24: Pets and Farm, why do dogs wag their tails and why do cats purr'),
             ('04-page042-wild-animals.png', 42, 'Page 42: Wild Animals, why do lions have manes and why do tigers have stripes'),
             ('05-page078-sky-and-weather.png', 78, 'Page 78: Sky and Weather, why does rain fall from clouds'),
             ('06-page097-space.png', 97, 'Page 97: Space, why is the sun shaped like a ball and why does the moon shine at night'),
             ('07-page150-things-that-go.png', 150, 'Page 150: Things That Go, why do cars have four wheels and why are tyres round')]),
 dict(slug='whodunit-cozy-village', refs='whodunit-cozy-village', asin='B0HNGPTYRK', author='The Gentle Book Shop',
      title='Whodunit Puzzles for Adults: Cozy Village Murders', sub='60 Murder Mystery Logic Puzzles, Easy to Hard, Find the Killer from the Floor Plan', short='Whodunit Puzzles for Adults: Cozy Village Murders',
      summary='For grown-ups who love cozy mysteries and logic puzzles. Each case is a painted floor plan of an English village house and one true statement from every guest: place them all, and whoever is left in the room with the victim is the killer.',
      facts=['108 pages', '8.5 x 11 in', 'Full colour inside', '60 cases plus a grand finale', 'Hints and full solutions'],
      video='Short film: a cup of tea beside Case 1, The Vicarage Tea Party, and a pencil working through the clues to the answer.',
      # page 76 (the Case 1 solution) is never shown here
      pages=[('02-page007-how-to-solve-rules.png', 7, 'Page 7: How to solve a case, the rules, the twists in the hard cases and the furniture legend'),
             ('03-page008-worked-example-5-moves.png', 8, 'Page 8: The worked example, a small practice case solved in five moves'),
             ('04-page009-case-1-vicarage-tea-party-puzzle.png', 9, 'Page 9: Case 1, The Vicarage Tea Party, an easy floor plan with five guest cards'),
             ('06-page070-grand-finale-board.png', 70, 'Page 70: Case 61, The Whole Village, the grand finale floor plan'),
             ('07-page108-certificate-of-detection.png', 108, 'Page 108: the Certificate of Detection, with ranks from Constable to Chief Inspector')]),
 dict(slug='women-1977', refs='women-1977', asin='B0HVY7D4P2', author='Janice Kingsley', new_from='women-1967', old_asin='B0HQBQ4S4W',
      title='101 Things Only Women Born in 1977 Remember', sub="The 50th Birthday Gift for Her: Sticker Albums, Scrunchies, Dial-Up and the Class of '95 or '96, with Trivia Quizzes and Word Search Puzzles - Large Print",
      short='Women Born in 1977: 101 Things Only She Remembers',
      summary='A 50th birthday gift for a wife, sister, best friend or coworker born in 1977. Inside are 101 dated memories, each tied to how old she was at the time, with 11 word searches, 50 quiz questions to read out loud and room to write her own stories.',
      facts=['226 pages', '6 x 9 in', 'Large print, 16 point', '101 dated memories', '11 word searches, 50 quiz questions'],
      about=["She grew up on sticker albums, slap bracelets and the screech of dial-up. This book gathers 101 of those memories, from Saturday morning cartoons in pajamas to prom night and the Class of '95 or '96, then on into her twenties with pagers and flip phones.",
             'Every chapter gives her something to do: a quick quiz, boxes to check or lines to fill in. Every chapter also has an Ask Her question, so the family can sit beside her and hear the stories that are not written down anywhere.',
             'There is a gift page for your message, 1977 at a glance, her playlist for every school year, a page of what things cost, five birthday table quizzes, a My Story section and a pencil drawing opening every chapter. Every date was checked, and the sources are listed at the back.'],
      who='For a wife, sister, best friend, cousin, aunt or coworker who turns 50 in 2027. Part of the series 101 Things Only Women Remember, with books for women born in 1946, 1951, 1957 and 1967 too.',
      video='Short film: a slap bracelet, cassette tapes and a scrunchie on a table, then the book open at 1977 at a glance, a word search and the gift page.',
      pages=[('02-page004-gift-page-for-your-message.png', 4, 'Page 4: A gift for you, with lines for who it is for, who it is from and your message'),
             ('03-page005-1977-at-a-glance.png', 5, 'Page 5: 1977 at a glance, the year you were born, with a table of facts from 1977'),
             ('04-page057-section-girls-can-do-anything.png', 57, 'Page 57: Section 4, Girls Can Do Anything, ages 6 to 8, with a pencil drawing of a backyard swing set'),
             ('05-page056-word-search.png', 56, 'Page 56: a large print word search, Saturday Mornings'),
             ('06-page198-birthday-table-quiz.png', 198, 'Page 198: The Birthday Table Quiz, multiple choice questions to read out loud'),
             ('07-page210-my-story.png', 210, 'Page 210: My Story, lines to fill in about where she was born and grew up')],
      related=[('women-1967', 'Women Born in 1967: 101 Things Only She Remembers'), ('women-1957', 'Women Born in 1957: 101 Things Only She Remembers'), ('women-1946', 'Women Born in 1946: 101 Things Only She Remembers')]),
]

CSS = """
  .film { max-width:1080px; margin:0 auto; padding:28px 22px 0; }
  .film video { display:block; width:100%; aspect-ratio:16/9; border-radius:14px; background:#0b454c; box-shadow:0 18px 40px rgba(0,0,0,.22); }
  h1 .sub { display:block; font-size:clamp(17px,1.9vw,21px); line-height:1.4; font-weight:400; font-style:italic; color:var(--muted); margin-top:8px; }
  .gallery img { height:auto; }
  .vh { position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0); white-space:nowrap; }
  .by { font-size:14.5px; color:var(--muted); margin:-6px 0 16px; }
  .gallery a:focus-visible, .buy:focus-visible, .mini:focus-visible { outline:3px solid var(--teal); outline-offset:3px; }
"""
RM = "<script>(function(){var v=document.querySelector('.film video');if(v&&matchMedia('(prefers-reduced-motion: reduce)').matches){v.removeAttribute('autoplay');v.pause();}})();</script>"


def sub1(pat, rep, s, flags=re.S):
    s2, n = re.subn(pat, rep, s, count=1, flags=flags)
    assert n == 1, ('pattern not found', pat[:60])
    return s2


def build(b):
    slug, path = b['slug'], f"books/{b['slug']}.html"
    if 'new_from' in b:
        s = open(f"books/{b['new_from']}.html", encoding='utf-8').read()
        s = s.replace(b['new_from'], slug).replace(b['old_asin'], b['asin'])
    else:
        s = open(path, encoding='utf-8').read()
    s = re.sub(r'<!--seo-->.*?<!--/seo-->\n?', '', s, flags=re.S)   # seo.py rebuilds it
    s = sub1(r'(<span class="crumb">.*?&rsaquo; ).*?(</span>)', lambda m: m.group(1) + esc(b['short']) + m.group(2), s)

    # head
    full = f"{b['title']}: {b['sub']}"
    s = sub1(r'<title>.*?</title>', f"<title>{esc(b['short'])} | The Gentle Bookshop</title>", s)
    s = sub1(r'<meta name="description" content="[^"]*" />', f'<meta name="description" content="{esc(b["summary"])}" />', s)
    s = sub1(r'<meta property="og:title" content="[^"]*" />', f'<meta property="og:title" content="{esc(full)}" />', s)
    s = sub1(r'<meta property="og:description" content="[^"]*" />', f'<meta property="og:description" content="{esc(b["summary"])}" />', s)
    s = re.sub(r'<meta name="author" content="[^"]*" />\n', '', s)
    s = s.replace('<meta property="og:image"', f'<meta name="author" content="{esc(b["author"])}" />\n<meta property="og:image"', 1)
    s = re.sub(r'\n  \.film \{.*?(?=</style>)', '', s, flags=re.S)   # drop our own CSS block from an earlier run
    s = s.replace('</style>', CSS + '</style>', 1)

    # advert at the top, under the bar
    s = re.sub(r'<!--advert-->.*?<!--/advert-->\n', '', s, flags=re.S)
    film = (f'<!--advert--><div class="film"><video autoplay muted loop playsinline controls preload="metadata" '
            f'poster="../assets/video/{slug}-advert.jpg" aria-label="{esc(b["video"])}">'
            f'<source src="../assets/video/{slug}-advert.mp4" type="video/mp4" /></video></div><!--/advert-->\n')
    s = sub1(r'(<div class="top sans">.*?</div></div>\n)', lambda m: m.group(1) + film, s)

    # the old 'how to solve' film on this page is from The Naughty List Murders (Christmas cases), not this book: drop it here
    if slug == 'whodunit-cozy-village':
        s = re.sub(r'<section id="how-to-solve">.*?</section>'+chr(10), '', s, flags=re.S)
    # hero
    s = sub1(r'<img src="\.\./assets/[^"]+" alt="[^"]*cover" />', f'<img src="../assets/{slug}.jpg" alt="{esc(full)}, book cover" />', s)
    s = sub1(r'<h1>.*?</h1>', f'<h1>{esc(b["title"])}<span class="vh">: </span><span class="sub">{esc(b["sub"])}</span></h1>', s)
    s = re.sub(r'<p class="by sans">.*?</p>\n\s*', '', s)
    s = sub1(r'<p class="tagline">.*?</p>', f'<p class="by sans">By {esc(b["author"])}</p>\n    <p class="tagline">{esc(b["summary"])}</p>', s)
    s = sub1(r'<ul class="facts sans">.*?</ul>', '<ul class="facts sans">' + ''.join(f'<li>{esc(f)}</li>' for f in b['facts']) + '</ul>', s)

    # look inside
    os.makedirs(f'assets/samples/{slug}', exist_ok=True)
    rows = ''
    for fn, p, alt in b['pages']:
        assert not (slug == 'whodunit-cozy-village' and p == 76), 'solution page'
        name = f'p{p:03d}'
        im = Image.open(REFS.format(b['refs']) + fn).convert('RGB')
        big = im.copy(); big.thumbnail((1200, 1600), Image.LANCZOS); big.save(f'assets/samples/{slug}/{name}.jpg', quality=82, optimize=True, progressive=True)
        th = im.copy(); th.thumbnail((400, 520), Image.LANCZOS); th.save(f'assets/samples/{slug}/{name}-thumb.jpg', quality=80, optimize=True)
        rows += (f'    <a href="../assets/samples/{slug}/{name}.jpg"><img src="../assets/samples/{slug}/{name}-thumb.jpg" '
                 f'alt="{esc(alt)}" width="{th.width}" height="{th.height}" loading="lazy" /></a>\n')
    s = sub1(r'(<div class="gallery">\n).*?(  </div>\n</section>)', lambda m: m.group(1) + rows + m.group(2), s)
    s = sub1(r'<p class="sect-sub sans">\d+ real pages', f'<p class="sect-sub sans">{len(b["pages"])} real pages', s)

    if 'about' in b:
        s = sub1(r'(<section class="desc">\s*<h2>About this book</h2>\s*).*?(</section>)', lambda m: m.group(1) + ''.join(f'<p>{esc(p)}</p>\n    ' for p in b['about']).rstrip() + '\n' + m.group(2), s)
    if 'who' in b:
        s = sub1(r'<div class="who sans">.*?</div>', f'<div class="who sans">{esc(b["who"])}</div>', s)
    if 'related' in b:
        shelf = ''.join(f'    <a class="mini" href="{sl}.html"><img src="../assets/{sl}.jpg" alt="{esc(t)} cover" loading="lazy" /><h3>{esc(t)}</h3></a>\n' for sl, t in b['related'])
        s = sub1(r'(<div class="shelf sans">\n).*?(  </div>\n</section>)', lambda m: m.group(1) + shelf + m.group(2), s)
    s = sub1(r'(<div class="cta"><a class="buy sans" href="[^"]+"[^>]*>)Get .*? on Amazon</a>', lambda m: m.group(1) + f'Get {esc(b["title"])} on Amazon</a>', s)

    # lightbox: carry the page's alt text into the enlarged view; respect reduced motion for the advert
    s = s.replace("im.src=links[i].href;", "im.src=links[i].href; im.alt=links[i].querySelector('img').alt;")
    if RM not in s:
        s = s.replace('<script src="../track.js" defer></script>', RM + '\n<script src="../track.js" defer></script>', 1)

    # checks
    body = re.sub(r'<div class="shelf sans">.*?</section>', '', s, flags=re.S)
    low = re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', body.split('<body>')[1], flags=re.S)).lower()
    for bad in [r'free', r'\$', r'best(?! friend)', r'bestsell', '#1', r'review', r'stars?', 'guarantee', 'emoji']:
        m = re.search(bad, low)
        assert not m, (slug, bad, low[max(0, m.start() - 80):m.start() + 40])
    if slug == 'readable-handwriting-adults':
        assert 'ysgraphia' not in s and 'therap' not in low, slug
    if 'new_from' in b:
        assert not re.search(r'Mixtape|60th|1970s|women-1967/|Born in 1967', body), ('template leftover', slug)
    assert s.count(f'amazon.com/dp/{b["asin"]}?tag=gentlebooksho-20') == 2, slug
    open(path, 'w', encoding='utf-8').write(s)
    print('built', path, len(s) // 1024, 'KB')


for b in BOOKS:
    build(b)

# cover for the new book
im = Image.open(REFS.format('women-1977') + '01-cover-front.png').convert('RGB'); im.thumbnail((600, 900), Image.LANCZOS)
im.save('assets/women-1977.jpg', quality=84, optimize=True, progressive=True)

# home page: card on the gift shelf + catalogue entry
idx = open('index.html', encoding='utf-8').read()
if '"women-1977"' not in idx:
    entry = json.dumps({'women-1977': {'asin': 'B0HVY7D4P2', 'short': 'Women Born in 1977: 101 Things Only She Remembers (new)', 'cover': 'women-1977.jpg'}})[1:-1]
    idx = idx.replace('}};</script>', '}, ' + entry + '};</script>', 1)
    idx = idx.replace('data-books="women-1946,women-1967,', 'data-books="women-1977,women-1946,women-1967,', 1)
    assert idx.count('women-1977') == 3
    open('index.html', 'w', encoding='utf-8').write(idx)

# books.json record
data = json.load(open('books.json', encoding='utf-8'))
for b in BOOKS:
    rec = next((x for x in data if x['slug'] == b['slug']), None)
    if rec is None:
        rec = dict(next(x for x in data if x['slug'] == b['new_from'])); data.append(rec)
    rec.update(slug=b['slug'], asin=b['asin'], title=f"{b['title']}: {b['sub']}", cover=b['slug'] + '.jpg', tagline=b['summary'],
               facts=b['facts'], samples=len(b['pages']), author=b['author'], advert=f"assets/video/{b['slug']}-advert.mp4")
    if 'new_from' in b:
        rec.update(short=b['short'], description=b['about'], who=b['who'], related=[x for x, _ in b['related']])
    elif 'about' in b:
        rec['description'] = b['about']
json.dump(data, open('books.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('index + books.json updated')
