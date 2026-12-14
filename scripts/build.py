"""Build a self-contained Review Helper HTML. Python 3.9+, no packages."""
import argparse,json,re
from pathlib import Path
def check(condition, message):
    if not condition: raise ValueError(message)
def check_translation(d):
    """Keep selections, links and progress aligned when changing languages."""
    if 'en' not in d:
        return
    en=d['en']
    check(isinstance(en,dict) and set(en)<=set('title note locator nodes edges routes pairs'.split()),'invalid en object')
    rows=en.get('nodes',[])
    check(len(rows)==len(d['nodes']),'English node count mismatch')
    for src,row in zip(d['nodes'],rows):
        check(len(row)==17 and all(row[k]==src[k] for k in (0,3,4,15,16)),f'English node mismatch: {src[0]}')
        check(all(isinstance(row[k],str) and row[k].strip() for k in [1,2,*range(5,15)]),src[0]+' missing English text')
    for k in (1,2,14):
        matches={(a[k],b[k]) for a,b in zip(d['nodes'],rows)}
        check(len(matches)==len({a for a,b in matches})==len({b for a,b in matches}),'inconsistent translation in column '+str(k))
    def shape(r):
        if isinstance(r,str): return r
        check(len(r)==3 and r[0],'invalid decision')
        return (shape(r[1]),shape(r[2]))
    for k,signature in [('routes',shape),('edges',lambda x:x[:3]),('pairs',lambda x:x[1:])]:
        check(list(map(signature,d.get(k,[])))==list(map(signature,en.get(k,[]))),'English structure mismatch: '+k)
    for r in en.get('edges',[]):check(len(r)==4 and r[3],'English edge label')
    for r in en.get('pairs',[]):check(r[0],'English comparison label')

def build(d, assets):
    ids=set()
    for k in ('title','key','nodes','edges'):
        check(d.get(k) or (k=='edges' and d.get(k)==[]), k)
    for n in d['nodes']:
        check(len(n)==17 and all(isinstance(n[i],str) and n[i].strip() for i in [0,1,2,*range(5,15)]),f'node fields {n[:3]}')
        i,g,u,a,b=n[:5]
        check(re.fullmatch('[A-Za-z0-9_-]+',i) and i not in ids,i)
        ids.add(i)
        check(isinstance(a,int) and isinstance(b,int) and 1<=a<=b and (u not in d.get('pages',{}) or b<=len(d['pages'][u])),i+' pages')
        check(n[16] in ('','gd','newton','convex','cone','kkt','hessian','smooth','strong'),i+' lab')
    for i,j,t,label in d['edges']:
        check(i in ids and j in ids and i!=j and t in range(6) and label,[i,j])
    def branch(x):
        if isinstance(x,str): check(x in ids,x)
        else:
            check(len(x)==3 and x[0],x)
            branch(x[1]);branch(x[2])
    for x in d.get('routes',[]):branch(x)
    for _,i,j in d.get('pairs',[]):check(i in ids and j in ids,[i,j])
    check_translation(d)
    raw=json.dumps(d,ensure_ascii=False,allow_nan=False).replace('<',r'\u003c')
    return (assets/'review.html').read_text(encoding='utf8').replace('/*DATA*/',raw)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--pages',type=Path)
    a=p.parse_args()
    check(a.output.suffix.lower()=='.html' and a.output.resolve()!=a.source.resolve(),'choose a separate .html')
    d=json.loads(a.source.read_text(encoding='utf-8-sig'))
    if a.pages:d['pages']=json.loads(a.pages.read_text(encoding='utf-8-sig'))
    a.output.write_text(build(d,Path(__file__).resolve().parents[1]/'assets'),encoding='utf8')
    print(a.output,len(d['nodes']),'topics',len(d['edges']),'links')
