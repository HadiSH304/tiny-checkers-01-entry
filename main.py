import json as j,http.client as h,zlib,base64
from os import environ as E
u=E['MAKEFUN_ENV_URL'][7:].split(':');V=h.HTTPConnection(u[0],int(u[1]))
def P(p,b):
 V.request('POST',p,j.dumps(b));return j.load(V.getresponse())
Y=[x-128 for x in zlib.decompress(base64.b85decode('c-jGg0Du3++TqZ*%FxNexWdD_xW&x3yR^2wy|cNt&e+1&=i0ie+1J*%$I0Q-+Rxd#)Ys$9w9(4O&fLJu*UH`D#n!q^BQ+L7K|w7?N;*MLQaU&}PC-gOHb_1|KsZV;EgvvL6($oxEHDK(9y264Bq}a19was_8Zt}+B_}QwCL{r_Kt96'))]
S=[-1]*128;J=S[:]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  x,y=(1,1,-1,-1)[d],(-1,1,-1,1)[d];c,e=r+x,f+y;t=q*4+d
  S[t]=c*4+(e>>1) if 0<=c<8 and 0<=e<8 else -1
  c,e=r+2*x,f+2*y;J[t]=c*4+(e>>1) if 0<=c<8 and 0<=e<8 else -1
M=1e5;T={};N=[0,0];KL=[0]*256;A=[0]
def ls(m):return (m&-m).bit_length()-1
nq=lambda q:'abcdefgh'[(q&3)*2+(q>>2&1)]+str((q>>2)+1)
def jm(f,q,k,oc,th,cap,mv,s,pc,n):
 d0=0 if k or s==0 else 2;d1=3 if k else d0+1;an=0
 for d in range(d0,d1+1):
  l=J[q*4+d]
  if l<0 or oc>>l&1:continue
  m=S[q*4+d]
  if not th>>m&1:continue
  an=1;c=cap|1<<m;p=pc|l<<5*n
  if not k and (l>=28 if s==0 else l<4):mv.append(p|(n+1)<<65|c<<70)
  else:jm(f,l,k,oc^1<<m,th^1<<m,c,mv,s,p,n+1)
 if not an and cap:mv.append(pc|n<<65|cap<<70)
def gn(B,W,K,s):
 us=B if s==0 else W;th=W if s==0 else B;oc=B|W;mv=[];m=us
 while m:
  q=ls(m);m&=m-1;jm(q,q,K>>q&1,oc^1<<q,th,0,mv,s,q,1)
 if mv:return mv
 m=us
 while m:
  q=ls(m);m&=m-1;k=K>>q&1
  d0=0 if k or s==0 else 2;d1=3 if k else d0+1
  for d in range(d0,d1+1):
   t=S[q*4+d]
   if t>=0 and not oc>>t&1:mv.append(q|t<<5|2<<65)
 return mv
def ev(B,W,K,s):
 O=B if s==0 else W;F=W if s==0 else B;v=0
 for G,g in((O,0),(F,64)):
  m=G
  while m:
   q=ls(m);m&=m-1;v+=Y[g+32*(K>>q&1)+q]
 return v
def mk(B,W,K,s,m):
 f=m&31;n=m>>65&31;t=m>>5*n-5&31;c=m>>70&0xffffffff;w=K>>f&1;cr=not w and(t>=28 if s==0 else t<4)
 if s==0:B2=B^1<<f|1<<t;W2=W&~c
 else:W2=W^1<<f|1<<t;B2=B&~c
 K2=K&~c
 if w:K2^=1<<f|1<<t
 elif cr:K2|=1<<t
 return B2,W2,K2
def nm(B,W,K,s,q,gp,dp,al,be,pl):
 N[0]+=1
 if N[0]>=N[1]>0:A[0]=1;return 0
 if q>=40 or gp>=400:return 0
 mv=gn(B,W,K,s)
 if not mv:return -M+pl
 if pl>=128 or dp<=0 and not mv[0]>>70&0xffffffff:return ev(B,W,K,s)
 ky=(B,W,K,s,q,gp)
 e=T.get(ky);tt=-1
 if e and e[0]>=dp:
  if e[1]==1 or e[1]==2 and e[2]>=be or e[1]==3 and e[2]<=al:return e[2]
  tt=e[3]
 mv.sort(key=lambda m:(m==tt,(m>>70&0xffffffff).bit_count(),m==KL[pl*2]),reverse=True)
 a0=al;bs=-M-1;bm=mv[0]
 for m in mv:
  B2,W2,K2=mk(B,W,K,s,m)
  sc=-nm(B2,W2,K2,s^1,0 if m>>70&0xffffffff else q+1,gp+1,dp-1,-be,-al,pl+1)
  if A[0]:return 0
  if sc>bs:bs=sc;bm=m
  if sc>al:al=sc
  if al>=be:
   if not m>>70&0xffffffff:
    if KL[pl*2]!=m:KL[pl*2+1]=KL[pl*2];KL[pl*2]=m
   break
 T[ky]=(dp,3 if bs<=a0 else 2 if bs>=be else 1,bs,bm)
 return bs
def rt(B,W,K,s,q,gp,bud):
 mv=gn(B,W,K,s)
 if len(mv)==1:return mv[0]
 pc=B.bit_count()+W.bit_count();n=len(mv)
 bud=bud*(14 if pc<=12 else 12 if mv[0]>>70 else 11 if n>=8 else 5 if n==2 else 7)//10
 N[0]=0;A[0]=0
 bd=[[0,m]for m in mv]
 for d in range(64):
  N[1]=bud if d else 0;al=-M-1
  for p in bd:
   B2,W2,K2=mk(B,W,K,s,p[1])
   p[0]=-nm(B2,W2,K2,s^1,0 if p[1]>>70&0xffffffff else q+1,gp+1,d,-M-1,-al,1)
   if A[0]:break
   if p[0]>al:al=p[0]
  if A[0]:break
  bd.sort(key=lambda p:-p[0])
  if bd[0][0]>=M-200:break
 return bd[0][1]
def ps(p):
 a,b,q=p.split();B=W=K=0
 for i,ch in enumerate(a):
  if ch!='.':
   v=1<<i
   if ch in'bB':B|=v
   else:W|=v
   if ch.isupper():K|=v
 return B,W,K,b=='w',int(q)
while 1:
 g=P('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  B,W,K,s,q=ps(g['position']);lg=g['legal_moves']
  if len(lg)==1:mv=lg[0]
  else:
   try:b=rt(B,W,K,s,q,g['plies'],9000);mv=''.join(nq(b>>5*i&31)for i in range(b>>65&31))
   except:mv=lg[0]
  if mv not in lg:mv=lg[0]
  g=P('/move',{'game':g['game'],'move':mv})
