#!/usr/bin/env python3
"""Turns lesson.json into one page the teacher can open.

  build.py <lesson folder>            check the lesson, then write the page
  build.py <lesson folder> --shots    also take a picture of every screen, to look at (needs Chrome)

It lists every problem. The page is only written when there are none. Mend lesson.json, never this file.
"""
import sys,os,re,json,base64,struct,subprocess,shutil,glob,pathlib
for o in (sys.stdout,sys.stderr):
    if hasattr(o,'reconfigure'): o.reconfigure(errors='replace')      # so an old Windows window never stops the work
K=os.path.dirname(os.path.abspath(__file__)); PICS=os.path.join(K,'pictures')
SIT=['red8','blue8','deer6','deer8','croc5','jumper6','captain6','photo6']
TAGS=('KEEP','CHANGE','ADD')
# the most words a field may have. These limits keep the page simple.
MOST=dict(title=7,book=14,aim=26,note=45,name=6,line=24,can=18,good=16,one=22,step_aim=20,step_book=26,do=20,say=32,answer=22,talk=24,check=20,hard=24,easy=22,home=20,pic=8,why=34,need=14,groups=24,when=6)
LONG=15   # words in one sentence
NEAT=('do','say','one','hard','easy','check','line','can','good','home')   # these need short sentences, with no brackets
JARGON=r'\b(gist|icqs?|ccqs?|elicit\w*|monitor(ing)?|scaffold\w*|sentence (frames?|starters?)|verb forms?|two-tense|mingl\w+|trios?|purposeful|learners?)\b'
b64=lambda p,m:'data:%s;base64,%s'%(m,base64.b64encode(open(p,'rb').read()).decode())
words=lambda t:len(re.findall(r"[\w’'-]+",re.sub('<[^>]+>','',t)))

def size(p):
    d=open(p,'rb').read()
    if d[:8]==b'\x89PNG\r\n\x1a\n': return struct.unpack('>II',d[16:24])
    i=2
    while i<len(d)-9:
        if d[i]!=0xFF: i+=1; continue
        m,l=d[i+1],struct.unpack('>H',d[i+2:i+4])[0]
        if 0xC0<=m<=0xC3: h,w=struct.unpack('>HH',d[i+5:i+9]); return w,h
        i+=2+l
    raise ValueError('not a jpg or png: '+p)

def find_pic(folder,n):
    for d in (folder,os.path.join(folder,'pictures'),PICS):
        for e in ('.webp','.png','.jpg'):
            if os.path.exists(os.path.join(d,n+e)): return os.path.join(d,n+e)

