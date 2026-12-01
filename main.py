import json,os,urllib.request as u
E=os.getenv("MAKEFUN_ENV_URL")
N=["abcdefgh"[(i&3)*2+(i>>2&1)]+str(i//4+1)for i in range(32)]
S=[[y*4+(x-(y&1))//2 if 0<=x<8 and 0<=y<8 else-1 for a,b in((-1,1),(1,1),(-1,-1),(1,-1))for x,y in[((s&3)*2+(s>>2&1)+a,(s>>2)+b)]]for s in range(32)]
J=[[S[S[s][d]][d]if S[s][d]>=0 else-1 for d in range(4)]for s in range(32)]
PQ=[ord(c)-48 for c in'/848000/155247736::7;>>:?@@@000/*03-063-06936<9339<63960-360-30*']
P,Q=PQ[:32],PQ[32:]
Z=99999
def G(b,w,k,s):
 oc=b|w;us=(b,w)[s];th=oc^us;cr=(15<<28,15)[s];fi=2*s
 A=[];L=[]
 m=us
 while m:
  bb=m&-m;sq=bb.bit_length()-1;m^=bb;ki=(k>>sq)&1;ds=(0,1,2,3)if ki else(fi,fi+1)
  for d in ds:
   t=S[sq][d]
   if t<0:continue
   if(oc>>t)&1:
    if(th>>t)&1:
     la=J[sq][d]
     if la>=0 and not(oc>>la)&1:
      tb=1<<t
      if not ki and(cr>>la)&1:A.append((sq|la<<5,2,tb,1))
      else:j(la,ki,ds,oc&~tb&~bb,th&~tb,tb,cr,A,sq|la<<5,2)
    continue
   L.append((sq|t<<5,2,0,(cr>>t&1)and not ki))
 return A if A else L
def j(sq,ki,ds,oc,th,ta,cr,M,pa,n):
 a=0
 for d in ds:
  la=J[sq][d]
  if la<0 or(oc>>la)&1:continue
  mi=S[sq][d]
  if not(th>>mi)&1:continue
  a=1;t=ta|1<<mi
  if not ki and(cr>>la)&1:M.append((pa|la<<5*n,n+1,t,1))
  else:j(la,ki,ds,oc&~(1<<mi),th&~(1<<mi),t,cr,M,pa|la<<5*n,n+1)
 if not a and ta:M.append((pa,n,ta,0))
def Y(p,m):
 b,w,k,s,q=p;pa,n,ca,cw=m;fr=pa&31;to=pa>>5*(n-1)&31;wk=(k>>fr)&1;nk=k&~ca
 b,w=((b|1<<to)&~(1<<fr),w&~ca)if s==0 else(b&~ca,(w|1<<to)&~(1<<fr))
 if wk:nk=nk&~(1<<fr)|1<<to
 elif cw:nk|=1<<to
 else:nk&=~(1<<fr)
 return(b,w,nk,1-s,0 if ca else q+1)
def T(m):return"".join(N[m[0]>>5*i&31]for i in range(m[1]))
def V(b,w,k,s,q,n):
 a=0;v=0;m=b|w
 while m:
  x=m&-m;sq=x.bit_length()-1;m^=x;g=2*((b>>sq)&1)-1;u=sq if g>0 else 31-sq
  if(k>>sq)&1:a+=175*g;v+=Q[u]*g
  else:a+=100*g;v+=P[u]*g
 c=(b|w).bit_count();r=a+v+a*(24-c)//96
 g=1-2*s;return g*r+2*n-g*q*(a//50)
class H:
 def __init__(s):
  s.T={};s.K=[0]*256;s.I=[0]*1024;s.TN=0
 def R(s,p):
  s.n=s.a=0;b,w,k,sd,q=p;pc=(b|w).bit_count()
  s.B=(12000,7500,5000)[(pc>9)+(pc>17)]//(1+(s.TN>4e6)*3+(s.TN>6e6)*4)
  M=G(b,w,k,sd)
  if len(M)<2:return M[0]if M else None
  if len(s.T)>4e5:s.T={}
  bs=M[0]
  for d in range(1,21):
   al=-Z-1;sc=[]
   for mv in M:
    v=-s.N(Y(p,mv),d-1,-Z-1,-al,1)
    if s.a:break
    sc.append((v,mv))
    if v>al:al=v
   if s.a:break
   sc.sort(key=lambda t:-t[0]);M=[x[1]for x in sc];bs=M[0]
   if sc[0][0]>=Z-100:break
  s.TN+=s.n;return bs
 def N(s,p,D,al,be,pl):
  s.n+=1
  if s.n>=s.B:s.a=1;return 0
  b,w,k,sd,q=p
  if q>=40:return 0
  M=G(b,w,k,sd)
  if not M:return-Z+pl
  ca=M[0][2]
  if pl>=100 or(D<=0 and not ca):return V(b,w,k,sd,q,len(M))
  t=s.T;ke=b|w<<32|k<<64|sd<<96|q<<97;e=t.get(ke);tv=e[3]if e else None
  if e and e[0]>=D and(e[2]==0 or(e[2]==1 and e[1]>=be)or(e[2]==2 and e[1]<=al)):return e[1]
  k0,k1=s.K[pl*2],s.K[pl*2+1];t0=tv[0]if tv else-1;I=s.I
  M.sort(key=lambda mv:(mv[0]!=t0,-mv[2].bit_count(),not mv[3],mv[0]!=k0 and mv[0]!=k1,-I[mv[0]&1023]))
  a0=al;bs=-Z-1;bm=M[0]
  for i,mv in enumerate(M):
   q=Y(p,mv);r=D>2 and i>2 and not mv[2]and not mv[3]
   v=-s.N(q,D-1-r,-be if not i else-al-1,-al,pl+1)
   if al<v<be and i:v=-s.N(q,D-1,-be,-al,pl+1)
   if s.a:return 0
   if v>bs:bs,bm=v,mv
   if v>al:al=v
   if al>=be:
    if mv[2]==0 and not mv[3]:
     if s.K[pl*2]!=mv[0]:s.K[pl*2+1]=s.K[pl*2];s.K[pl*2]=mv[0]
     s.I[mv[0]&1023]+=D*D
    break
  fl=2 if bs<=a0 else 1 if bs>=be else 0
  t[ke]=(D,bs,fl,bm)
  return bs
def R2(t):
 p,sd,q=t.split();b=w=k=0
 for i,c in enumerate(p):
  if c in"bB":b|=1<<i
  if c in"wW":w|=1<<i
  if c in"BW":k|=1<<i
 return(b,w,k,sd!="b",int(q))
def O(pa,bd):return json.load(u.urlopen(u.Request(E+pa,data=json.dumps(bd).encode())))
if __name__=="__main__":
 h=H()
 while 1:
  g=O("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   try:mv=T(h.R(R2(g["position"])))
   except:mv=None
   lg=g["legal_moves"]
   if mv not in lg:mv=lg[0]
   g=O("/move",{"game":g["game"],"move":mv})
