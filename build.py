"""Builds the site into docs/. Run: python build.py   (needs only Python)
Edit content/ and run it again. Images are copied in once by import_images.py."""
import html, json, pathlib, re
R = pathlib.Path(__file__).resolve().parent; C = R/'content'; O = R/'docs'
esc = html.escape
site = json.loads((C/'site.json').read_text(encoding='utf-8'))
emails = json.loads((C/'emails.json').read_text(encoding='utf-8'))
images = json.loads((C/'images.json').read_text(encoding='utf-8'))
face = (C/'face.svg').read_text()
NAV = [('puzzles', 'Puzzles'), ('emails', 'Emails'), ('documents', 'Documents'), ('links', 'Links'), ('timeline', 'Timeline'), ('solved', 'Solved')]
PAGES = {1: ('Want to meet red? then', 'Posted 29 August 2026', 'Mostly solved. It hides an email address that Red answers from.'),
         2: ('Get in while you still can', 'Posted 5 September 2026', 'Partly solved. The clock and the word list are still open.'),
         3: ('Happy Anniversary', 'Posted 23 September 2026', 'Mostly open. Rings of numbers, a pathway and a list of binary.'),
         4: ('No title', 'Released in November 2026', 'Almost entirely open. Its glyph cipher has not been read.')}

# ---------- small Markdown converter, enough for the write-ups ----------
def inline(s):
    codes = []
    def keep(m): codes.append('<code>'+esc(m[1])+'</code>'); return f'\0{len(codes)-1}\0'
    s = esc(re.sub(r'`([^`]+)`', keep, s), quote=False)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])', r'<i>\1</i>', s)
    return re.sub('\0(\\d+)\0', lambda m: codes[int(m[1])], s)
def cells(l): return [c.replace('\\|', '|').strip() for c in re.split(r'(?<!\\)\|', l.strip())[1:-1]]
ITEM = re.compile(r'^(\s*)([-*]|\d+\.)\s+(.*)')
def md(text):
    L = text.splitlines(); out = []; i = 0
    special = lambda l: not l.strip() or re.match(r'#{1,6} |```|\|', l) or ITEM.match(l) or re.fullmatch(r'-{3,}', l.strip())
    while i < len(L):
        l = L[i]
        if not l.strip(): i += 1
        elif l.startswith('```'):
            j = i+1
            while j < len(L) and not L[j].startswith('```'): j += 1
            out.append('<pre>'+esc('\n'.join(L[i+1:j]))+'</pre>'); i = j+1
        elif m := re.match(r'(#{1,6}) (.*)', l): out.append(f'<h{len(m[1])}>{inline(m[2])}</h{len(m[1])}>'); i += 1
        elif re.fullmatch(r'-{3,}', l.strip()): i += 1
        elif l.startswith('|'):
            rows = []
            while i < len(L) and L[i].startswith('|'): rows.append(cells(L[i])); i += 1
            th = ''.join(f'<th>{inline(c)}</th>' for c in rows[0])
            out.append('<div class="scroll" tabindex="0"><table><thead><tr>'+th+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{inline(c)}</td>' for c in r)+'</tr>' for r in rows[2:])+'</tbody></table></div>')
        elif l.startswith('    '):
            b = []
            while i < len(L) and (L[i].startswith('    ') or (not L[i].strip() and i+1 < len(L) and L[i+1].startswith('    '))): b.append(L[i][4:]); i += 1
            out.append('<pre>'+esc('\n'.join(b))+'</pre>')
        elif m := ITEM.match(l):
            items = []; 
            while i < len(L):
                if m := ITEM.match(L[i]): items.append([len(m[1]), m[2][0].isdigit(), m[3]])
                elif L[i].startswith('  ') and L[i].strip(): items[-1][2] += ' '+L[i].strip()
                elif L[i].strip() and not special(L[i]) and L[i-1].strip(): items[-1][2] += ' '+L[i].strip()
                else: break
                i += 1
            stack = []; s = ''
            for d, num, t in items:
                tag = 'ol' if num else 'ul'
                while stack and stack[-1][0] > d: s += f'</li></{stack.pop()[1]}>'
                if stack and stack[-1][0] == d: s += '</li>'
                else: stack.append((d, tag)); s += f'<{tag}>'
                s += '<li>'+inline(t)
            while stack: s += f'</li></{stack.pop()[1]}>'
            out.append(s)
        else:
            b = [l.strip()]; i += 1
            while i < len(L) and not special(L[i]): b.append(L[i].strip()); i += 1
            out.append('<p>'+inline(' '.join(b))+'</p>')
    return '\n'.join(out)

# ---------- status board ----------
WORD = {'SOLVED': 'Solved', 'OPEN': 'Open', 'THEORY': 'Theory', 'DEAD': 'Ruled out', 'NOISE': 'Noise'}
status = {}; key = None
for l in (C/'status.md').read_text(encoding='utf-8').splitlines():
    if l.startswith('## '): key = l[3:].split(' —')[0].split(' (')[0].strip(); status[key] = []
    elif key and l.startswith('|') and not re.match(r'\|\s*(Piece|-)', l):
        p, s, n = cells(l); w = re.match('[A-Z]+', s)[0]; q = re.search(r'\((.*?)\)', s)
        n = re.sub(r'\s*\(see (findings|doc-errata)\)', '', n)
        status[key].append((p, w, q[1] if q and q[1] != 'source' else '', n))
def rows(items, src=False):
    return '<ul class="status">'+''.join(f'<li><span class="chip {w.lower()}">{WORD[w]}</span><div><h3>{inline(p)}</h3>'
        + (f'<p>{inline(n)}</p>' if n else '')+(f'<p class="dim">{WORD[w]}: {inline(q)}</p>' if q else '')
        + (f'<p class="dim"><a href="{s[1]}">{s[0]}</a></p>' if src else '')+'</div></li>' for p, w, q, n, *s in items)+'</ul>'

# ---------- page shell ----------
def page(name, title, body, desc, cur='', cls=''):
    up = '../'*name.count('/')
    nav = ''.join(f'<a href="{up}{k}.html"{" aria-current=page" if k == cur else ""}>{v}</a>' for k, v in NAV)
    head = '' if cls == 'home' else f'<header><a class="brand" href="{up}index.html">{face.replace("<svg", "<svg aria-hidden=true")}<span>The Red <b>Puzzles</b></span></a><nav aria-label="Main">{nav}</nav></header>'
    t = 'The Red Puzzles' if cls == 'home' else f'{title} · The Red Puzzles'
    f = O/name; f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(t)}</title><meta name="description" content="{esc(desc)}"><meta name="theme-color" content="#000000">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{up}style.css"></head>
