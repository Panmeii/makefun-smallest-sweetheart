import json,os,re,sys
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
a=sys.argv
p=a[1]if len(a)>1 else'/input/'+sorted(f for f in os.listdir('/input')if f.endswith('.in'))[0]
d=json.load(open(p,encoding='utf-8'))
m,h,n=d['message'],d['history'],d['name']
g={w.lower()for w in W(m)if len(w)>2}
r=[]
for x in[x[6:]for x in h if x.startswith('user: ')]:
 if any(len(w)>2 and w.lower()in g for w in W(x)):
  for w in N(x):
   if w not in r:r.append(w)
s='Oh '+n+', '+M[d['mood']]+'!'
if r:s+=' I remember '+', '.join(r)+'.'
c=[x[11:]for x in h if x.startswith('companion: ')]
if c and[w.lower()for w in W(s)]==[w.lower()for w in W(c[-1])]:s+=' again.'
o={'reply':s,'remember':list(dict.fromkeys(N(m)))}
t=json.dumps(o,ensure_ascii=False,separators=(',',':'))
assert n in s and M[d['mood']]in[w.lower()for w in W(s)]and json.loads(t)==o and 0<len(s)<=400
open(a[2]if len(a)>2 else'/output/'+p.rsplit('/',1)[-1][:-3]+'.out','w',encoding='utf-8').write(t+'\n')
