import json,os,urllib.request as U
E=os.environ['MAKEFUN_ENV_URL']
def P(p,b):return json.load(U.urlopen(U.Request(E+p,json.dumps(b).encode())))
Q=[];S={};V=0;R=[0,0];F=[0,0];K=int.bit_count
for s in range(32):
 r=s>>2;f=s%4*2+r%2;p=(f+r)//2+9*((r-f)//2+3)+20;Q+=[p];S[p]=r,f;V|=1<<p
 for i,z in((0,7),(1,0)):R[i]|=(r==z)<<p;F[i]|=(r==z-1+2*i)<<p
N={p:chr(97+f)+str(r+1)for p,(r,f)in S.items()}
D=(1,9),(-1,-9);A=1,9,-1,-9
def B(m):
 while m:l=m&-m;yield l.bit_length()-1;m^=l
def h(m,d):return m<<d if d>0 else m>>-d
def cs(me,op,k,c):
 o=[];e=V&~(me|op);J=0
 for d in A:J|=h(op,-d)&h(e,-2*d)&me&(-1 if d in D[c]else k)
 for p in B(J):g=k>>p&1;j(p,me&~(1<<p),op,k&~(1<<p),g,A if g else D[c],e|1<<p,[p],o,c)
 return o
def j(p,me,op,k,g,ds,e,pa,o,c):
 f=0
 for d in ds:
  m=p+d;t=m+d
  if op>>m&1 and e>>t&1:
   f=1;n=op&~(1<<m);q=k&~(1<<m)
   if not g and R[c]>>t&1:o+=[(pa+[t],me|1<<t,n,q|1<<t)]
   else:j(t,me,n,q,g,ds,e|1<<m,pa+[t],o,c)
 if not f and pa[1:]:o+=[(pa,me|1<<p,op,k|g<<p)]
def qt(me,op,k,c):
 o=[];e=V&~(me|op);mk=me&k
 for d in A:
  for q in B(h(me^mk if d in D[c]else 0,d)&e):f=q-d;o+=[([f,q],me^1<<f^1<<q,op,k|(R[c]>>q&1)<<q)]
 for d in A:
  for q in B(h(mk,d)&e):f=q-d;o+=[([f,q],me^1<<f^1<<q,op,k^1<<f^1<<q)]
 return o
def tb(c,w):
 t=[[0]*256 for _ in range(8)]
 for p,(r,f)in S.items():
  v=w(7-r,7-f)if c else w(r,f)
  for x in range(256):t[p-20>>3][x]+=v*(x>>(p-20&7)&1)
 return t
TM=[tb(c,lambda r,f:[0,0,2,4,7,11,16,0][r]+3*(1<r<6 and 1<f<6)-(f in(0,7))+(r<1)*(8 if f in(2,6)else 4*(f==4)))for c in(0,1)]
TK=tb(0,lambda r,f:3*(min(f,7-f)+min(r,7-r))-6)
def ps(t,m):return sum(t[i][m>>20+8*i&255]for i in range(8))
def ev(me,op,k,c,nc):
 mm=me&~k;mk=me&k;om=op&~k;ok=op&k;e=V&~(me|op);u,v=D[c];r=F[c]&mm;q=F[1-c]&om
 a=K(mm);b=K(mk);x=K(om);y=K(ok);t=100*(a-x)+130*(b-y)
 s=t+t*(24-a-b-x-y)//96+ps(TM[c],mm)-ps(TM[1-c],om)+2*(K(h(mm,u)&e)+K(h(mm,v)&e)-K(h(om,-u)&e)-K(h(om,-v)&e))+12*(K((h(r,u)|h(r,v))&e)-K((h(q,-u)|h(q,-v))&e))
 if b or y:s+=ps(TK,mk)-ps(TK,ok)
 return s*(40-nc)//24 if nc>16 else s
M=30000;X=KeyError;T={};H={};C=[0]*4;W=[0];KL=[[0,0]for _ in range(130)]
def ab(me,op,k,c,nc,d,a,b,y):
 C[0]+=1
 if C[0]>C[1]:raise X
 if nc>39 or C[2]+y>399:return 0
 ms=cs(me,op,k,c);cp=1
 if not ms:
  if d<1:return ev(me,op,k,c,nc)
  ms=qt(me,op,k,c);cp=0
  if not ms:return y-M
 key=me,op,k,c,nc;z=T.get(key);bm=0;kl=KL[y]
 if z:
  zd,zf,zs,bm=z
  if zd>=d and(zf<1 or zf<2 and zs>=b or zf>1 and zs<=a):return zs
 if ms[1:]:ms.sort(key=lambda m:((x:=m[0][0]*99+m[0][-1])==bm,x==kl[0],x==kl[1],H.get((c,x),0)),reverse=True)
 elif y<60:d+=1
 a0=a;bs=-M;bk=0;nn=(1-cp)*(nc+1)
 for i,m in enumerate(ms):
  w=m[2],m[1],m[3],1-c,nn
  if i<1:v=-ab(*w,d-1,-b,-a,y+1)
  else:
   v=a+1
   if y*(1-cp)and i>1 and d>1 and not m[3]&~k:v=-ab(*w,d-2-(i>5 and d>4),-a-1,-a,y+1)
   if v>a:
    v=-ab(*w,d-1,-a-1,-a,y+1)
    if a<v<b:v=-ab(*w,d-1,-b,-v,y+1)
  if v>bs:
   bs=v;bk=m[0][0]*99+m[0][-1]
   if v>a:
    a=v
    if y<1:W[0]=m
    if a>=b:
     if not cp:
      H[c,bk]=H.get((c,bk),0)+d*d
      if kl[0]!=bk:kl[1]=kl[0];kl[0]=bk
     break
 T[key]=d,(bs>=b)+2*(bs<=a0),bs,bk
 return bs
def go(me,op,k,c,nc,lim):
 ms=cs(me,op,k,c)or qt(me,op,k,c);C[0]=C[3]=0;C[1]=lim;W[0]=ms[0];T.pop((me,op,k,c,nc),0)
 try:
  for d in range(1,60)if ms[1:]else():
   C[3]=ab(me,op,k,c,nc,d,-M-1,M+1,0)
   if abs(C[3])>M-200:break
 except X:pass
 return W[0][0]
TOT=16e6;used=rs=0
g=P('/game',{})
while g.get('status')!='done':
 if g['status']!='your_move':g=P('/game',{});continue
 z=g['position'].split();me=[0,0];k=0;n=g['game']
 for s,ch in enumerate(z[0]):
  if ch>'.':me[ch in'wW']|=1<<Q[s];k|=(ch<'a')<<Q[s]
 c=z[1]=='w';C[2]=y=g['plies']
 if y<10:T.clear();H.clear();[l.__init__((0,0))for l in KL]
 if len(T)>2e6:T.clear()
 lim=max(1500,min(2e5,(TOT-used)//((g['games']-n)*50+max(15,55-y//2))))
 if g['clock_left_ms']<25e3:lim=1500
 m=''.join(N[p]for p in go(me[c],me[1-c],k,c,int(z[2]),lim));used+=C[0]
 rs=rs+1 if C[3]<-450 and y>20 else 0
 if rs>1:rs=0;g=P('/resign',{'game':n});continue
 if m not in g['legal_moves']:m=g['legal_moves'][0]
 g=P('/move',{'game':n,'move':m})
