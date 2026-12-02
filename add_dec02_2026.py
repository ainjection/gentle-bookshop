"""Add Readable Handwriting for Adults and Middle School Grammar Workbook (both live 2 Dec 2026).
Same method as add_dysgraphia_nov22.py, pages rendered from the interior PDF. Idempotent. Then python seo.py."""
import re, html as H, os, json
import fitz
from PIL import Image
esc = lambda s: H.escape(s, quote=True)
T = re.sub(r'<!--seo-->.*?<!--/seo-->', '', open('books/dysgraphia-print-8-12.html', encoding='utf-8').read(), flags=re.S)   # seo.py rebuilds this block
OLD = json.load(open('books.json', encoding='utf-8'))
O = next(x for x in OLD if x['slug'] == 'dysgraphia-print-8-12')
BOOKS = [dict(
    slug='readable-handwriting-adults', asin='B0HTHNQYHN', short='Readable Handwriting for Adults',
    cover='D:/kdp-aplus-v3/hw-readable-adults/front-cover.jpg', interior='D:/kdp-adult-handwriting/UPLOAD/1-INTERIOR-readable-handwriting.pdf',
    title='Readable Handwriting for Adults', sub='A 30-Day Print Workbook for Messy Writing',
    tag='Handwriting nobody can read, sometimes not even you. Thirty short sessions retrain your everyday print, about ten minutes at a time.',
    facts=['104 pages', '8.5 x 11 in', 'For adults', '30 daily sessions', 'Plain print, not cursive', 'Paperback, $9.99'],
    about=["Handwriting that nobody can read, sometimes not even you. This workbook retrains your everyday print in 30 short daily sessions, about ten minutes at a time. Plain print, not cursive, made for adults and not for children.",
           "Each day is two facing pages. You trace, then write over a paler model, then write on your own, then use plain lines like a notebook. Every letter is shown with a start dot and an arrow for the first move, and the guide lines get smaller each week until you are writing at everyday size.",
           "Week 1 rebuilds the letters one family at a time, then numbers. Week 2 evens out size. Week 3 works on spacing, staying on the line and upright letters. Week 4 puts it to work on a form, an envelope, phone messages, lists, cards and writing at speed. Before and After pages let you compare day 1 with day 30."],
    who="Adults whose everyday handwriting has become hard to read on notes, lists, forms and cards. Works for right handed and left handed writers. This is a practice workbook for general use and is not medical advice.",
    pages=[5, 9, 10, 12, 13, 22, 27],
    related=[('left-handed-handwriting', 'Left-Handed Handwriting Workbook'), ('dysgraphia-highschool', 'Dysgraphia Workbook: High School'), ('adhd-5-minute-reset', 'The 5-Minute Reset')]),
  dict(
    slug='middle-school-grammar', asin='B0HTKND531', short='Middle School Grammar Workbook',
    cover='D:/kdp-aplus-v3/gram-middle-school/front-cover.jpg', interior='D:/kdp-grammar-research/UPLOAD/1-INTERIOR-grammar-6-8.pdf',
    title='Middle School Grammar Workbook for Grades 6-8',
    sub='10 Minutes a Day for Reluctant Writers. 180 Days of Grammar, Punctuation and Editing with Two Lines of Writing Max and Answers That Explain Why',
    tag='Ten minutes a day. One page. Two lines of writing, at most. Made for the kid who groans at the word writing.',
    facts=['238 pages', '8.5 x 11 in', 'Grades 6 to 8', '180 ten-minute days', 'Answers that explain why', 'Paperback, $17.99'],
    about=["This middle school grammar workbook was made for the kid who groans at the word writing. Every day is one page with the same four short tasks, so your child always knows what to do and is finished in about ten minutes.",
           "Spot it: circle or underline, no writing. Fix it: add the right marks to printed sentences, nothing to copy. Build it: write one short sentence, usually by filling a gap. Use it: write one sentence of your own. That is never more than two lines of handwriting a day.",
           "Inside: 36 weeks of grammar, punctuation and style for grades 6, 7 and 8, a rule box at the top of every page, a Day 5 check every week, six review weeks with a real-life message to fix, a placement check, a progress chart, an editing marks guide and a certificate. The answers at the back say why each one is right, so you do not need to be a grammar expert to check them."],
    who="Students in grades 6 to 8 who avoid writing, and the parents, tutors and homeschoolers who teach them. Good for homeschool, summer practice, tutoring or daily warm-ups at home.",
    pages=[3, 5, 11, 12, 15, 16, 9],
    related=[('no-word-list', 'No Word List: 100 Trivia Puzzles for Clever Teens'), ('dysgraphia-teens-vol2', 'Dysgraphia Workbook: Teens Volume 2'), ('dysgraphia-highschool', 'Dysgraphia Workbook: High School')])]

