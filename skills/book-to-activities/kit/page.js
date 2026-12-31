/* Three screens: #/ (A or B), #/A (the plan), #/A/3 (one step). Nothing moves by itself. */
const $=s=>document.querySelector(s),H=L.who[0].toUpperCase()+L.who.slice(1),KEY='lesson '+L.title;
let S={A:{},B:{},size:L.size||6};try{const o=JSON.parse(localStorage.getItem(KEY));if(o&&o.A&&o.B)S=o}catch(e){}
const keep=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}};
const one=(p,i)=>S[p][i]||(S[p][i]={});
const isIn=(p,i)=>{const v=(S[p][i]||{}).in;return v==null?L.plans[p].steps[i].in!==false:v};
const step=(p,i)=>{const s=L.plans[p].steps[i],w=(S[p][i]||{}).swap;return w==null?s:{...s,...s.swap[w]}};
const inside=p=>L.plans[p].steps.map((_,i)=>i).filter(i=>isIn(p,i));
const word=(p,i)=>{const s=L.plans[p].steps[i];return isIn(p,i)||s.tag=='ADD'?s.tag:'SKIP'};
const tag=k=>`<span class="k ${k}">${k}</span>`,img=n=>`<img src="${PIC[n]}" alt="">`;
const src=c=>{const r=WHY[c];return`<p class="src"><b>${r[0]}:</b> ${r[1]}</p>`};
const other=p=>p=='A'?'B':'A',mins=n=>n+(n==1?' minute':' minutes');

function book(p){const marks=pg=>!p?'':L.plans[p].steps.flatMap((s,i)=>(s.parts||[]).flatMap(b=>L.boxes[b].filter(q=>q[0]==pg).map((q,j)=>`<span class="mark ${word(p,i)}" data-i="${i}" style="color:var(--${word(p,i).toLowerCase()});left:${q[1]}%;top:${q[2]}%;width:${q[3]-q[1]}%;height:${q[4]-q[2]}%">${isIn(p,i)&&!j?`<b>${inside(p).indexOf(i)+1}</b>`:''}</span>`))).join('');
 return L.pages.map((g,i)=>`<span class="pg"><img src="${PIC['page'+(i+1)]}" alt="${g.name}">${marks(i+1)}</span>`).join('')}
const crop=b=>L.boxes[b].map(([n,l,t,r,m])=>{const g=L.pages[n-1];return`<div class="crop" style="aspect-ratio:${(r-l)*g.w}/${(m-t)*g.h}"><img alt="" src="${PIC['page'+n]}" style="width:${1e4/(r-l)}%;left:${-l*100/(r-l)}%;top:${-t*100/(m-t)}%"></div>`}).join('');

function choose(){const card=p=>{const x=L.plans[p];return`<section class="pane plan"><div class="scene"${PIC.scene?` style="background-image:url(${PIC.scene})"`:''}>${x.pic.map(([n,t])=>`<figure>${t?`<p>${t}</p>`:''}${img(n)}</figure>`).join('')}</div><div class="in"><h2><b>${p}</b>${x.name}</h2><p>${x.line}</p><p><small>At the end, ${L.who} can</small>${x.can}</p><p><small>Good for</small>${x.good}</p><button class="b1" data-go="${p}">Open plan ${p}</button></div></section>`};
 return`<main><h1>${L.title}</h1><p class="lead">${L.book}. ${L.aim}</p><div class="three"><div class="the${L.pages.length>1?' wide':''}${L.pages.length==2?' pair':''}"><h2>The book</h2><button class="book" data-big="" aria-label="Make the page bigger">${book()}</button></div><div class="ab">${card('A')}${card('B')}</div></div><p class="note">${L.note}</p></main>`}

