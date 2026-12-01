import json,os
from urllib.request import Request,urlopen
U=os.environ.get("MAKEFUN_ENV_URL")
CV={"b":1,"B":2,"w":-1,"W":-2}
NB=[];JP=[];MD=[[-1]*32 for _ in range(32)];NM=[];NI={}
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;NM.append("abcdefgh"[f]+str(r+1));NI[NM[-1]]=i;a=[];b=[]
 for dr,df in((-1,-1),(-1,1),(1,-1),(1,1)):
  x,y=r+dr,f+df
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:
   j=x*4+(y-x%2)//2;a.append(j);x+=dr;y+=df
   if 0<=x<8 and 0<=y<8:k=x*4+(y-x%2)//2;b.append(k);MD[i][k]=j
   else:b.append(-1)
  else:a.append(-1);b.append(-1)
 NB.append(a);JP.append(b)
PM=[5*(i//4)+(2 if i<4 else 0)+(3 if 2<=(i%4)*2+(i//4)%2<=5 else 0) for i in range(32)]
PK=[int(6-abs((i%4)*2+(i//4)%2-3.5)-abs(i//4-3.5)) for i in range(32)]
INF=100000;BUD=4000;N=[0];TT={};KL=[[0,0] for _ in range(64)]
class A(Exception):pass
def jm(b,s,i,p,o):
 k=abs(b[i])==2;g=0
 for d in range(4):
  if not k and((s>0 and d<2)or(s<0 and d>1)):continue
  m=NB[i][d];l=JP[i][d]
  if m>=0 and l>=0 and b[m]*s<0 and b[l]==0:
   g=1;v=b[m];q=b[i];b[i]=0;b[m]=0;b[l]=q
   if abs(q)==1 and((s>0 and l>27)or(s<0 and l<4)):b[l]=2*s;o.append(p+[l])
   else:jm(b,s,l,p+[l],o)
   b[i]=q;b[m]=v;b[l]=0
 if not g and len(p)>1:o.append(p)
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:jm(b,s,i,[i],c)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in range(4):
    if abs(p)==1 and((s>0 and d<2)or(s<0 and d>1)):continue
    j=NB[i][d]
    if j>=0 and b[j]==0:o.append([i,j])
 return o
def ap(b,m,s):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,c in zip(m,m[1:]):
  q=MD[a][c]
  if q>=0:n[q]=0
 l=m[-1]
 if abs(p)==1 and((s>0 and l>27)or(s<0 and l<4)):p=2*s
 n[l]=p;return n
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   j=i if p>0 else 31-i
   t+=(100+PM[j] if abs(p)==1 else 140+PK[j])*(1 if p>0 else -1)
 return t*s
def ov(b,m,s,t,pl):
 v=0
 if t and m[0]==t[0] and m[-1]==t[-1]:v+=10000
 for a,c in zip(m,m[1:]):
  q=MD[a][c]
  if q>=0:v+=100*abs(b[q])
 if abs(b[m[0]])==1 and((s>0 and m[-1]>27)or(s<0 and m[-1]<4)):v+=500
 if KL[pl][0]==m[0] and KL[pl][1]==m[1]:v+=200
 return v
def qs(b,s,al,be,pl):
 N[0]+=1
 if N[0]>BUD:raise A
 ms=gn(b,s)
 if not ms:return -10000+pl
 t=ev(b,s)
 if t>=be:return be
 if t>al:al=t
 if abs(ms[0][0]//4-ms[0][1]//4)==2:
  for m in sorted(ms,key=lambda m:-ov(b,m,s,0,pl)):
   v=-qs(ap(b,m,s),-s,-be,-al,pl+1)
   if v>=be:return be
   if v>al:al=v
 return al
def sr(b,s,d,al,be,pl):
 N[0]+=1
 if N[0]>BUD:raise A
 if d==0:return qs(b,s,al,be,pl)
 ms=gn(b,s)
 if not ms:return -10000+pl
 ao=al;key=(tuple(b),s);e=TT.get(key);tm=0
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=al:return e[2]
  tm=e[3]
 ms.sort(key=lambda m:-ov(b,m,s,tm,pl))
 bo=al;bm=0;fl=2
 for m in ms:
  v=-sr(ap(b,m,s),-s,d-1,-be,-al,pl+1)
  if v>bo:bo=v;bm=m
  if bo>=be:fl=1;break
 if bm and abs(bm[0]//4-bm[1]//4)==1:KL[pl]=[bm[0],bm[1]]
 TT[key]=(d,0 if ao<bo<be else fl,bo,bm)
 return bo
def rt(b,s,ms):
 global TT
 if len(ms)==1:return ms[0]
 TT={};N[0]=0;bm=ms[0]
 try:
  for d in range(2,13):
   al=-INF;bb=0
   for m in sorted(ms,key=lambda m:(m!=bm,-ov(b,m,s,bm,0))):
    v=-sr(ap(b,m,s),-s,d-1,-INF,-al,1)
    if v>al:al=v;bb=m
   if bb:bm=bb
 except A:pass
 return bm
def ps(p,body):
 q=Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q,timeout=30) as r:return json.load(r)
 except Exception as e:return {"_e":getattr(e,"code",str(e))}
def main():
 if not U:return
 while True:
  g=ps("/game",{})
  if "_e" in g or g.get("status")=="done":break
  while g.get("status")=="your_move":
   p=g["position"];lg=g["legal_moves"];b=[CV.get(c,0) for c in p.split()[0]];s=1 if p.split()[1]=="b" else -1
   ms=[[NI[x] for x in [m[i:i+2] for i in range(0,len(m),2)]] for m in lg]
   mv=rt(b,s,ms);st="".join(NM[i] for i in mv)
   if st not in lg:st=lg[0]
   g=ps("/move",{"game":g["game"],"move":st})
   if "_e" in g:g=ps("/move",{"game":g["game"],"move":lg[0]})
main()
