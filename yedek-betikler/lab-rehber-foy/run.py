import sys,json,importlib,traceback
from concurrent.futures import ProcessPoolExecutor
import harn2
def job(a):
    lab,d,i,kos=a
    try:
        tah='1'
        if d['kip']=='m': v=harn2.ol_main(lab,d['mod'],kos['set'],kos.get('secs',()),tah)
        else: v=harn2.ol_ek(lab,d['grup'],d['n'],kos['set'],kos.get('secs',()),tah)
        return (lab,d['id'],i,v)
    except Exception as e:
        return (lab,d['id'],i,'HATA '+str(e)[:150])
if __name__=='__main__':
    modn=sys.argv[1]; out=sys.argv[2]
    sp=importlib.import_module(modn)
    jobs=[]
    for lab,L in sp.LAB.items():
        for d in L['deneyler']:
            for i,k in enumerate(d['kos']): jobs.append((lab,{x:d[x] for x in ('id','kip','mod','grup','n') if x in d},i,k))
    res={}
    with ProcessPoolExecutor(4) as ex:
        for lab,did,i,v in ex.map(job,jobs):
            res.setdefault(lab,{}).setdefault(did,{})[i]=v; print(lab,did,i,v,flush=True)
    json.dump(res,open(out,'w'),ensure_ascii=False)