function plan(p){const x=L.plans[p],on=inside(p),off=x.steps.map((_,i)=>i).filter(i=>!isIn(p,i)),sum=on.reduce((a,i)=>a+x.steps[i].min,0),o=other(p);
 const moved=x.steps.some((s,i)=>isIn(p,i)!=(s.in!==false)||(S[p][i]||{}).swap!=null);
 const row=(i,n)=>{const s=step(p,i),b=x.steps[i];return`<div class="row${n?'':' off'}" data-i="${i}"><b>${n||'–'}</b><button data-go="${p}/${i+1}"><strong>${s.name}</strong><p>${!n&&b.home?b.home:s.one}</p><p class="g">Good for ${b.good}</p></button><div class="r"><span>${b.min} min ${tag(word(p,i))}</span><button class="t" data-put="${i}">${n?'Take out':'Put in'}</button></div></div>`};
 return`<div class="bar"><button class="b2" data-go="">← A or B</button><span></span><button class="b2" data-go="${o}">See plan ${o}</button></div>
<main><h1><b class="abc">${p}</b>${x.name}</h1><p class="lead">${x.line}</p><div class="two${L.pages.length>1?' wide':''}"><div><button class="book" id="bk" data-big="${p}" aria-label="Make the page bigger">${book(p)}</button><p class="key"><span>${tag('KEEP')} use it as it is</span><span>${tag('CHANGE')} ${L.who} do more</span><span>${tag('SKIP')} leave it out today</span><span>${tag('ADD')} something new</span></p></div>
<div><div class="sum"><h2>${on.length} steps, ${mins(sum)}</h2>${moved?`<u role="button" tabindex="0" data-reset>Go back to our plan</u>`:''}</div>${on.map((i,n)=>row(i,n+1)).join('')}${off.length?`<h2 class="out">Not in this lesson. You decide.</h2>${off.map(i=>row(i)).join('')}`:''}</div></div>
<section class="why"><h2>Why we suggest this</h2><div>${x.why.map(w=>`<div class="box"><p>${w[0]}</p>${src(w[1])}</div>`).join('')}</div></section>
<div class="foot"><button class="b2" data-go="">← A or B</button>${on.length?`<button class="b1" data-go="${p}/${on[0]+1}">Start with step 1 →</button>`:''}</div></main>`}

