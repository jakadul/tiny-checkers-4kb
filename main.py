import json,os,urllib.request as U
E=os.environ['MAKEFUN_ENV_URL']
def P(p,b):
    return json.load(U.urlopen(U.Request(E+p,json.dumps(b).encode(),{'content-type':'application/json'})))
S=[[] for _ in range(32)];J=[[] for _ in range(32)]
def sq(r,f):
    return r*4+f//2 if 0<=r<8 and 0<=f<8 else -1
for i in range(32):
    r=i//4;f=i%4*2+r%2
    for d in 1,-1:
        for e in 1,-1:
            t=sq(r+d,f+e);l=sq(r+2*d,f+2*e)
            if t>=0:S[i]+=[(d,t)]
            if l>=0:J[i]+=[(d,t,l)]
MB=[100+4*(i//4)+(5 if i%4 in(1,2) and 0<i//4<7 else 0)+(8 if i in(1,2) else 0) for i in range(32)]
KV=[160+(6 if i%4 in(1,2) and 1<i//4<6 else 0) for i in range(32)]
def jmp(b,s,i,o,k,path,caps,out):
    f=0
    for d,v,l in J[i]:
        if (k or d==s) and b[v]*s<0 and (b[l]==0 or l==o) and v not in caps:
            f=1
            if not k and l//4==(7 if s>0 else 0):out.append((path+[l],caps+[v]))
            else:jmp(b,s,l,o,k,path+[l],caps+[v],out)
    if not f and caps:out.append((path,caps))
def gen(b,s):
    cs=[]
    for i in range(32):
        p=b[i]*s
        if p>0:
            for d,v,l in J[i]:
                if (p>1 or d==s) and b[v]*s<0 and b[l]==0:jmp(b,s,i,i,p>1,[i],[],cs);break
    if cs:return cs
    for i in range(32):
        p=b[i]*s
        if p>0:
            for d,t in S[i]:
                if (p>1 or d==s) and b[t]==0:cs.append(([i,t],[]))
    return cs
def mk(b,m):
    c=b[:];a=m[0][0];z=m[0][-1];p=c[a];c[a]=0
    for v in m[1]:c[v]=0
    if abs(p)==1 and z//4==(7 if p>0 else 0):p*=2
    c[z]=p
    return c
def ev(b,s):
    v=0;n=0
    for i in range(32):
        p=b[i]
        if p:
            n+=1
            if p==1:v+=MB[i]
            elif p==-1:v-=MB[31-i]
            elif p==2:v+=KV[i]
            else:v-=KV[i]
    return (v+v*(24-n)//40)*s
class X(Exception):pass
T={};H={};N=[0,0]
def ab(b,s,d,a,be,nc):
    N[0]+=1
    if N[0]>N[1]:raise X
    if nc>=40:return 0
    ms=gen(b,s)
    if not ms:return -9000-d
    if d<=0 and not ms[0][1]:return ev(b,s)
    k=(tuple(b),s);e=T.get(k);bm=None
    if e:
        bm=e[1]
        if e[0]>=d and (e[2]==0 or e[2]==1 and e[3]>=be or e[2]==-1 and e[3]<=a):return e[3]
    ms.sort(key=lambda m:(m[0]==bm,H.get((m[0][0],m[0][-1]),0)),reverse=True)
    a0=a;best=None
    for m in ms:
        v=-ab(mk(b,m),-s,d-1,-be,-a,0 if m[1] else nc+1)
        if v>a:
            a=v;best=m[0]
            if a>=be:
                H[(m[0][0],m[0][-1])]=H.get((m[0][0],m[0][-1]),0)+d*d
                break
    T[k]=(d,best or bm,0 if a0<a<be else 1 if a>=be else -1,a)
    return a
def pick(g,lim):
    pos=g['position'].split();b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c] for c in pos[0]]
    s=1 if pos[1]=='b' else -1;nc=int(pos[2])
    ms=gen(b,s);N[0]=0
    if len(ms)==1:return ms[0][0]
    N[1]=lim
    if len(T)>1500000:T.clear()
    best=ms[0][0]
    try:
        for d in range(1,40):
            a=-99999;cur=None
            ms.sort(key=lambda m:m[0]!=best)
            for m in ms:
                v=-ab(mk(b,m),-s,d-1,-99999,-a,0 if m[1] else nc+1)
                if v>a:a=v;cur=m[0]
            best=cur
            if abs(a)>8000:break
    except X:pass
    return best
def name(p):
    return ''.join('abcdefgh'[i%4*2+i//4%2]+str(i//4+1) for i in p)
TOT=int(os.environ.get('NODES','20000000'))
used=0
g=P('/game',{})
while g.get('status')!='done':
    if g['status']=='your_move':
        left=g['games']-g['game']+1
        if g['plies']<8:T.clear();H.clear()
        lim=max(300,min(90000,(TOT-used)//left//25))
        if g['clock_left_ms']<30000:lim=300
        m=name(pick(g,lim));used+=N[0]
        if m not in g['legal_moves']:m=g['legal_moves'][0]
        g=P('/move',{'game':g['game'],'move':m})
    else:g=P('/game',{})
