#!/usr/bin/env python3
"""Finds the coursebook pages from one sentence. The books stay on a private shelf, outside this skill.

  book.py "Today I'm teaching PU2 Unit 3, pages 32 to 33" lesson-folder    find the pages and save the pictures
  book.py --shelf                                                          which books are on the shelf
  book.py --sheet PU2                                                      sample pages with numbers, to check a new book

It answers READY (go on), or ASK (say this one thing to the teacher, then stop).
The shelf is a folder called "Lesson bookshelf" next to this skill, in the working folder or any folder above it,
or in the home folder. LESSON_SHELF can name another place. To add a book, read bookshelf.md.
"""
import sys,os,re,json,shutil
for o in (sys.stdout,sys.stderr):
    if hasattr(o,'reconfigure'): o.reconfigure(errors='replace')
K=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(K); NAME='Lesson bookshelf'; MOST=4
NUM=dict(zip('one two three four five six seven eight nine ten eleven twelve'.split(),range(1,13)))
CN={c:i for i,c in enumerate('零一二三四五六七八九')}

def shelf():
    p=[os.environ.get('LESSON_SHELF') or '',os.path.join(os.path.dirname(S),NAME)]; d=os.getcwd()
    while True:
        p.append(os.path.join(d,NAME))
        if os.path.dirname(d)==d: break
        d=os.path.dirname(d)
    for x in p+[os.path.join(os.path.expanduser('~'),NAME)]:
        if x and os.path.exists(os.path.join(x,'shelf.json')): return x,json.load(open(os.path.join(x,'shelf.json'),encoding='utf-8'))
    return None,{}

def cn(s):
    if s.isdigit(): return int(s)
    if s in NUM: return NUM[s]
    if '十' in s: a,b=s.split('十',1); return CN.get(a,1)*10+(CN.get(b,0) if b else 0)
    return CN.get(s)

def read(s,books):
    """the sentence -> book, unit, pages"""
    t=' '+s.lower().replace('’',"'").replace('–','-').replace('—','-').replace('～','-').replace('~','-')+' '
    t=re.sub(r'(?<=[a-z])-(?=\d)',' ',t); hit=None
    for k,b in books.items():
        for n in b['names']:
            r=r'(?<![a-z0-9])(?<!\bi )'+r'\s*'.join(re.escape(w) for w in re.findall(r'[a-z]+|\d+|[^\sa-z\d]+',n.lower()))+r'(?![0-9])(?!\s*(?:nd|rd|th)\b)'
            m=re.search(r,t)
            if m and (not hit or len(m.group())>len(hit[1].group())): hit=(k,m)
    if hit: t=t[:hit[1].start()]+' ; '+t[hit[1].end():]
    N=r'(\d+|'+'|'.join(NUM)+r'|[一二三四五六七八九十]+)'
    unit=None; m=re.search(r'(?:\bunit|\bu)\s*\.?\s*'+N+r'(?![a-z0-9])',t) or re.search(r'第?\s*'+N+r'\s*(?:单元|課|课)',t)
    if m: unit=cn(m.group(1)); t=t[:m.start()]+' ; '+t[m.end():]
    to=r'\s*(?:-|to|till|until|through|and|&|到|至|和|、|,)\s*'; more=r'(?:p\.?\s*|page\s*|第)?'
    m=re.search(r'(?:\bpages?|\bpp?\.?)\s*(\d+)((?:'+to+more+r'\d+(?!\d|\s*(?:children|child|kids?|students?|learners?|people|min|minutes|hours?|years?|人|个|名|分钟|岁)))*)',t) \
      or re.search(r'第?\s*(\d+)\s*页?((?:'+to+more+r'\d+)*)\s*页',t) or re.search(r'(?<!\d)(?<!aged )(?<!ages )(?<!age )(\d+)(\s*(?:-|to|到|至)\s*\d+)(?!\d|\s*(?:children|kids|students|learners|min|years|个|名|人|分钟|岁))',t)
    pages=[]
    if m:
        a=int(m.group(1)); pages=[a]
        for sep,b in re.findall(r'(-|to|till|until|through|and|&|到|至|和|、|,)\s*(?:p\.?\s*|page\s*|第)?(\d+)',m.group(2)):
            b=int(b); pages+=[b] if sep in('and','&','和','、',',') or b<=pages[-1] else range(pages[-1]+1,b+1)
        pages=sorted(set(pages))
    return hit and hit[0],unit,pages

