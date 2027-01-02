import json,importlib,sys
sp=importlib.import_module(sys.argv[1]);R=json.load(open(sys.argv[2]))
n=0
for l,L in sp.LAB.items():
    for d in L['deneyler']:
        for i,k in enumerate(d['kos']):
            n+=1;s=dict(k['set']);s['_secs']=k['secs'];h=d['hesap'](s);v=R[l][d['id']][str(i)]
            if not isinstance(v,(int,float)) or round(h,d['hane'])!=round(v,d['hane']): print('FARK',l,d['id'],i,'hesap',h,'sim',v)
print(n,'koşul')