def load(folder):
    """reads lesson.json, puts "same" steps in their place, and checks everything"""
    bad=[]; say=lambda w,t: bad.append('%s: %s'%(w,t))
    try: L=json.load(open(os.path.join(folder,'lesson.json'),encoding='utf-8'))
    except Exception as e: sys.exit('lesson.json: %s'%e)
    W=json.load(open(os.path.join(K,'reasons.json'),encoding='utf-8')); W.update(L.get('quotes',{}))
    def text(w,o,f,key=None,must=True):
        t=o.get(f) if isinstance(o,dict) else o
        if not t: must and say(w,'“%s” is missing'%f); return
        if not isinstance(t,str): return say(w,'“%s” must be text'%f)
        n=MOST[key or f]
        if words(t)>n: say(w,'“%s” has %d words. The most is %d. Take an idea out, don’t squeeze it: %s'%(f,words(t),n,t[:60]))
        if '"' in t or re.search(r"\w'\w",t): say(w,'use curly quotes ’ “ ” in “%s”'%f)
        if f in NEAT:
            for x in re.split(r'(?<=:)\s+|(?<=[.!?])[”’]?\s+(?=[“‘A-Z0-9])',t):
                n=len(re.findall(r"[^\W\d][\w’'-]*",x))      # numbers don’t count
                if n>LONG: say(w,'a sentence in “%s” has %d words. The most is %d. Make two sentences, or take a rule out: %s'%(f,n,LONG,x[:70]))
            if re.search(r'[();—]|(?<!\d)–',t): say(w,'no brackets, dashes or semicolons in “%s”. Write a new sentence: %s'%(f,t[:70]))
            m=re.search(JARGON,t,re.I)
            if m: say(w,'“%s” in “%s” is a teacher-training word. Say it simply'%(m.group(0),f))
            if re.search(r'\b(need|use) (it|them|this|that|both) (later|soon)\b',t,re.I): say(w,'“%s” leans on another step. The teacher may take that step out: %s'%(f,t[:70]))
        if f in('aim','can','good','check') and L.get('who')=='students' and re.search(r'\b(every child|a child|children)\b',t): say(w,'“who” is students, so write student in “%s”'%f)
        if re.search(r'\bstep \d|\bsteps \d',t,re.I): say(w,'don’t write a step number in “%s”: numbers change when the teacher takes a step out'%f)
    def why(w,x):
        if not(isinstance(x,list) and len(x)==2): return say(w,'“why” is [reason, code]')
        text(w,{'why':x[0]},'why')
        if x[1] not in W: say(w,'“%s” isn’t in reasons.json. Use one of: %s'%(x[1],', '.join(W)))
    def pics(w,n):
        if not find_pic(folder,n): say(w,'no picture called “%s”'%n)
    for f in ('title','book','aim','note'): text('lesson',L,f)
    if L.get('who') not in ('children','students'): say('lesson','“who” is children or students')
    if 'no class has tried' not in L.get('note','').lower() and not L.get('taught'): say('lesson','the note must say “No class has tried this lesson yet”, until one has')
    if L.get('size',6) not in (1,6,12): say('lesson','“size” is 1, 6 or 12: the nearest one')
    if L.get('scene'): pics('lesson',L['scene'])
    for g in L.get('pages',[]):
        p=os.path.join(folder,g['file'])
        if not os.path.exists(p): say('pages','%s isn’t in the folder'%g['file']); continue
        g['w'],g['h']=size(p)
    if not L.get('pages'): say('pages','add the picture of the book page')
    for b,qs in L.get('boxes',{}).items():
        for q in qs:
            if len(q)!=5 or not(1<=q[0]<=len(L.get('pages',[]))) or not(0<=q[1]<q[3]<=100 and 0<=q[2]<q[4]<=100): say('boxes','%s must be [page, left, top, right, bottom], in per cent'%b)
    P=L.get('plans',{})
    if set(P)!={'A','B'}: sys.exit('There must be two plans, A and B.')
    raw={p:json.loads(json.dumps(P[p]['steps'])) for p in P}
    for p in 'AB':
        for i,s in enumerate(raw[p]):
            if 'same' in s:
                o=raw[s['same'][0]][int(s['same'][1:])-1]
                if 'same' in o: sys.exit('Plan %s, step %d: “same” must point to a full step'%(p,i+1))
                P[p]['steps'][i]={**json.loads(json.dumps(o)),**{k:v for k,v in s.items() if k!='same'}}
    def body(w,s,tag):
        text(w,s,'one'); text(w,s,'check'); text(w,s,'hard'); text(w,s,'easy'); text(w,s,'need',must=False)
        d=s.get('do',[])
        if not 2<=len(d)<=4: say(w,'“do” needs 2 to 4 lines, not %d'%len(d))
        for t in d: text(w,{'do':t},'do')
        y=s.get('say',[]); top=12 if tag=='KEEP' else 7
        if not 3<=len(y)<=top: say(w,'“say” needs 3 to %d lines, not %d'%(top,len(y)))
        for l in y:
            text(w,{'say':l[1]},'say')
            if len(l)>2: text(w,{'answer':l[2]},'answer')
            if l[0]=='Check' and len(l)<3: say(w,'a “Check” line needs its answer: %s'%l[1])
        if not any(len(l)>2 for l in y): say(w,'“say” needs at least one question with its answer')
        if tag!='KEEP' and not any(l[0]=='Check' for l in y): say(w,'add a “Check” line: a question that shows they know what to do')
        t=s.get('talk',[])
        if not 1<=len(t)<=4: say(w,'“talk” needs 1 to 4 lines')
        for c,x in t: pics(w,c); text(w,{'talk':x},'talk')
        g=s.get('groups',{})
        for n in '1','6','12':
            if n not in g: say(w,'“groups” needs a line for %s'%n)
            else: text(w,{'groups':g[n]},'groups')
        if len(set(g.values()))<2: say(w,'“groups” says the same for 1, 6 and 12')
    used={}
    for p in 'AB':
        x=P[p]; w='plan '+p
        for f in ('name','line','can','good'): text(w,x,f)
        if not 1<=len(x.get('pic',[]))<=2: say(w,'“pic” needs one or two [picture, words]')
        for c,t in x.get('pic',[]): pics(w,c); text(w,{'pic':t},'pic',must=False)
        if not 2<=len(x.get('why',[]))<=3: say(w,'“why” needs 2 or 3 reasons')
        for y in x.get('why',[]): why(w,y)
        S=x['steps']; on=[s for s in S if s.get('in')!=False]; used[p]={b for s in S for b in s.get('parts',[])}
        m=sum(s.get('min',0) for s in on)
        if m<60: say(w,'%d minutes. A lesson is 60 or more'%m)
        top=6 if len(L['pages'])<2 else 7
        if not 4<=len(on)<=top: say(w,'%d steps. Use 4 to %d'%(len(on),top))
        if len(S)-len(on)>3: say(w,'more than 3 steps are left out. Suggest less')
        for i,s in enumerate(S):
            w='plan %s, step %d (%s)'%(p,i+1,s.get('name','?')); tag=s.get('tag')
            if tag not in TAGS: say(w,'“tag” is KEEP, CHANGE or ADD'); continue
            text(w,s,'name'); text(w,s,'good'); text(w,s,'aim','step_aim'); text(w,s,'book','step_book'); text(w,s,'home',must=False)
            if re.match(r'(good for|for) ',s.get('good',''),re.I): say(w,'“good” is written after “Good for”: start with “a child who…”')
            why(w,s.get('why'))
            if s.get('in')==False and tag!='ADD' and not s.get('home'): say(w,'left out? Say where it goes, in “home”: “Homework: …”')
            for b in s.get('parts',[]):
                if b not in L['boxes']: say(w,'no box called “%s”'%b)
            if tag=='ADD' and not s.get('example'): say(w,'a new task needs an “example” to show first')
            if tag=='ADD' and s.get('parts'): say(w,'a new task has no “parts”. Does it use an exercise from the page? Then it’s a CHANGE')
            if 'same' in raw[p][i]: continue      # already checked in the other plan
            body(w,s,tag)
            if tag!='KEEP' and not s.get('swap'): say(w,'give at least one other way, in “swap”')
            for t in s.get('swap',[]):
                v=w+', swap “%s”'%t.get('name','?'); text(v,t,'name'); text(v,t,'when')
                for f in ('do','say','talk','one','check'):
                    if not t.get(f): say(v,'“%s” is missing. A swap must really change the step'%f)
                body(v,{**{k:s.get(k) for k in('hard','easy','groups')},**t},tag)
            if len(s.get('swap',[]))>2: say(w,'two swaps are enough')
    for b in L.get('boxes',{}):
        for p in 'AB':
            if b not in used[p]: say('plan '+p,'“%s” is on the page, but not in the plan. Keep it, change it, or leave it out with "in": false'%b)
    for p in 'AB':
        for s in P[p]['steps']: s.pop('steps',None)
    return L,W,bad

