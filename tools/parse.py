import json,re,glob,os
from bs4 import BeautifulSoup
SRC='/home/claude/src/project'
deck=json.load(open(SRC+'/deck.json'))
def txt(el): return re.sub(r'\s+',' ',el.get_text(' ',strip=True)).replace(' ,',',').replace(' .','.').replace(' ?','?').strip()
def style(el): return el.get('style','') or ''
def parse_slide(sid):
    s=BeautifulSoup(open(f'{SRC}/slides/{sid}.html',encoding='utf8').read(),'html.parser').section
    aside=s.find('aside'); notes=aside.get_text() if aside else ''
    aside and aside.extract()
    title=s.find('h2').get_text(strip=True)
    cols=s.find_all('div',recursive=False)[1].find_all('div',recursive=False)
    left,right=cols[0],cols[1]
    lc=left.find_all('div',recursive=False)
    goal=lc[0].find_all('p')[1].get_text(strip=True)
    crit=[p.get_text(strip=True) for p in lc[1].find_all('p')[1:]]
    rc=right.find_all('div',recursive=False)
    cards=[]
    for c in rc[:-1]:
        items=[]
        for p in c.find_all('p'):
            st=style(p); t=p.get_text(strip=True)
            if 'uppercase' in st: items.append(('label',t))
            elif 'Rubik' in st: items.append(('big',t))
            else: items.append(('text',t))
        # vocal dynamics: nested boxes
        cards.append(items)
    # vocal dynamics special: first child is a wrapper with label + line boxes
    build=[p.get_text(strip=True) for p in rc[-1].find_all('p')[1:]]
    build=[b for b in build if not re.fullmatch(r'\d',b)]
    return dict(id=sid,title=title,goal=goal,crit=crit,cards=cards,build=build,notes=notes.strip())
lessons=[parse_slide(i) for i in deck['order']]
if __name__=='__main__':
    for l in lessons:
        print(l['id'],'|',l['title'],'|',len(l['crit']),'crit',len(l['build']),'build',[ [k for k,_ in c] for c in l['cards']],len(l['notes']))
    print(deck['sections'])