function detail(p,i){const b=L.plans[p].steps[i],s=step(p,i),w=(S[p][i]||{}).swap,on=inside(p),n=on.indexOf(i),pre=on[n-1],nxt=on[n+1],first=s.talk[0][0].replace(/\d/,'');
 return`<div class="bar"><button class="b2" data-go="${p}">← Plan ${p}</button><span>${n<0?'Not in this lesson':`Step ${n+1} of ${on.length}`}</span>${n<0?`<button class="b2" data-put="${i}">Put in</button>`:nxt!=null?`<button class="b2" data-go="${p}/${nxt+1}">Next →</button>`:''}</div>
<main><p>${tag(word(p,i))} <b>${mins(b.min)}</b></p><h1>${s.name}</h1><p class="lead">${s.one}</p>${n<0&&b.home?`<p style="margin-top:10px"><b>Left out for now.</b> ${b.home}</p>`:''}<div class="aim"><p><b>AIM</b> ${b.aim}</p><p><b>Good for</b> ${b.good}</p></div>
<div class="duo"><div><div class="pane"><div class="hd">${b.tag=='ADD'?'New, not in the book':'In the book'}</div><div class="pd">${(b.parts||[]).map(crop).join('')}<p>${b.book}</p></div></div>${s.example?`<div class="ex"><b>Show this example first</b><dl>${s.example.map(r=>`<dt>${r[0]}</dt><dd>${r[1]}</dd>`).join('')}</dl></div>`:''}<div class="pane"><div class="hd">It sounds like this</div><div class="talk">${s.talk.map(([c,t])=>`<div class="ln ${c.replace(/\d/,'')==first?'':'r'}"><span class="av ${SIT.includes(c)?'sit':''} ${c.startsWith('croc')?'croc':''}">${img(c)}</span><p>${t}</p></div>`).join('')}</div></div></div>
<div><div class="pane"><div class="hd">What ${L.who} do</div><div class="pd"><ol class="do">${s.do.map(d=>`<li>${d}</li>`).join('')}</ol>${s.need?`<p style="margin-top:12px"><b>You need:</b> ${s.need}</p>`:''}</div><div class="size"><span class="sz">${[1,6,12].map(z=>`<button class="${z==S.size?'on':''}" data-size="${z}" aria-label="${z} ${L.who}">${z}</button>`).join('')}</span><p>${s.groups[S.size]}</p></div></div>
<div class="pane"><div class="hd">What you say</div><div class="pd">${s.say.map(l=>`<div class="w"><small>${l[0]}</small><p>${l[1]}${l[2]?`<em>${l[2]}</em>`:''}</p></div>`).join('')}</div></div></div></div>
<div class="trio"><div class="box"><h3>CHECK</h3><p>${s.check}</p></div><div class="box"><h3>If it’s hard</h3><p>${s.hard}</p></div><div class="box"><h3>If it’s easy</h3><p>${s.easy}</p></div></div>
${b.swap?`<section class="why"><h2>Another way to do this step</h2><div class="alts">${[{...b,when:'Our first idea'},...b.swap].map((t,j)=>{const me=(w==null?0:w+1)==j;return`<div class="alt${me?' now':''}"><small class="lab">${t.when}</small><h3>${t.name}</h3><p>${t.one}</p>${me?'<em>You’re using this one</em>':`<button class="b2" data-swap="${j-1}">Use this one</button>`}</div>`}).join('')}</div></section>`:''}
<section class="why"><h2>Why</h2><div class="box" style="display:block;margin-top:12px"><p>${b.why[0]}</p>${src(b.why[1])}</div></section>
<div class="foot">${pre!=null?`<button class="b2" data-go="${p}/${pre+1}">← Step ${n}</button>`:`<button class="b2" data-go="${p}">← Plan ${p}</button>`}${nxt!=null&&n>=0?`<button class="b1" data-go="${p}/${nxt+1}">Step ${n+2}: ${step(p,nxt).name} →</button>`:`<button class="b1" data-go="${p}">Back to the whole plan</button>`}</div></main>`}

const at=()=>location.hash.match(/^#\/([AB])(?:\/(\d+))?$/);
function draw(stay){const m=at(),y=scrollY;$('#app').innerHTML=!m?choose():m[2]&&L.plans[m[1]].steps[m[2]-1]?detail(m[1],m[2]-1):plan(m[1]);if(stay)$('main').style.animation='none';scrollTo(0,stay?y:0)}
addEventListener('hashchange',()=>draw());
function tap(e){const b=e.target.closest('button,[data-reset]');if(!b)return;const d=b.dataset,m=at();
 if('go'in d)location.hash='#/'+d.go;
 else if('close'in d)$('#big').classList.remove('on');
 else if('big'in d){$('#big .book').innerHTML=book(d.big);$('#big').classList.add('on')}
 else if(d.put){one(m[1],d.put).in=!isIn(m[1],+d.put);keep();draw(1)}
 else if('reset'in d){S[m[1]]={};keep();draw(1)}
 else if(d.size){S.size=+d.size;keep();draw(1)}
 else if(d.swap){const o=one(m[1],m[2]-1);if(d.swap<0)delete o.swap;else o.swap=+d.swap;keep();draw()}}
document.addEventListener('click',tap);
document.addEventListener('keydown',e=>{if(e.key=='Escape')$('#big').classList.remove('on');if(e.key=='Enter'&&'reset'in e.target.dataset)tap(e)});
const light=e=>{const r=e.target.closest&&e.target.closest('.row'),k=$('#bk');if(!k)return;const has=r&&k.querySelector(`[data-i="${r.dataset.i}"]`);k.classList.toggle('pick',!!has);k.querySelectorAll('.mark').forEach(m=>m.classList.toggle('on',!!has&&m.dataset.i==r.dataset.i))};
document.addEventListener('mouseover',light);document.addEventListener('focusin',light);
draw();
