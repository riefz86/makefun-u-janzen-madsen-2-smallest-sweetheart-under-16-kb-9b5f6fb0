import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
N=lambda s:[w for w in W(s) if w!='I' and w[0].isupper()]
f=sorted(os.listdir('/input'))[0]
d=json.load(open('/input/'+f))
m={w.lower() for w in W(d['message']) if len(w)>2}
u=[h[6:] for h in d['history'] if h.startswith('user: ')]
c=[h[11:] for h in d['history'] if h.startswith('companion: ')]
b=[l for l in u if any(len(w)>2 and w.lower() in m for w in W(l))]
r=[]
for l in b:
 for n in N(l):
  if n not in r:r.append(n)
p=f"{d['name']}, {M[d['mood']]} - thinking of {', '.join(r)}, tell me more" if r else f"{d['name']}, {M[d['mood']]} - tell me more, i am listening"
if c and [w.lower() for w in W(p)]==[w.lower() for w in W(c[-1])]:p+=' again'
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':['met '+n for n in list(dict.fromkeys(N(d['message'])))[:10]]})+'\n')
