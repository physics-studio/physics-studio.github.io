import json,re,difflib,collections
S='/home/claude/physics-studio.github.io/site/'
rows=json.load(open('/tmp/etiketler.json'))
hp=json.load(open(S+'sb/hepsi.json'))
by=collections.defaultdict(list)
for q in hp['q']: by[q['k']].append(q)
def sinif(q):
    t=q['q']
    hes=bool(re.search(r'kaç|hesapla|bulun|değeri',t,re.I)) and bool(re.search(r'\d',t))
    yor=bool(re.search(r'günlük|neden|hangisi(dir)?\?|grafik|yorum|durumda|karşılaştır|gözlem|örnek',t,re.I)) and not hes
    return 'hesap' if hes else ('yorum' if yor else 'kavram')
def puan(q):
    t=q['q'];p=len(t)
    if len(t)<70 and not re.search(r'\d',t): p-=80   # en basit tanım sorusu
    if re.search(r'\$',t): p+=20
    return p
sec={};log=[]
for k,n,sayi,tags in rows:
    t=[x for x in tags if 'sınıf' not in x]
    ileri=(tuple(t)==('',))
    qs=by.get(k,[])
    if ileri: sec[k]=dict(ad=n,tur='ileri',kalan=[],sil=[q['i'] for q in qs],n=len(qs));continue
    cl={q['i']:sinif(q) for q in qs}
    sirali=sorted(qs,key=puan,reverse=True)
    sec_=[]
    for c in ('hesap','yorum','kavram'):
        for q in sirali:
            if cl[q['i']]==c and q not in sec_:
                if all(difflib.SequenceMatcher(None,q['q'],x['q']).ratio()<0.6 for x in sec_): sec_.append(q);break
    for q in sirali:
        if len(sec_)>=3: break
        if q not in sec_ and all(difflib.SequenceMatcher(None,q['q'],x['q']).ratio()<0.6 for x in sec_): sec_.append(q)
    for q in sirali:
        if len(sec_)>=3: break
        if q not in sec_: sec_.append(q)
    sec_=sec_[:3]
    kal=sorted(q['i'] for q in sec_)
    sec[k]=dict(ad=n,tur='kalan',etiket=' '.join(t) or '(etiketsiz)',kalan=kal,sil=[q['i'] for q in qs if q['i'] not in kal],n=len(qs),sinif={q['i']:cl[q['i']] for q in qs})
json.dump(sec,open('secim.json','w'),ensure_ascii=False)
tk=sum(len(v['kalan']) for v in sec.values());print('kalan toplam',tk,'konu',sum(1 for v in sec.values() if v['tur']=='kalan'),'ileri',sum(1 for v in sec.values() if v['tur']=='ileri'))
print(collections.Counter(len(v['kalan']) for v in sec.values()))
print(collections.Counter(tuple(sorted(set(v['sinif'][i] for i in v['kalan']))) for v in sec.values() if v['tur']=='kalan'))
