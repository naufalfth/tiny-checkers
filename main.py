import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
NM=[chr(97+(i&3)*2+(i>>2&1))+str(i//4+1)for i in range(32)]
ST=[[]for _ in range(32)];JP=[[]for _ in range(32)]
for s in range(32):
 r,p=s//4,s%4;f=p*2+r%2
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   t=a*4+b//2;ST[s].append((t,dr));c,d=r+2*dr,f+2*df
   if 0<=c<8 and 0<=d<8:JP[s].append((c*4+d//2,t,dr))
PM=tuple(6*(i//4)+(2 if 2<=((i&3)*2+(i>>2&1))<=5 else 0)for i in range(32))
PK=tuple(14-abs(2*(i//4)-7)-abs(2*((i&3)*2+(i>>2&1))-7)for i in range(32))
def jp(b,s,t,j,sd,pa,ca):
 p=b[s];v=b[j];b[s]=0;b[j]=0;b[t]=p
 c=p&1 and((sd==0 and t>27)or(sd==1 and t<4))
 if c:b[t]=p+1
 o=[]
 if not c:
  for t2,j2,dr in JP[t]:
   if p&1 and dr!=1-2*sd:continue
   if b[j2] and(b[j2]-1)//2!=sd and b[t2]==0:o+=jp(b,t,t2,j2,sd,pa+(t2,),ca+(j2,))
 if not o:o=[(pa,ca)]
 b[s]=p;b[j]=v;b[t]=0
 return o
def gn(b,sd):
 c=[]
 for s,p in enumerate(b):
  if p and(p-1)//2==sd:
   for t,j,dr in JP[s]:
    if p&1 and dr!=1-2*sd:continue
    if b[j] and(b[j]-1)//2!=sd and b[t]==0:c+=jp(b,s,t,j,sd,(s,t),(j,))
 if c:return c
 m=[]
 for s,p in enumerate(b):
  if p and(p-1)//2==sd:
   for t,dr in ST[s]:
    if p&1 and dr!=1-2*sd:continue
    if b[t]==0:m.append(((s,t),()))
 return m
def ap(b,m,sd):
 c=bytearray(b);p=c[m[0][0]];c[m[0][0]]=0
 for j in m[1]:c[j]=0
 e=m[0][-1];c[e]=p
 if p&1 and((sd==0 and e>27)or(sd==1 and e<4)):c[e]=p+1
 return c
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p==1:s+=100+PM[i];n+=1
  elif p==2:s+=175+PK[i];n+=1
  elif p==3:s-=100+PM[31-i];n+=1
  elif p==4:s-=175+PK[31-i];n+=1
 if n<11:s+=s//4
 return s
T={};H=[[0]*1024,[0]*1024];N=0;LIM=0
class B(Exception):pass
def qs(b,sd,al,be,nc,pl,py):
 global N;N+=1
 if N>LIM:raise B
 mv=gn(b,sd)
 if nc>=40:return 0
 if not mv:return-100000+py
 if pl>=400:return 0
 cp=[m for m in mv if m[1]]
 if not cp:return(1-2*sd)*ev(b)
 cp.sort(key=lambda m:-len(m[1]))
 v=-1000000
 for m in cp:
  s=-qs(ap(b,m,sd),1-sd,-be,-al,0,pl+1,py+1)
  if s>v:v=s
  if v>al:al=v
  if al>=be:break
 return v
def sr(b,sd,d,al,be,nc,pl,py):
 global N;N+=1
 if N>LIM:raise B
 if nc>=40:return 0
 if pl>=400:return 0
 if d<=0:return qs(b,sd,al,be,nc,pl,py)
 k=(bytes(b),sd,nc*(nc>19));e=T.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=al:return e[2]
 mv=gn(b,sd)
 if not mv:return-100000+py
 mv.sort(key=lambda m:99999 if e and m==e[3] else 1000*len(m[1])+H[sd][m[0][0]*32+m[0][-1]],reverse=True)
 ao=al;v=-1000000;bm=None
 for m in mv:
  s=-sr(ap(b,m,sd),1-sd,d-1,-be,-al,0 if m[1] else nc+1,pl+1,py+1)
  if s>v:v=s;bm=m
  if v>al:al=v
  if al>=be:
   if not m[1]:H[sd][m[0][0]*32+m[0][-1]]+=d*d
   break
 T[k]=(d,0 if ao<v<be else 1 if v>=be else 2,v,bm)
 return v
def th(b,sd,nc,pl):
 mv=gn(b,sd)
 if len(mv)==1:return mv[0]
 mv.sort(key=lambda m:(-len(m[1]),m[0]));bm=mv[0];d=1
 while d<30:
  try:
   v=-1000000;al=-1000000
   for m in mv:
    s=-sr(ap(b,m,sd),1-sd,d-1,-1000000,-al,0 if m[1] else nc+1,pl+1,1)
    if s>v:v=s;bm=m
    if s>al:al=s
   mv.remove(bm);mv.insert(0,bm);d+=1
  except B:break
 return bm
def post(p,y):
 r=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(r)as x:return json.load(x)
def pos(s):
 b=bytearray(32)
 for i,c in enumerate(s.split()[0]):b[i]=".bBwW".index(c)
 return b
def fmt(m):return"".join(NM[s]for s in m[0])
UD=0;TOT=28000000
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split();b=pos(g["position"]);sd=0 if ps[1]=="b" else 1;nc=int(ps[2]);pl=g["plies"]
  mv=gn(b,sd)
  if {fmt(m)for m in mv}!={*g["legal_moves"]}:
   m2=max(g["legal_moves"],key=lambda x:(len(x)//2-1,x))
   g=post("/move",{"game":g["game"],"move":m2});continue
  LIM=max(1200,min(120000,(TOT-UD)//max(1,(25-g["game"])*55)));N=0
  m=th(b,sd,nc,pl);UD+=N
  g=post("/move",{"game":g["game"],"move":fmt(m)})
print("done",file=sys.stderr)