<body class="{cls}">{head}<main>{body}</main>
<footer><p>Made by solvers. Not run by Red, and not connected to The Mentalist.</p></footer></body></html>''', encoding='utf-8')
def intro(t, p): return f'<div class="intro"><h1>{t}</h1><p>{p}</p></div>'

# ---------- home ----------
BTN = [('puzzles', 'The puzzles', 'All four pages, full size'), ('emails', 'Emails sent by Red', 'Every reply we have'),
       ('documents', 'Documents', 'Master doc, write-ups, files'), ('links', 'Important links', 'Red’s accounts and ours'),
       ('timeline', 'Timeline', 'What happened, and when'), ('solved', 'What’s solved', 'And what is still open')]
page('index.html', '', f'''<div class="well" aria-hidden="true"><svg id="rings" viewBox="-500 -500 1000 1000"></svg><div class="face">{face}</div></div>
<div class="lead"><h1 aria-label="The Red Puzzles"><svg viewBox="0 0 600 262" aria-hidden="true">
<text x="0" y="88" font-size="112" font-weight="300" textLength="598" lengthAdjust="spacing">THE <tspan class="red">RED</tspan></text>
<text x="0" y="250" font-size="196" font-weight="700" textLength="600" lengthAdjust="spacingAndGlyphs">PUZZLES</text></svg></h1>
<p>Someone calling themselves Red has posted four puzzle pages since August 2026. This is where the solvers keep them, with Red’s emails and everything worked out so far.</p>
<nav class="buttons" aria-label="Main">{''.join(f'<a href="{k}.html"><b>{t}</b><span>{d}</span></a>' for k, t, d in BTN)}</nav></div>
<script src="rings.js"></script>''', 'The four Red puzzle pages, the emails sent by Red, documents, links and everything solved so far.', cls='home')

# ---------- puzzles ----------
main = {n: next(i for i in images if i['page'] == n and i['kind'] == 'main') for n in PAGES}
pic = lambda i, alt, lazy=True: f'<img src="img/{i["thumb"]}" width="{i["tw"]}" height="{i["th"]}" alt="{esc(alt)}"{" loading=lazy" if lazy else ""}>'
page('puzzles.html', 'The puzzles', intro('The puzzles', 'Four pages so far. Work through them in order: clues from page 1 have already opened parts of page 2.')
     + '<div class="cards">'+''.join(f'<a href="page-{n}.html">{pic(main[n], f"Puzzle page {n}", False)}<div><h2>Page {n}</h2><p><b>{esc(t)}</b></p><p>{d}</p><p class="dim">{when}</p></div></a>' for n, (t, when, d) in PAGES.items())+'</div>',
     'The four Red puzzle pages.', 'puzzles')
for n, (t, when, d) in PAGES.items():
    m = main[n]; g = ''
    for kind, h, p in (('levels', 'Brightness adjusted', 'Red hides faint marks just off the background colour. Stretching the brightness brings them out.'), ('crop', 'Close-ups', 'Enlarged details for reading.')):
        s = [i for i in images if i['page'] == n and i['kind'] == kind]
        if s: g += f'<section><h2>{h}</h2><p>{p}</p><div class="gallery">'+''.join(f'<figure><a href="img/{i["file"]}">{pic(i, i["name"])}</a><figcaption>{esc(i["name"])}</figcaption></figure>' for i in s)+'</div></section>'
    step = (f'<a href="page-{n-1}.html">Page {n-1}</a>' if n > 1 else '<span></span>')+(f'<a href="page-{n+1}.html">Page {n+1}</a>' if n < 4 else '')
    title = f'Page {n}: {t}' if n < 4 else 'Page 4'
    page(f'page-{n}.html', title, intro(esc(title), f'{when}. {d}')+f'''<div class="split"><figure class="sheet"><a href="img/{m["file"]}">{pic(m, f"Puzzle page {n}, complete", False)}</a>
