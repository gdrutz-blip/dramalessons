import re,html,os,shutil
from parse import lessons,deck
OUT='/home/claude/dramalessons'
RAND='https://gdrutz-blip.github.io/random/'
esc=html.escape
SECT=[('Foundations','Frozen pictures, narration, focus and sound.'),('Character & Voice','Voice, status, subtext and mood.'),('Improvisation','Accepting offers, objects, conflict and screen genres.'),('Drama for Change','Bystanders, forum theatre, media and the showcase.')]
order=[l['id'] for l in lessons]
starts=[deck['sections'][k]['start'] for k in ('s1','s2','s3','s4')]
sec_of={}
for i,l in enumerate(order):
    s=0
    for j,st in enumerate(starts):
        if order.index(st)<=i: s=j
    sec_of[l]=s

def split_items(body):
    body=body.strip()
    parts=re.split(r'\.\s+(?=\d+ )',body)
    items=[]
    for p in parts:
        m=re.match(r'(\d+)\s+(.*)',p.strip())
        if m: items.append(m.group(2).rstrip('.').strip())
    return items

def render_notes(notes):
    blocks=[b.strip() for b in notes.split('\n\n') if b.strip()]
    out=[]
    for b in blocks:
        m=re.match(r'^([A-Z]+)\s*\(([^)]*)\):\s*(.*)$',b,re.S)
        if m and m.group(1)!='LESSON':
            name,hint,body=m.groups(); items=split_items(body)
            label={'GROUPS':'Group prompts','OFFERS':'Offers to call'}.get(name,name.title())
            copy='\n'.join(items)
            lis=''.join(f'<li>{esc(x)}</li>' for x in items)
            out.append(f'<div class="nblock"><div class="nhead"><h3>{label}</h3><button class="copy" data-copy="{esc(copy,quote=True)}">Copy list</button></div><p class="hint">{esc(hint[0].upper()+hint[1:])}</p><ol>{lis}</ol></div>')
        elif b.startswith('LESSON PLAN'):
            lines=[x.strip() for x in b.split('\n')[1:] if x.strip()]
            rows=[]
            for ln in lines:
                mm=re.match(r'^([A-Za-z ]{3,22}):\s*(.*)$',ln)
                if mm: rows.append(f'<div class="prow"><dt>{esc(mm.group(1))}</dt><dd>{esc(mm.group(2))}</dd></div>')
                else: rows.append(f'<div class="prow"><dd>{esc(ln)}</dd></div>')
            out.append(f'<div class="nblock"><div class="nhead"><h3>Lesson plan</h3></div><dl class="plan">{"".join(rows)}</dl></div>')
    return ''.join(out)

def render_cards(cards):
    h=''
    for c in cards:
        inner=''
        for k,t in c:
            if k=='label': inner+=f'<p class="label">{esc(t)}</p>'
            elif k=='big': inner+=f'<p class="big">{esc(t)}</p>'
            else: inner+=f'<p class="ctext">{esc(t)}</p>'
        h+=f'<section class="card challenge">{inner}</section>'
    return h

HEAD='''<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;700&family=Rubik:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">'''

def lesson_page(i,l):
    prev=order[i-1] if i>0 else None; nxt=order[i+1] if i<len(order)-1 else None
    crit=''.join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><span>{esc(c)}</span></li>' for c in l['crit'])
    build=''.join(f'<li><span class="num">{n}</span><span>{esc(b)}</span></li>' for n,b in enumerate(l['build'],1))
    nav_prev=f'<a class="btn" href="{prev}.html" title="Previous (←)">‹ Prev</a>' if prev else '<span class="btn off">‹ Prev</span>'
    nav_next=f'<a class="btn" href="{nxt}.html" title="Next (→)">Next ›</a>' if nxt else '<span class="btn off">Next ›</span>'
    return f'''<!doctype html><html lang="en"><head>{HEAD}<title>{esc(l['title'])} · Drama</title></head>
<body class="lesson-page" data-rand="{RAND}">
<header class="bar"><a class="home" href="index.html">☰ All lessons</a><div class="spacer"></div>
{nav_prev}{nav_next}
<button class="btn tgl" id="tn" aria-pressed="false" title="Teacher notes (N)">Teacher notes</button>
<button class="btn tgl" id="tr" aria-pressed="false" title="Randomizer (R)">Randomizer</button></header>
<div class="stage"><main class="lesson" id="lesson"><div class="wrap">
<div class="titlerow"><p class="eyebrow">Drama</p><h1>{esc(l['title'])}</h1></div>
<div class="cols"><div class="col">
<section class="card goal"><p class="label">Learning goal</p><p class="goaltext">{esc(l['goal'])}</p></section>
<section class="card crit"><p class="label">Success criteria</p><ul>{crit}</ul></section></div>
<div class="col">{render_cards(l['cards'])}
<section class="card build"><p class="label">Build</p><ol>{build}</ol></section></div></div>
<section class="notes" id="notes" hidden><h2>Teacher notes</h2>{render_notes(l['notes'])}</section>
</div></main>
<aside class="rpanel" id="rpanel" hidden><div class="rbar"><strong>Randomizer</strong><a href="{RAND}" target="_blank" rel="noopener">Open in new tab ↗</a></div><iframe id="rframe" title="Randomizer" data-src="{RAND}"></iframe></aside></div>
<script src="assets/app.js"></script></body></html>'''

def index_page():
    secs=''
    for j,(name,blurb) in enumerate(SECT):
        cards=''
        for l in lessons:
            if sec_of[l['id']]==j:
                cards+=f'<a class="lcard" href="{l["id"]}.html"><h3>{esc(l["title"])}</h3><p>{esc(l["goal"])}</p></a>'
        secs+=f'<section class="sec"><h2>{esc(name)}</h2><p class="blurb">{esc(blurb)}</p><div class="grid">{cards}</div></section>'
    return f'''<!doctype html><html lang="en"><head>{HEAD}<title>Grade 8 Drama</title></head>
<body class="index-page"><header class="bar"><span class="home">Grade 8 Drama</span><div class="spacer"></div><a class="btn" href="{RAND}" target="_blank" rel="noopener">Randomizer ↗</a></header>
<main class="wrap idx"><div class="titlerow"><p class="eyebrow">Drama</p><h1>Lessons</h1></div>
<p class="lead">Pick a lesson. Each page has the goal, success criteria and challenge for the board. Turn on <b>Randomizer</b> to split the screen, and <b>Teacher notes</b> for the plan and group prompts.</p>
{secs}</main></body></html>'''

os.makedirs(OUT+'/assets',exist_ok=True)
for i,l in enumerate(lessons): open(f'{OUT}/{l["id"]}.html','w',encoding='utf8').write(lesson_page(i,l))
open(OUT+'/index.html','w',encoding='utf8').write(index_page())
open(OUT+'/.nojekyll','w').write('')
shutil.copy('style.css',OUT+'/assets/style.css'); shutil.copy('app.js',OUT+'/assets/app.js')
print('ok',len(lessons))
