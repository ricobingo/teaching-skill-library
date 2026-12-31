#!/usr/bin/env python3
"""Looks for activity ideas. The teacher never sees this list.

  ideas.py "use it freely"          ideas for one job. Run it again: it mixes them
  ideas.py "use it freely" calm     only calm ones (or: active)
  ideas.py "use it freely" all      every one
  ideas.py guess partner            ideas with these words in them
  ideas.py A150 A114                these ideas, step by step

Jobs: warm up, guess before reading, show meaning, say it well, practise with help,
read for main idea, read for details, use it freely, remember it, check everyone

The teacher's own ideas: put an ideas.json of the same shape on the bookshelf.
"""
import sys,os,json,random
sys.dont_write_bytecode=True
from book import shelf
I=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ideas.json'),encoding='utf-8'))
mine=os.path.join(shelf()[0] or '','ideas.json')
if shelf()[0] and os.path.exists(mine): I=json.load(open(mine,encoding='utf-8'))+I
def main():
    a=' '.join(sys.argv[1:]).lower().split()
    if not a or a[0] in('-h','--help'): return print(__doc__)
    one=[c for c in I if c['id'].lower() in a]
    for c in one:
        for k,v in c.items(): print('%s: %s'%(k,'\n  - '+'\n  - '.join(v) if isinstance(v,list) and k=='steps' else ', '.join(v) if isinstance(v,list) else v))
        print()
    if one: return
    mood=[{'calm':'settle','active':'stir'}[x] for x in a if x in('calm','active')]; every='all' in a
    q=[x for x in a if x not in('calm','active','all')]; job=' '.join(q)
    r=[c for c in I if job in [j.lower() for j in c.get('jobs',[])]] or [c for c in I if all(w in json.dumps(c,ensure_ascii=False).lower() for w in q)]
    if mood: r=[c for c in r if c.get('mood')==mood[0]]
    random.shuffle(r); seen={}; best=[]
    for c in sorted(r,key=lambda c:seen.setdefault(c['kind'],len(seen))):      # different kinds first
        if every or sum(x['kind']==c['kind'] for x in best)<2: best.append(c)
    if not every: best=best[:14]
    for c in best: print('%s  %s (%s): %s'%(c['id'],c['name'],c['kind'],c['glance']))
    print('%d of %d shown. Open some with their numbers, or add “all”.'%(len(best),len(r)))
main()
