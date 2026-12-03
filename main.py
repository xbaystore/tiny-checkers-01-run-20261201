import json,os
from urllib.request import Request,urlopen
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 q=Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(urlopen(q))
F=[(i%4)*2+(i//4)%2 for i in range(32)]
NM=["abcdefgh"[F[i]]+str(i//4+1) for i in range(32)]
DR={1:(0,1),3:(2,3),2:(0,1,2,3),4:(0,1,2,3)}
PC={".":0,"b":1,"B":2,"w":3,"W":4}
NB=[];JP=[]
for i in range(32):
 r,f=i//4,F[i];nb=[];jp=[]
 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1)):
  a,e=f+df,r+dr;c,g=f+2*df,r+2*dr
  nb.append(e*4+a//2 if 0<=a<8 and 0<=e<8 else -1)
  jp.append(g*4+c//2 if 0<=c<8 and 0<=g<8 else -1)
 NB.append(nb);JP.append(jp)
def J(b,i,p,path,out):
 g=0
 for d in DR[p]:
  m=NB[i][d];l=JP[i][d]
  if l>=0 and not b[l] and b[m] and (b[m]<3)!=(p<3):
   c=b[m];b[m]=0;b[i]=0;b[l]=p;g=1
   if p==1 and l>27 or p==3 and l<4:out.append(path+[l])
   else:J(b,l,p,path+[l],out)
   b[i]=p;b[l]=0;b[m]=c
 if not g and len(path)>1:out.append(path)
def gen(b,s):
 out=[]
 for i in range(32):
  p=b[i]
  if p and (p<3)==(s<1):J(b,i,p,[i],out)
 if out:return out
 for i in range(32):
  p=b[i]
  if p and (p<3)==(s<1):
   for d in DR[p]:
    n=NB[i][d]
    if n>=0 and not b[n]:out.append([i,n])
 return out
def do(b,mv):
 caps=[];p=b[mv[0]];b[mv[0]]=0
 for a,c in zip(mv,mv[1:]):
  if abs(c//4-a//4)==2:
   mid=(a//4+c//4)//2*4+(F[a]+F[c])//4
   caps.append((mid,b[mid]));b[mid]=0
 l=mv[-1];q=p
 if p==1 and l>27:q=2
 if p==3 and l<4:q=4
 b[l]=q
 return p,caps
def un(b,mv,st):
 p,caps=st;b[mv[-1]]=0;b[mv[0]]=p
 for mid,v in caps:b[mid]=v
ADV=(0,2,4,6,9,13,18,0)
def ev(b):
 s=0
 for i,p in enumerate(b):
  if not p:continue
  r=i//4;f=F[i];c=3 if 1<f<6 else 0
  if p==1:s+=100+ADV[r]+c+(4 if r==0 else 0)
  elif p==3:s-=100+ADV[7-r]+c+(4 if r==7 else 0)
  elif p==2:s+=172+(6 if 1<r<6 and 1<f<6 else 0)
  else:s-=172+(6 if 1<r<6 and 1<f<6 else 0)
 return s
INF=999999;BUD=4500;TT={};nd=0;K={}
class A(Exception):pass
def S(b,s,d,al,be,nc,ply):
 global nd;nd+=1
 if nd>BUD:raise A
 if nc>=40:return 0
 ms=gen(b,s)
 if not ms:return -100000+ply
 cap=abs(ms[0][1]//4-ms[0][0]//4)==2
 if d<=0 and not cap:return ev(b) if s==0 else -ev(b)
 k=(bytes(b),s,nc);t=TT.get(k);bm=None
 if t:
  bm=t[3]
  if t[0]>=d:
   if t[2]==0:return t[1]
   if t[2]==1:al=max(al,t[1])
   else:be=min(be,t[1])
   if al>=be:return t[1]
 kk=K.get(ply,())
 ms.sort(key=lambda m:(len(m),m in kk),reverse=True)
 if bm in ms:ms.remove(bm);ms.insert(0,bm)
 bv=-INF;a0=al;best=ms[0]
 for j,m in enumerate(ms):
  st=do(b,m)
  ncn=0 if cap else nc+1
  if j==0:v=-S(b,1-s,d-1,-be,-al,ncn,ply+1)
  else:
   v=-S(b,1-s,d-1,-al-1,-al,ncn,ply+1)
   if al<v<be:v=-S(b,1-s,d-1,-be,-al,ncn,ply+1)
  un(b,m,st)
  if v>bv:bv=v;best=m
  if v>al:al=v
  if al>=be:
   if not cap:K[ply]=[m]+[x for x in kk if x!=m][:1]
   break
 TT[k]=(d,bv,2 if bv<=a0 else 1 if bv>=be else 0,best)
 return bv
def best(pos):
 global nd
 f=pos.split();b=[PC[ch] for ch in f[0]]
 s=0 if f[1]=="b" else 1;nc=int(f[2])
 ms=gen(b,s)
 if len(ms)==1:return "".join(NM[i] for i in ms[0])
 bm=ms[0];nd=0;d=1;TT.clear();K.clear()
 while d<60:
  try:
   bv=-INF;al=-INF
   ms.sort(key=len,reverse=True)
   if bm in ms:ms.remove(bm);ms.insert(0,bm)
   for m in ms:
    st=do(b,m)
    v=-S(b,1-s,d-1,-INF,-al,0 if abs(m[1]//4-m[0]//4)==2 else nc+1,1)
    un(b,m,st)
    if v>bv:bv=v;bm=m
    if v>al:al=v
  except A:break
  d+=1
 return "".join(NM[i] for i in bm)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  mv=best(g["position"])
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