idx = open('index.html', encoding='utf-8').read()
data = OLD
for b in BOOKS:
    s = T.replace(O['title'], f"{b['title']}: {b['sub']}").replace(O['title'].split(':')[0], b['title'])
    s = s.replace(esc(O['tagline']), esc(b['tag'])).replace(O['tagline'], b['tag'])
    s = s.replace('dysgraphia-print-8-12', b['slug']).replace('B0HPMLLRM7', b['asin'])
    s = re.sub(r'<ul class="facts sans">.*?</ul>', '<ul class="facts sans">' + ''.join(f'<li>{f}</li>' for f in b['facts']) + '</ul>', s, flags=re.S)
    s = re.sub(r'(<section class="desc">\s*<h2>About this book</h2>\s*).*?(</section>)', lambda m: m.group(1) + ''.join(f'    <p>{p}</p>\n' for p in b['about']) + m.group(2), s, flags=re.S)
    s = re.sub(r'<div class="who sans">.*?</div>', f'<div class="who sans">{b["who"]}</div>', s, flags=re.S)
    shelf = ''.join(f'    <a class="mini" href="{sl}.html"><img src="../assets/{sl}.jpg" alt="{esc(t)} cover" loading="lazy" /><h3>{esc(t)}</h3></a>\n' for sl, t in b['related'])
    s = re.sub(r'(<div class="shelf sans">\n).*?(  </div>\n</section>)', lambda m: m.group(1) + shelf + m.group(2), s, flags=re.S)
    s = s.replace('Dysgraphia Workbooks', 'Handwriting, Learning &amp; Focus')   # crumb and kicker: these two sit on the learning shelf
    for bad in ('Older Kids', '8-12', '8 to 12', '174', '81 ', '12.99', 'Shaded'):
        assert bad not in s, ('template leftover', bad, b['slug'], s[max(0, s.find(bad) - 80):s.find(bad) + 80])
    im = Image.open(b['cover']).convert('RGB'); im.thumbnail((900, 1200)); im.save(f"assets/{b['slug']}.jpg", quality=88)
    os.makedirs(f"assets/samples/{b['slug']}", exist_ok=True)
    doc = fitz.open(b['interior'])
    for k, p in enumerate(b['pages'], 1):
        px = doc[p - 1].get_pixmap(dpi=150); pg = Image.frombytes('RGB', (px.width, px.height), px.samples)
        full = pg.copy(); full.thumbnail((1200, 1600)); full.save(f"assets/samples/{b['slug']}/{k}.jpg", quality=85)
        th = pg.copy(); th.thumbnail((400, 520)); th.save(f"assets/samples/{b['slug']}/{k}-thumb.jpg", quality=80)
    open(f"books/{b['slug']}.html", 'w', encoding='utf-8').write(s)
    data = [x for x in data if x['slug'] != b['slug']]
    data.append({"slug": b['slug'], "asin": b['asin'], "title": f"{b['title']}: {b['sub']}", "short": b['short'], "cover": b['slug'] + '.jpg',
                 "shelf": "learning", "shelf_name": "Handwriting, Learning & Focus", "tagline": b['tag'], "who": b['who'], "facts": b['facts'],
                 "samples": 7, "description": b['about'], "related": ["learning"]})
    entry = json.dumps({b['slug']: {"asin": b['asin'], "url": f"https://www.amazon.com/dp/{b['asin']}", "short": b['short'] + " (new)", "cover": b['slug'] + '.jpg'}})[1:-1]
    idx = re.sub(r', "' + b['slug'] + r'": \{[^}]*\}', '', idx)
    idx = idx.replace('}};</script>', '}, ' + entry + '};</script>', 1)
    if f'"{b["slug"]},' not in idx and f',{b["slug"]},' not in idx:
        assert ',left-handed-tracing,' in idx
        idx = idx.replace(',left-handed-tracing,', f',{b["slug"]},left-handed-tracing,', 1)
    rest = re.sub(r'<div class="shelf sans">.*?</section>', '', s, flags=re.S)
    print('added', b['slug'], '| homepage mentions:', idx.count(b['slug']), '| "dysgraphia" left on the page outside related:', len(re.findall('ysgraphia', rest)))
json.dump(data, open('books.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
open('index.html', 'w', encoding='utf-8').write(idx)
