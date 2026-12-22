"""Puts the 3D look on every inner page (books, about, bonus, practice, readable). Only adds one marked block to each head and one script. Safe to run again."""
import re, glob
ART = {'reindeer':('#6af0d0','#04161f'),'star':('#ffd76a','#0b0a24'),'alien':('#2fe0d0','#04211f'),'quill':('#7fb4ff','#060f2b'),'owl':('#3fe0a0','#041a12'),'gramophone':('#ffb347','#241004'),'detective':('#ff6a5a','#1a0708'),'moth':('#e6a8ff','#160a26'),'ghost':('#c08aff','#12062b'),
 'axolotl':('#4fc8ff','#04182b'),'phoenix':('#ff8a3d','#260a05'),'redpanda':('#ffc35a','#1f1405'),'beetle':('#8dff7a','#071c08'),'cat':('#ff9a2e','#1c0d1f'),'cabinet':('#ffc65a','#1f1006'),'rider':('#ff8a3a','#121019'),'lion':('#8dff7a','#06190d'),'record':('#ff5a5a','#1f0507')}
OWN = {'into-the-wild':'owl','axolotl':'axolotl','axolotls-bold-easy':'axolotl','mythic-kingdoms':'phoenix','redpanda':'redpanda','bug-facts':'beetle','gross-book-of-why':'beetle','halloween-pocket-sudoku':'cat','advent-doors':'cabinet','halloween-grayscale-vol2':'rider','animal-football':'lion','records-dont-lie':'record','whodunit-naughty-list':'detective','sea-otter':'axolotl','where-you-are-now':'moth','about':'star','bonus':'ghost','bonus-whodunit':'detective','practice':'quill','readable':'quill'}
RULES = [('halloween','ghost'),('christmas','reindeer'),('dysgraphia|handed|handwriting|writing|grammar|adhd','quill'),('big-book','alien'),('whodunit','detective'),('women|born|chair|sciatica|dementia|memory|^puzzles','gramophone'),('mosaic|seek|word-list|wild','owl'),('.','star')]
ART_URL = 'https://ainjection.github.io/gentle-bookshop/packs/art/'  # full address: a relative url() in a CSS variable resolves against book.css, not the page
n = 0
for f in sorted(glob.glob('books/*.html')) + ['about.html','bonus.html','bonus-whodunit.html','practice/index.html','readable/index.html']:
    f = f.replace('\\','/'); up = '../' if '/' in f else ''; k = f.split('/')[0] if f.endswith('index.html') else f.split('/')[-1][:-5]
    a = OWN.get(k) or next(v for r, v in RULES if re.search(r, k)); c, d = ART[a]
    s = open(f, encoding='utf8', newline='').read(); s = re.sub(r'<!--3d-->.*?<!--/3d-->', '', s, flags=re.S)
    head = f'<!--3d--><meta name="theme-color" content="#07060b"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,800&family=Nunito:wght@400;700;800;900&display=swap"><link rel="stylesheet" href="{up}book.css"><style>:root{{--c:{c};--deep:{d};--w:url({ART_URL}{a}-w2.webp);--s:url({ART_URL}{a}-s.webp)}}</style><!--/3d-->'
    tilt = "<!--3d--><script>addEventListener('pointermove',e=>{const s=document.documentElement.style;s.setProperty('--rx',e.clientX/innerWidth-.5);s.setProperty('--ry',e.clientY/innerHeight-.5)},{passive:true})</script><!--/3d-->"
    assert s.count('</head>') == 1 and s.count('</body>') == 1, f
    open(f, 'w', encoding='utf8', newline='').write(s.replace('</head>', head + '</head>').replace('</body>', tilt + '</body>')); n += 1
print(n, 'pages')