def unit_of(b,p):
    if p in b.get('reviews',[]): return None
    u=[x for x in b['units'] if x[2]<=p]; return u[-1] if u else None
def ends(b,u):
    s=[x[2] for x in b['units'] if x[2]>u[2]]; e=(s[0]-1) if s else None
    if e is None: r=[x for x in b.get('reviews',[]) if x>u[2]]; return (r[0]-1) if r else None
    while e in b.get('reviews',[]): e-=1
    return e
def span(p):
    if len(p)==1: return 'page %d'%p[0]
    if p==list(range(p[0],p[-1]+1)) and len(p)>2: return 'pages %d to %d'%(p[0],p[-1])
    return 'pages '+', '.join(map(str,p[:-1]))+' and %d'%p[-1]

def engine():
    try: import pymupdf; return pymupdf
    except ImportError: pass
    if shutil.which('uv') and not os.environ.get('LESSON_UV'):
        os.environ['LESSON_UV']='1'; os.execvp('uv',['uv','run','-q','--with','pymupdf','python',os.path.abspath(__file__)]+sys.argv[1:])
    sys.exit('This tool needs pymupdf. Run: python3 -m pip install pymupdf')

def ask(x): print('ASK\n'+x); sys.exit(2)

def main():
    a=sys.argv[1:]
    if not a or a[0] in('-h','--help'): return print(__doc__)
    where,B=shelf(); have=', '.join(b['title'] for b in B.values()); photo='Please send a photo of the page, or the book as a PDF. I only need the PDF once.'
    if a[0]=='--shelf':
        if not B: return print('There is no shelf yet. Read bookshelf.md.')
        print(where)
        for k,b in B.items(): print('- %s (%s): %s%s'%(b['title'],k,'on the shelf' if os.path.exists(os.path.join(where,b['file'])) else 'THE FILE IS MISSING',', with the Teacher’s Book' if b.get('teachers') else ', no Teacher’s Book'))
        return
    if a[0]=='--sheet': return sheet(where,B[a[1]],a[1])
    if len(a)<2: sys.exit('Give the sentence and the lesson folder.')
    if not B: ask('I don’t have your books yet. '+photo)
    k,unit,pages=read(a[0],B); out=a[1]
    if not k: ask('I can’t tell which book, or it isn’t on the shelf. I have %s.\nIf you know the book from the sentence, say it isn’t on the shelf yet. If not, ask: “Which book is it?”\n%s'%(have,photo))
    b=B[k]; U={u[0]:u for u in b['units']}; src=os.path.join(where,b['file'])
    if not os.path.exists(src): ask('%s is on my list, but the file is missing. %s'%(b['title'],photo))
    if unit and unit not in U: ask('%s has no Unit %d. It has Units 1 to %d. Which unit is it?'%(b['title'],unit,max(U)))
    if not pages:
        if not unit: ask('Which pages of %s are you teaching?'%b['title'])
        e=ends(b,U[unit]); ask('%s, Unit %d, “%s”, starts on page %d%s. Which pages are you teaching?'%(b['title'],unit,U[unit][1],U[unit][2],' and ends on page %d'%e if e else ''))
    mu=engine(); doc=mu.open(src); last=len(doc)-b['add']-1
    if pages[-1]>last or pages[0]<4: ask('%s has no lesson on %s. Which pages do you mean?'%(b['title'],span([p for p in pages if p>last or p<4])))
    note=[]; found=unit_of(b,pages[0])
    if unit and any((unit_of(b,p) or [None])[0]!=unit for p in pages):
        e=ends(b,U[unit]); note.append('%s %s not in Unit %d: that unit is %s. I’m using the pages you said.'%(span(pages).capitalize(),'is' if len(pages)==1 else 'are',unit,'pages %d to %d'%(U[unit][2],e) if e else 'from page %d'%U[unit][2]))
    rest=[]
    if len(pages)>MOST:
        n=-(-len(pages)//MOST); size=-(-len(pages)//n); parts=[pages[i:i+size] for i in range(0,len(pages),size)]; pages,rest=parts[0],parts[1:]
        note.append('That is more than one lesson. I’m starting with %s. Next: %s.'%(span(pages),'; '.join(span(r) for r in rest)))
    if os.path.exists(os.path.join(out,'lesson.json')): sys.exit('%s already holds a lesson. Give a new folder.'%out)
    os.makedirs(out,exist_ok=True); files=[]
    for f in os.listdir(out):
        if re.fullmatch(r'(page|teachers-book)-\d+\.jpg',f): os.remove(os.path.join(out,f))
    def save(rects,name,w):
        """rects: (document, pdf page, left, top) in page widths and heights"""
        one=rects[0][0][rects[0][1]].rect; cols=1+max(r[2] for r in rects); rows=1+max(r[3] for r in rects)
        d=mu.open(); pg=d.new_page(width=one.width*cols,height=one.height*rows)
        for q,i,x,y in rects: pg.show_pdf_page(mu.Rect(x*one.width,y*one.height,(x+1)*one.width,(y+1)*one.height),q,i)
        z=w/one.width; pg.get_pixmap(matrix=mu.Matrix(z,z)).save(os.path.join(out,name),jpg_quality=82); files.append(name)
    at=lambda p:p+b['add']-1
    for p in pages: save([(doc,at(p),0,0)],'page-%d.jpg'%p,1700)
    tb=b.get('teachers'); tsrc=tb and os.path.join(where,tb['file'])
    if tb and os.path.exists(tsrc):
        td=mu.open(tsrc)
        for p in pages: save([(td,2*p+(11 if p%2 else 12),0,0)],'teachers-book-%d.jpg'%p,1500)
        book='Teacher’s Book: found.'
    else: book='Teacher’s Book: we don’t have it. Work out the answers from the page and say so.'
    who='%s%s, %s'%(b['title'],', Unit %d, “%s”'%(found[0],found[1]) if found else '',span(pages))
    t='# Sources\nThe teacher said: “%s”\n\nFound: %s.\n%s\n%s'%(a[0].strip(),who,book,''.join('Tell the teacher: %s\n'%n for n in note))
    open(os.path.join(out,'0-sources.md'),'w',encoding='utf-8').write(t)
    print('READY\n%s.\n%s'%(who,book)); [print('Tell the teacher:',n) for n in note]
    print('Not told the age? Plan for learners %s.'%b['age'])
    print('Saved in %s: %s, 0-sources.md'%(out,', '.join(files)))
    print('Now open %s. Check that the number printed on each page is %s, and that you can read every word.'%('every picture',' and '.join(map(str,pages))))
    print('For lesson.json: "pages": %s'%json.dumps([{'file':'page-%d.jpg'%p,'name':'%s, page %d'%(b['title'],p)} for p in pages],ensure_ascii=False))

def sheet(where,b,k):
    """one line of small pages from the whole book, each with the number it should have"""
    mu=engine(); doc=mu.open(os.path.join(where,b['file'])); P=sorted({u[2] for u in b['units']}); d=mu.open(); pg=d.new_page(width=1500,height=270*(-(-len(P)//6)))
    for i,p in enumerate(P):
        x,y=i%6*250,i//6*270; pg.show_pdf_page(mu.Rect(x,y+16,x+245,y+268),doc,p+b['add']-1); pg.insert_text((x+4,y+12),'should be page %d'%p,fontsize=11,color=(.8,0,0))
    pg.get_pixmap(matrix=mu.Matrix(1.4,1.4)).save('sheet-%s.jpg'%k,jpg_quality=85); print('Open sheet-%s.jpg. Each page must start its unit and show the number above it.'%k)
if __name__=='__main__': main()
