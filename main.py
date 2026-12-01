import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or ""
F="abcdefgh"
R=[i//4 for i in range(32)]
C=[(i%4)*2+i//4%2 for i in range(32)]
N=[]
for i in range(32):
 r,f=R[i],C[i];t=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   c,d=r+2*dr,f+2*df
   t.append((a*4+(b-a%2)//2,c*4+(d-c%2)//2 if 0<=c<8 and 0<=d<8 else -1))
 N.append(t)
P=[R[i]*6+(3 if C[i] in(3,4) else 1 if C[i] in(2,5) else 0) for i in range(32)]
K=[2 if 2<=C[i]<=5 and 2<=R[i]<=5 else 0 for i in range(32)]
TT={}
ND=[0]
class X(Exception):pass
def ev(b):
 v=0
 for i,p in enumerate(b):
  if p==1:v+=100+P[i]
  elif p==2:v+=165+K[i]
  elif p==-1:v-=100+P[31-i]
  elif p==-2:v-=165+K[31-i]
 return v
def md(a,b):
 r=(R[a]+R[b])//2;f=(C[a]+C[b])//2
 return r*4+(f-r%2)//2
def do(b,p):
 q=b[:];v=q[p[0]];q[p[0]]=0
 for a,c in zip(p,p[1:]):
  if abs(R[c]-R[a])==2:q[md(a,c)]=0
 q[p[-1]]=2 if v==1 and R[p[-1]]==7 else -2 if v==-1 and R[p[-1]]==0 else v
 return q
def jp(b,s,i,p):
 r=[]
 for m,l in N[i]:
  if p==1 and R[m]<=R[i]:continue
  if p==-1 and R[m]>=R[i]:continue
  if l<0 or b[m]*s>=0 or b[l]:continue
  q=b[:];q[i]=0;q[m]=0;q[l]=p
  if(p==1 and R[l]==7)or(p==-1 and R[l]==0):r.append((i,l));continue
  t=jp(q,s,l,p)
  r.extend((i,)+x for x in t) if t else r.append((i,l))
 return r
def cp(b,s):
 r=[]
 for i,p in enumerate(b):
  if p*s>0:r+=jp(b,s,i,p)
 return r
def qt(b,s):
 r=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  for m,l in N[i]:
   if p==1 and R[m]<=R[i]:continue
   if p==-1 and R[m]>=R[i]:continue
   if not b[m]:r.append((i,m))
 return r
def ok(b,p):
 v=b[p[0]]
 return (-(len(p)>1 and abs(R[p[1]]-R[p[0]])==2),-len(p),-(abs(v)==1 and R[p[-1]]==(7 if v>0 else 0)))
def sr(b,s,d,a,be):
 ND[0]+=1
 if ND[0]>10000:raise X
 k=(tuple(b),s,d)
 e=TT.get(k)
 if e:
  v,f,_=e
  if f==0 or(f==1 and v>=be)or(f==2 and v<=a):return v
 c=cp(b,s)
 m=c if c else qt(b,s)
 if not m:return -10000-d
 if d==0 and not c:return s*ev(b)
 m.sort(key=lambda p:ok(b,p))
 if e and e[2] in m:m.remove(e[2]);m.insert(0,e[2])
 a0=a;best=-99999;bm=None
 for p in m:
  v=-sr(do(b,p),-s,d-1 if d else 0,-be,-a)
  if v>best:best,bm=v,p
  if best>a:a=best
  if a>=be:break
 TT[k]=(best,1 if best>=be else 2 if best<=a0 else 0,bm)
 return best
def sq(i):return F[C[i]]+str(R[i]+1)
def ix(n):
 f=ord(n[0])-97;r=int(n[1])-1
 return r*4+(f-r%2)//2
def mv(n):return tuple(ix(n[j:j+2]) for j in range(0,len(n),2))
def ch(pos,legal):
 b=[0]*32
 for i,t in enumerate(pos.split()[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(t,0)
 s=1 if pos.split()[1]=='b' else -1
 ms=[mv(m) for m in legal]
 ms.sort(key=lambda p:ok(b,p))
 best=ms[0] if ms else()
 for d in range(1,9):
  ND[0]=0
  try:
   bv=-99999;cur=None
   for p in ms:
    v=-sr(do(b,p),-s,d-1,-99999,99999)
    if v>bv:bv,cur=v,p
   best=cur
  except X:break
 return ''.join(sq(i) for i in best)
def post(p,y):
 q=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
if __name__=="__main__":
 if not U:sys.exit("MAKEFUN_ENV_URL is not set")
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