def build(folder):
    L,W,bad=load(folder)
    print('PROBLEMS: %d'%len(bad)); [print('- '+b) for b in bad]
    if bad: sys.exit(1)
    names={c for p in L['plans'].values() for s in p['steps'] for v in [s]+s.get('swap',[]) for c,_ in v['talk']}|{c for p in L['plans'].values() for c,_ in p['pic']}
    mime=lambda p:'image/'+{'jpg':'jpeg'}.get(p.rsplit('.',1)[1],p.rsplit('.',1)[1])
    pic={n:b64(find_pic(folder,n),mime(find_pic(folder,n))) for n in sorted(names)}
    if L.get('scene'): q=find_pic(folder,L['scene']); pic['scene']=b64(q,mime(q))
    for i,g in enumerate(L['pages']): pic['page%d'%(i+1)]=b64(os.path.join(folder,g['file']),mime(g['file'].lower().replace('.jpeg','.jpg')))
    font=''.join('@font-face{font-family:Nunito;font-weight:%d;src:url(%s)}'%(x,b64(os.path.join(K,'font','n%d.woff2'%x),'font/woff2')) for x in (400,600,700,800))
    r=lambda f:open(os.path.join(K,f),encoding='utf-8').read(); j=lambda o:json.dumps(o,ensure_ascii=False).replace('</','<\\/')
    used={s['why'][1] for p in L['plans'].values() for s in p['steps']}|{y[1] for p in L['plans'].values() for y in p['why']}
    L.pop('quotes',None)
    h='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><style>%s%s</style><div id="app"></div><div id="big"><button class="b2" data-close>Close</button><div class="book"></div></div><script>const L=%s,WHY=%s,SIT=%s,PIC=%s;\n%s</script></html>'%(L['title'],font,r('page.css'),j(L),j({k:W[k] for k in used}),j(SIT),j(pic),r('page.js'))
    out=os.path.join(folder,'Lesson - %s.html'%re.sub(r'[\\/:*?"<>|]','',L['title'])); open(out,'w',encoding='utf-8').write(h)
    print('PAGE: %s (%.1f MB)'%(out,os.path.getsize(out)/1e6)); return L,out

