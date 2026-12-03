import json,os,re
W=re.compile(r'(?:[^\W\d_]|\d)+')
M={k:v.split() for k,v in{'happy':'yay wonderful delighted celebrate glad sunshine','sad':'sorry hug comfort gentle tissues heart','tired':'rest nap cozy recharge cheer pillow','anxious':'breathe steady safe calm slowly grounded','angry':'vent unfair fuming rant frustrating steam','excited':'thrilling buzzing woohoo eager ecstatic hype','lonely':'company together friend beside alone visit','bored':'game puzzle adventure explore riddle quest'}.items()}
def w(s):return W.findall(s)
def n(s):return[x for x in w(s)if x!='I'and x[0].isupper()]
f=[x for x in sorted(os.listdir('/input'))if x.endswith('.in')][0]
d=json.load(open('/input/'+f))
m=d['message']
u=[h[6:]for h in d['history']if h.startswith('user: ')]
g={x.lower()for x in w(m)if len(x)>2}
b=[l for l in u if any(len(x)>2 and x.lower()in g for x in w(l))]
q=[]
for l in b:
 for x in n(l):
  if x not in q:q.append(x)
e=[]
for x in n(m):
 if x not in e:e.append(x)
r=[];c=''
for x in e:
 if c and len(c)+1+len(x)>100:r.append(c);c=x
 else:c=c+' '+x if c else x
if c:r.append(c)
s=f"Oh {d['name']}, {M[d['mood']][0]}! "+(f"I remember {' and '.join(q)}." if q else "I'm here with you.")
t=[h[11:]for h in d['history']if h.startswith('companion: ')]
if t and[x.lower()for x in w(s)]==[x.lower()for x in w(t[-1])]:s='Oh truly, '+s[3:]
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':s,'remember':r})+'\n')