<figcaption><a href="img/{m["file"]}">Open full size</a> ({m["w"]} × {m["h"]}). Shared copies get compressed, so very faint marks may be lost.</figcaption></figure>
<section><h2>Where each piece stands</h2>{rows(status[f"Page {n}"])}</section></div>{g}<nav class="step" aria-label="Other pages">{step}</nav>''', f'Red puzzle page {n}: full image, close-ups and what has been solved.', 'puzzles')

# ---------- emails ----------
E = ''
for num, e in enumerate(emails, 1):
    E += f'<article class="mail" id="{e["img"]}"><div class="about"><h2>{num}. {e["title"]}</h2><p class="dim">{e["date"]}</p>'
    if e.get('note'): E += f'<p>{e["note"]}</p>'
    if e.get('solution'): E += f'<details><summary>Show the solution</summary><p>{e["solution"]}</p><p><a href="{e["link"][0]}">{e["link"][1]}</a></p></details>'
    E += f'<p><a href="img/emails/{e["img"]}.webp">See the screenshot</a></p></div><blockquote>'+''.join(f'<p>{p}</p>' for p in e['body'])+'</blockquote></article>'
page('emails.html', 'Emails sent by Red', intro('Emails sent by Red', f'Solving page 1 gives an email address, and Red sometimes writes back. These are the {["zero","one","two","three","four","five","six","seven","eight","nine","ten"][len(emails)] if len(emails) < 11 else len(emails)} replies we have, numbered in the order the solvers listed them, with Red’s own spelling, colours and emphasis.')
     + E+'<div class="callout"><h2>Have one we don’t?</h2><p>Share it with the solvers, and cover your own address first. Please don’t spam Red: replies only seem to come for real progress.</p></div>', 'Every email reply from Red that the solvers have collected.', 'emails')

# ---------- documents and write-ups ----------
docs = []
for f in sorted((C/'findings').glob('*.md'), reverse=True):
    text = f.read_text(encoding='utf-8'); t = re.match('# (.*)', text)[1]
    k = re.search(r'_(p\d|step4)', f.stem); two = re.search(r'p\d-p\d|all-pages', f.stem)
    g = 'Several pages and emails' if two or not k else 'Page 3' if k[1] == 'step4' else 'Page '+k[1][1]
    docs.append((g, t, f.stem))
    page(f'findings/{f.stem}.html', t, '<article class="prose">'+md(text)+'<p class="dim back"><a href="../documents.html">All documents</a></p></article>', 'A solver write-up on the Red puzzles.', 'documents')
FILES = [('p1_facts', 'Page 1: solved facts'), ('p2_clock', 'Page 2: clock letters'), ('p2_red_box', 'Page 2: red box bits'), ('p2_word_list', 'Page 2: word list'), ('p3_facts', 'Page 3: pathway text'),
         ('p3_step4_ring', 'Page 3: ring numbers'), ('p3_binary', 'Page 3: binary list'), ('p4_facts', 'Page 4: text and shapes'), ('p4_glyphs', 'Page 4: glyph cipher'), ('p4_number_arcs', 'Page 4: number strings')]
def linklist(items): return '<ul class="links">'+''.join(f'<li><a href="{esc(u)}">{esc(t)}</a>'+(f'<p>{esc(d)}</p>' if d else '')+'</li>' for t, u, d in items)+'</ul>'
day = lambda s: f'{int(s[8:10])} {["Oct", "Nov", "Dec"][int(s[5:7])-10] if int(s[5:7]) > 9 else s[5:7]} {s[:4]}'
page('documents.html', 'Documents', intro('Documents', 'The team’s main documents, a write-up for each thing tested, and the puzzle text typed out so you can use it.')
     + '<section><h2>Main documents</h2>'+linklist(site['links'][0]['items'])+'</section><section><h2>Write-ups</h2><p>Each one covers what was tried and what came of it. Most are dead ends, kept so nobody has to repeat them.</p>'
     + ''.join(f'<h3 class="group">{g}</h3>'+linklist([(t, f'findings/{s}.html', day(s)) for k, t, s in docs if k == g]) for g in ('Page 1', 'Page 2', 'Page 3', 'Page 4', 'Several pages and emails') if any(k == g for k, *_ in docs))
     + '</section><section><h2>Puzzle text as files</h2><p>Plain text, with notes on lines starting with #.</p>'+linklist([(t, f'files/{k}.txt', '') for k, t in FILES])+'</section>', 'Documents, write-ups and puzzle text files.', 'documents')

# ---------- links, timeline, solved ----------
L = json.loads(json.dumps(site['links']))
if site['discord']: L[0]['items'].append(['Solvers’ Discord', site['discord'], 'Where the solving happens.'])
page('links.html', 'Important links', intro('Important links', 'Where the puzzles were posted, and where the solvers work on them.')+''.join(f'<section><h2>{g["group"]}</h2>{linklist(g["items"])}</section>' for g in L)
     + '<div class="callout"><h2>Red’s email</h2><p>The address is the answer to a cipher on <a href="page-1.html">page 1</a>. Only write if you have real progress to show.</p></div>', 'Links to Red’s accounts and the solvers’ documents.', 'links')
page('timeline.html', 'Timeline', intro('Timeline', 'From the first post to the latest break.')+'<ol class="time">'+''.join(f'<li><time>{d}</time><div><h2><a href="{u}">{t}</a></h2><p>{p}</p></div></li>' for d, t, p, u in site['timeline'])+'</ol>', 'What happened in the Red puzzles, and when.', 'timeline')
allp = [(p, w, q, n, k, 'emails.html' if k.startswith('Emails') else k.lower().replace(' ', '-')+'.html') for k, v in status.items() for p, w, q, n in v]
page('solved.html', 'What’s solved', intro('What’s solved', 'Every piece of every page in one place. This page gives answers away.')
     + ''.join(f'<section><h2>{h}</h2><p>{p}</p>{rows([a for a in allp if a[1] in ws], True)}</section>' for h, p, ws in (('Solved', 'Checked, and it works.', ['SOLVED']), ('Theories', 'They fit, but nothing proves them yet.', ['THEORY']), ('Still open', 'Nobody has cracked these.', ['OPEN']), ('Ruled out', 'Tested and empty, or judged a distraction.', ['DEAD', 'NOISE']))), 'What has been solved in the Red puzzles, and what is still open.', 'solved')
(O/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 700"><rect width="700" height="700" rx="120" fill="#a62120"/><g fill="#fff" transform="translate(6 -11)">'+re.search('<svg[^>]*>(.*)</svg>', face, re.S)[1]+'</g></svg>')
(O/'.nojekyll').touch()
print('built', len(list(O.rglob('*.html'))), 'pages')
