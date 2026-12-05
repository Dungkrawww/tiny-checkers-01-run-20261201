import json,os
from urllib.request import Request,urlopen
U=os.getenv("MAKEFUN_ENV_URL")
FA=0x0101010101010101;FH=FA<<7;R8=0xFF00000000000000;CR=R8|255
D=((7,FA),(9,FH),(-7,FH),(-9,FA));A=[0,0,2,4,7,11,16,0]
FM=[0]*64;FK=[0]*64
for i in range(32):
 r=i//4;f=i%4*2+r%2;b=r*8+f
 FM[b]=A[r]+3*(2<=r<=5)*(2<=f<=5)-(f in(0,7))+(r==0)*(8*(f in(2,6))+4*(f==4))
 FK[b]=3*(min(f,7-f)+min(r,7-r))-6
INF=100000;BUD=30000;N=[0];TT={};KL=[[0,0]]*64
class E(Exception):pass
def sh(x,d,m):return (x&~m)<<d&2**64-1 if d>0 else (x&~m)>>-d
def dm(s):return((7,FA),(9,FH)) if s>0 else((-9,FA),(-7,FH))
def jc(P,O,K,s,b,frm,pth,cps,out):
 occ=P|O;f=0;k=K&frm;DM=dm(s)
 for d,m in D if k else DM:
  a=sh(b,d,m)
  if a&O:
   l=sh(a,d,m)
   if l and not l&occ:
    f=1;P2=(P&~b)|l;O2=O&~a
    if not k and l&CR:out.append((frm,l,cps|a,pth+(l,)))
    else:jc(P2,O2,K,s,l,frm,pth+(l,),cps|a,out)
 if not f:out.append((frm,b,cps,pth))
def gn(P,O,K,s):
 occ=P|O;out=[];men=P&~K;kg=P&K;DM=dm(s)
 for bits,im in((men,1),(kg,0)):
  for d,m in DM if im else D:
   a=sh(bits,d,m)&O;l=sh(a,d,m)&~occ
   while l:
    b=l&-l;l^=b;cap=sh(b,-d,0);frm=sh(b,-2*d,0)
    if im and b&CR:out.append((frm,b,cap,(frm,b)))
    else:jc((P&~frm)|b,O&~cap,K,s,b,frm,(frm,b),cap,out)
 if out:return out
 for bits,im in((men,1),(kg,0)):
  for d,m in DM if im else D:
   l=sh(bits,d,m)&~occ
   while l:
    b=l&-l;l^=b;frm=sh(b,-d,0)
    out.append((frm,b,0,(frm,b)))
 return out
def pv(x,t,m):
 s=0
 while x:
  b=x&-x;x^=b;i=b.bit_length()-1;s+=t[i if not m else 63-i]
 return s
def ev(P,O,K,s):
 pm=P&~K;om=O&~K;pk=P&K;ok=O&K
 mat=100*(pm.bit_count()-om.bit_count())+130*(pk.bit_count()-ok.bit_count())
 a=s<0
 pos=pv(pm,FM,a)-pv(om,FM,not a)+pv(pk,FK,a)-pv(ok,FK,not a)
 return mat+pos+int(mat*(24-P.bit_count()-O.bit_count())/96)
def ov(m,P,O,K,tm,pl):
 return 10000*(tm and m[0]==tm[0] and m[1]==tm[1])+100*m[2].bit_count()+30*(m[2]&K).bit_count()+500*(not(K&m[0]) and bool(m[1]&CR))+200*(KL[pl]==[m[0],m[1]])
def ap(P,O,K,m):
 frm,to,cps=m[:3]
 P2=(P&~frm)|to;O2=O&~cps;K2=K&~frm&~cps
 if K&frm or to&CR:K2|=to
 return O2,P2,K2
def qs(P,O,K,s,al,be,pl):
 N[0]+=1
 if N[0]>BUD:raise E
 t=ev(P,O,K,s)
 if t>=be:return be
 al=max(al,t)
 if t+600<al:return al
 ms=gn(P,O,K,s)
 if not ms:return -10000+pl
 if not ms[0][2]:return al
 for m in sorted(ms,key=lambda m:-ov(m,P,O,K,0,pl)):
  v=-qs(*ap(P,O,K,m),-s,-be,-al,pl+1)
  if v>=be:return be
  if v>al:al=v
 return al
def sr(P,O,K,s,d,al,be,pl):
 N[0]+=1
 if N[0]>BUD:raise E
 if d==0:return qs(P,O,K,s,al,be,pl)
 ms=gn(P,O,K,s)
 if not ms:return -10000+pl
 ao=al;key=(P,O,K,s);e=TT.get(key);tm=0
 if e and e[0]>=d:
  if e[1]==0 or e[1]==1 and e[2]>=be or e[1]==2 and e[2]<=al:return e[2]
  tm=e[3]
 ms.sort(key=lambda m:-ov(m,P,O,K,tm,pl))
 bo=al;bm=0;fg=2
 for m in ms:
  v=-sr(*ap(P,O,K,m),-s,d-1,-be,-al,pl+1)
  if v>bo:bo=v;bm=m
  if bo>=be:
   fg=1
   if m[2]==0:KL[pl]=[m[0],m[1]]
   break
 TT[key]=(d,0 if ao<bo<be else fg,bo,bm)
 return bo
def rt(P,O,K,s,ms):
 global TT
 if len(ms)==1:return ms[0]
 TT={};N[0]=0;bm=ms[0]
 try:
  for d in range(2,13):
   al=-INF;bb=0
   for m in sorted(ms,key=lambda m:-ov(m,P,O,K,bm,0)):
    v=-sr(*ap(P,O,K,m),-s,d-1,-INF,-al,1)
    if v>al:al=v;bb=m
   if bb:bm=bb
 except E:pass
 return bm
def ps(p,body):
 q=Request(U+p,data=json.dumps(body).encode())
 try:
  with urlopen(q,timeout=30) as r:return json.load(r)
 except Exception:return {"_e":1}
def bn(b):
 i=b.bit_length()-1;return "abcdefgh"[i&7]+str((i>>3)+1)
def main():
 if not U:return
 while True:
  g=ps("/game",{})
  if "_e" in g or g.get("status")=="done":break
  while g.get("status")=="your_move":
   p=g["position"];lg=g["legal_moves"];bd,sd,_=p.split();wh=sd=="w"
   S=[0,0];K=0
   for i,ch in enumerate(bd):
    if ch!='.':
     b=1<<((i//4)*8+(i%4)*2+(i//4)%2);S[ch in"wW"]|=b
     if ch.isupper():K|=b
   B,W=S
   P,O,s=(B,W,1) if not wh else (W,B,-1)
   ms=gn(P,O,K,s)
   mv="".join(bn(x) for x in rt(P,O,K,s,ms)[3]) if ms else lg[0]
   if mv not in lg:mv=lg[0]
   g=ps("/move",{"game":g["game"],"move":mv})
   if "_e" in g:g=ps("/move",{"game":g["game"],"move":lg[0]})
main()
