"""Rebuilds public/desktop and public/mobile (Dutch and English) from tools/base + tools/content.py.
Run: pip install beautifulsoup4 fonttools brotli && python3 tools/build.py"""
import re, os, shutil, glob
from urllib.parse import quote
from bs4 import BeautifulSoup
from fontTools.ttLib import TTFont
from content import *
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
clean = lambda t: re.sub(r'\s+', ' ', t).replace('\u200b', '').strip()
blank = lambda t: not t.strip(' \n\t\u200b\xa0')
norm = lambda k: tuple(clean(x) for x in ((k,) if isinstance(k, str) else k))
TT = {norm(k): (norm(k), k, v) for k, v in T.items()}
missing = set()
FONT = TTFont(R + '/public/assets/fonts/4426daee210b.woff2'); CM = FONT.getBestCmap()
def text_width(t, px=15): return sum(FONT['hmtx'][CM[ord(c)]][0] for c in t) / FONT['head'].unitsPerEm * px

def translate(el, i):
    nodes = [x for x in el.find_all(string=True) if not blank(x)]
    if not nodes: return
    k = tuple(clean(x) for x in nodes)
    if k not in TT:
        missing.add(k); return
    new = TT[k][2][i]
    if new is SAME: return
    new = (new,) if isinstance(new, str) else new
    assert len(new) == len(nodes), k
    for n, t in zip(nodes, new): n.replace_with(t)

def label(t, i):
    for D in (A, T):
        if t in D: return D[t][i] or t
    missing.add(('LABEL', t)); return t

for d in ('desktop', 'mobile'): shutil.rmtree(f'{R}/public/{d}', ignore_errors=True)
for dev in ('desktop', 'mobile'):
    for src, paths, titles, descs in PAGES:
        for i, lang in enumerate(('nl', 'en')):
            s = BeautifulSoup(open(f'{R}/tools/base/{dev}/{src}.html').read(), 'html.parser'); other = 'en' if lang == 'nl' else 'nl'
            blocks = ['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6']
            for b in s.body.find_all(blocks): translate(b, i)
            for x in list(s.body.find_all(string=True)):
                if not blank(x) and not x.find_parent(blocks + ['style', 'script']): x.replace_with(label(clean(x) if clean(x) in T or clean(x) in A else x.strip(), i))
            for e in s.body.find_all(True):
                for a in ('alt', 'aria-label'):
                    if e.get(a): e[a] = label(e[a], i)
            # links
            for a in s.find_all('a'):
                h = a.get('href', '')
                if 'calendly.com' in h:
                    a['href'] = f'mailto:{EMAIL}?subject={quote(MAIL_SUBJECT[lang])}'
                    for x in ('target', 'rel'): a.attrs.pop(x, None)
                elif h.startswith('mailto:'): a['href'] = 'mailto:' + EMAIL
                elif h == '/' and a.get_text(strip=True) == ('Wie ben ik?', 'About me')[i]: a['href'] = PAGES[0][1][lang] + '#comp-ktvzeg62'
                elif h.startswith('/'):
                    p, _, frag = h.partition('#')
                    if frag == 'comp-kyou6mhd': frag = 'comp-ktvzeg62'  # the original marker sits below the bio on phones
                    for q in PAGES:
                        if p.strip('/') == ('' if q[0] == 'index' else q[0]): a['href'] = q[1][lang] + ('#' + frag if frag else '')
            # menu widths follow the text (Wix did this with a script)
            for li in s.select('#comp-kk6d2otv li[data-index]'):
                if li.find('a'): li['style'] = re.sub(r'^width:\s*\d+px', f'width: {round(text_width(li.get_text(strip=True)) + 60)}px', li['style'])
            # language switch
            sw = '<nav class="lang" aria-label="%s">' % ('Taal', 'Language')[i]
            sw += ''.join(f'<a href="{paths[l]}" lang="{l}" hreflang="{l}"{" aria-current=true" if l == lang else ""}>{n}</a>' for l, n in (('nl', 'Nederlands'), ('en', 'English'))) + '</nav>'
            s.find('header').append(BeautifulSoup(sw, 'html.parser'))
            # head
            s.html['lang'] = lang; s.title.string = titles[lang]
            for m in s.find_all('meta'):
                k = m.get('name') or m.get('property') or ''
                if k in ('robots', 'description', 'skype_toolbar') or k.startswith(('og:', 'twitter:')): m.decompose()
            e = lambda t: t.replace('&', '&amp;').replace('"', '&quot;')
            url = lambda l: SITE + paths[l]
            s.head.append(BeautifulSoup(f'''<meta name="description" content="{e(descs[lang])}"/><link rel="canonical" href="{url(lang)}"/>
<link rel="alternate" hreflang="nl" href="{url('nl')}"/><link rel="alternate" hreflang="en" href="{url('en')}"/><link rel="alternate" hreflang="x-default" href="{url('nl')}"/>
<meta property="og:type" content="website"/><meta property="og:site_name" content="{BRAND}"/><meta property="og:title" content="{e(titles[lang])}"/><meta property="og:description" content="{e(descs[lang])}"/><meta property="og:url" content="{url(lang)}"/><meta property="og:locale" content="{'nl_NL' if lang == 'nl' else 'en_GB'}"/><meta property="og:image" content="{SITE}/assets/share.jpg"/><meta name="twitter:card" content="summary_large_image"/>''', 'html.parser'))
            out = f'{R}/public/{dev}' + ('/index' if paths[lang] == '/' else '/en/index' if paths[lang] == '/en' else paths[lang]) + '.html'
            os.makedirs(os.path.dirname(out), exist_ok=True); open(out, 'w').write(str(s))
urls = ''.join(f'<url><loc>{SITE}{p[l]}</loc>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{SITE}{p[x]}"/>' for x in ('nl', 'en')) + '</url>\n' for _, p, _, _ in PAGES for l in ('nl', 'en'))
open(R + '/public/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n')
open(R + '/public/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
for m in sorted(missing): print('NO TRANSLATION:', m)
print('built', len(glob.glob(R + '/public/*/**/*.html', recursive=True)), 'pages')
