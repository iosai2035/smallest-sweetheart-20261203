import json,os,re
F=re.findall
P=r'[^\W_]+'
L=['happy','sad','tired','anxious','angry','excited','lonely','bored']
W='yay wonderful delighted|sorry hug comfort|rest nap cozy|breathe steady safe|vent unfair fuming|thrilling buzzing woohoo|company together friend|game puzzle adventure'.split('|')
d=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=sorted(x for x in os.listdir(d)if x.endswith('.in'))[0]
c=json.load(open(d+'/'+f,encoding='utf-8'))
n=c['name'];m=c['message'];g=c['mood']
s={w.lower()for w in F(P,m)if len(w)>2}
r=[]
for h in c['history']:
 if h[:6]=='user: 'and any(len(w)>2 and w.lower()in s for w in F(P,h[6:])):
  r+=[w for w in F(P,h[6:])if w[0].isupper()and w!='I'and w not in r]
t=W[L.index(g)].split()
p=('Oh'if len(m)%2<1 else'Hey')+' '+n+', '+t[len(m)%3]+" sweetheart, I'm here"
if r:p+='. I remember '+', '.join(r)+'.'
else:p+='.'
e=[]
for w in F(P,m):
 if w[0].isupper()and w!='I'and w not in e:e.append(w)
q=[]
if e:
 a='mentioned'
 for w in e:
  if len(a)+len(w)>99:q.append(a);a='mentioned'
  a+=' '+w
 q.append(a)
os.makedirs(o,exist_ok=True)
open(o+'/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':p,'remember':q})+'\n')
