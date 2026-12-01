import os,json,sys,urllib.request as u
U=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:8080')
S=[];J=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);s=[];j=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   d=x*4+(y-(x&1))//2;s.append(d);x2=r+2*a;y2=f+2*b
   if 0<=x2<8 and 0<=y2<8:j.append((d,x2*4+(y2-(x2&1))//2))
 S.append(tuple(s));J.append(tuple(j))
class AB(Exception):pass
N=0;B=16000;TT={};K={};H={};M=100000;W=0
def cp(b,sd,cur,pa,ca,out):
 pc=b[cur];f=0
 for o,l in J[cur]:
  v=b[o]
  if v and v*sd<0 and not b[l] and (abs(pc)==2 or (l//4-cur//4)*sd>0):
   f=1;b[cur]=0;b[o]=0;cr=abs(pc)==1 and l//4==7*(sd>0);b[l]=2*sd if cr else pc
   if cr:out.append((pa+(l,),ca+(o,)))
   else:cp(b,sd,l,pa+(l,),ca+(o,),out)
   b[cur]=pc;b[o]=v;b[l]=0
 if not f and len(pa)>1:out.append((pa,ca))
def gn(b,sd):
 o=[]
 for i,p in enumerate(b):
  if p*sd>0:cp(b,sd,i,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p*sd>0:
   for d in S[i]:
    if not b[d] and (abs(p)==2 or (d//4-i//4)*sd>0):o.append(((i,d),()))
 return o
def do(b,m,sd):
 n=list(b);p=n[m[0][0]];n[m[0][0]]=0
 for o in m[1]:n[o]=0
 e=m[0][-1];n[e]=2*sd if abs(p)==1 and e//4==7*(sd>0) else p
 return n
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p:
   r=i//4;f=2*(i%4)+(r&1);a=r if p>0 else 7-r
   if abs(p)==1:v=100+7*a+(6 if 2<=f<=5 else 0)+(10 if not a else 0)
   else:v=300+(8 if 2<=f<=5 and 2<=r<=5 else 0)
   s+=v if p>0 else -v
 return s
def qs(b,sd,al,be):
 ms=gn(b,sd)
 if not ms:return -M
 if not ms[0][1]:
  t=ev(b)*sd
  if t>=be:return be
  return t if t>al else al
 for m in ms:
  v=-qs(do(b,m,sd),-sd,-be,-al)
  if v>=be:return be
  if v>al:al=v
 return al
def sr(b,sd,d,al,be,pl):
 global N
 N+=1
 if N>B:raise AB
 if d<=0:return qs(b,sd,al,be)
 k=(tuple(b),sd,d);e=TT.get(k);ao=al
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>al:al=e[1]
  if e[2]==2 and e[1]<be:be=e[1]
  if al>=be:return e[1]
 ms=gn(b,sd)
 if not ms:return -M+pl
 bm2=e[3] if e else None;kl=K.get(pl,())
 ms.sort(key=lambda m:(m!=bm2,not m[1],m not in kl,-sum(map(abs,map(b.__getitem__,m[1]))),-H.get(m[0][0]*32+m[0][-1],0)))
 bs=-M-1;bb=ms[0];fl=2
 for j,m in enumerate(ms):
  nb=do(b,m,sd)
  if j:
   r=d-2 if not m[1] and j>2 and d>2 else d-1
   v=-sr(nb,-sd,r,-al-1,-al,pl+1)
   if al<v<be:v=-sr(nb,-sd,d-1,-be,-al,pl+1)
  else:v=-sr(nb,-sd,d-1,-be,-al,pl+1)
  if v>bs:bs=v;bb=m
  if v>al:al=v
  if al>=be:
   fl=1
   if not m[1]:
    q=m[0][0]*32+m[0][-1];H[q]=H.get(q,0)+d*d;kl2=K.setdefault(pl,[])
    if m not in kl2:kl2.insert(0,m);del kl2[2:]
   break
 if bs<=ao:fl=2
 elif bs>=be:fl=1
 else:fl=0
 if len(TT)>250000:TT.clear()
 TT[k]=(d,bs,fl,bb)
 return bs
def bm(b,sd):
 global N,B
 B=16000 if W<700 else 12000 if W<1100 else 8000
 ms=gn(b,sd)
 if len(ms)==1:return ms[0]
 best=ms[0];d=1
 while d<64:
  try:
   N=0;al=-M-1;bb=best
   for j,m in enumerate(ms):
    nb=do(b,m,sd)
    if j:
     v=-sr(nb,-sd,d-1,-al-1,-al,1)
     if v>al:v=-sr(nb,-sd,d-1,-M-1,-al,1)
    else:v=-sr(nb,-sd,d-1,-M-1,-al,1)
    if v>al:al=v;bb=m
   best=bb;ms.remove(bb);ms.insert(0,bb);d+=1
   if N>B//2:break
  except AB:break
 return best
def sq(i):
 r=i//4;f=2*(i%4)+(r&1);return chr(97+f)+str(r+1)
def post(p,o):
 q=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with u.urlopen(q,timeout=9) as x:return json.load(x)
C={'.':0,'b':1,'B':2,'w':-1,'W':-2}
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 if g.get('status')!='your_move':continue
 n=g.get('game')
 while g.get('status')=='your_move':
  p=g['position'];b=[C[c] for c in p[:32]];sd=1 if str(g.get('colour'))[0]=='b' else -1
  try:m=bm(b,sd)
  except Exception as e:print('ERR',e,file=sys.stderr);m=None
  s=''.join(sq(i) for i in m[0]) if m else None
  lm=g.get('legal_moves') or []
  if s not in lm:
   print('MISMATCH',s,lm,file=sys.stderr);s=lm[0] if lm else None
  if not s:break
  for t in [s]+lm:
   try:g=post('/move',{'game':n,'move':t})
   except Exception as e:print('MOVEFAIL',t,e,file=sys.stderr);continue
   W+=1;break
  else:break