def blank():
    """for us, not for teachers: writes kit/blank.html, a page that needs no Python. Run it again after any change in kit/"""
    pic={os.path.basename(f)[:-5]:b64(f,'image/webp') for f in sorted(glob.glob(os.path.join(PICS,'*.webp')))}
    font=''.join('@font-face{font-family:Nunito;font-weight:%d;src:url(%s)}'%(x,b64(os.path.join(K,'font','n%d.woff2'%x),'font/woff2')) for x in (400,600,700,800))
    r=lambda f:open(os.path.join(K,f),encoding='utf-8').read()
    first="""if(!window.LESSON)document.body.innerHTML='<main><h1>This page can’t find the lesson</h1><p class="lead">Keep Lesson.html, lesson.js and the photo in one folder. Still not working? Ask your AI to check lesson.js for a missing comma or quote mark.</p></main>';
const L=window.LESSON,PIC=%s,SIT=%s,WHY={...%s,...(L.quotes||{})};
for(const p of 'AB')L.plans[p].steps=L.plans[p].steps.map(s=>{if(!s.same)return s;const o=L.plans[s.same[0]].steps[s.same.slice(1)-1],c={...o,...s};delete c.same;return c});
if(L.scene)PIC.scene=PIC[L.scene];
Promise.all(L.pages.map((g,i)=>new Promise(ok=>{const m=new Image();m.onload=()=>{g.w=m.naturalWidth;g.h=m.naturalHeight;ok()};m.onerror=()=>{g.w=1000;g.h=1400;ok()};PIC['page'+(i+1)]=m.src=g.file}))).then(()=>{document.title=L.title;
%s
});"""%(json.dumps(pic),json.dumps(SIT),json.dumps(json.load(open(os.path.join(K,'reasons.json'),encoding='utf-8')),ensure_ascii=False).replace('</','<\\/'),r('page.js'))
    h='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Lesson</title><style>%s%s</style><div id="app"></div><div id="big"><button class="b2" data-close>Close</button><div class="book"></div></div><script src="lesson.js"></script><script>%s</script></html>'%(font,r('page.css'),first)
    open(os.path.join(K,'blank.html'),'w',encoding='utf-8').write(h); print('kit/blank.html (%.1f MB)'%(len(h)/1e6))

def shots(L,out):
    c=next((x for x in ('chromium','google-chrome','chrome','msedge','/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',r'C:\Program Files\Google\Chrome\Application\chrome.exe',r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe') if shutil.which(x) or os.path.exists(x)),None)
    if not c: return print('No Chrome here, so no pictures. Open the page yourself and look at every screen.')
    d=os.path.join(os.path.dirname(out),'look'); shutil.rmtree(d,ignore_errors=True); os.makedirs(d); url=pathlib.Path(os.path.abspath(out)).as_uri()
    S=[('0-choose','')]+[(p,p) for p in 'AB']+[('%s%d'%(p,i+1),'%s/%d'%(p,i+1)) for p in 'AB' for i in range(len(L['plans'][p]['steps']))]
    have=lambda n:os.path.exists(os.path.join(d,n+'.png'))
    for turn in range(3):      # a busy computer can lose a picture, so try again
        T=[x for x in S if not have(x[0])]; many=(4,2,1)[turn]
        for i in range(0,len(T),many):
            ps=[subprocess.Popen([c,'--headless=new','--no-sandbox','--hide-scrollbars','--disable-gpu','--force-prefers-reduced-motion','--user-data-dir='+os.path.join(d,'.c%d'%turn+n),'--window-size=1200,%d'%(900 if n[0]=='0' else 1700),'--screenshot='+os.path.join(d,n+'.png'),url+'#/'+h],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) for n,h in T[i:i+many]]
            for q in ps:
                try: q.wait(60)
                except subprocess.TimeoutExpired: q.kill()
    for x in glob.glob(os.path.join(d,'.c*')): shutil.rmtree(x,ignore_errors=True)
    lost=[n for n,_ in S if not have(n)]
    print('PICTURES: %d in %s. Open every one.'%(len(S)-len(lost),d))
    if lost: print('MISSING: %s. Run it again with --shots.'%', '.join(lost))

if __name__=='__main__':
    a=[x for x in sys.argv[1:] if not x.startswith('--')]
    if '--blank' in sys.argv: sys.exit(blank())
    if not a: sys.exit(__doc__)
    L,out=build(a[0])
    if '--shots' in sys.argv: shots(L,out)
