import json,os,sys,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
def P(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 with u.urlopen(r) as x:return json.load(x)
R=[i//4 for i in range(32)]
F=[i%4*2+R[i]%2 for i in range(32)]
Q=[chr(97+F[i])+str(R[i]+1) for i in range(32)]
D=[(1,-1),(1,1),(-1,-1),(-1,1)]
def nb(i,dr,df):
 r=R[i]+dr;f=F[i]+df
 return r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 and f%2==r%2 else -1
S=[[nb(i,dr,df) for dr,df in D] for i in range(32)]
J=[]
for i in range(32):
 t=[]
 for dr,df in D:
  m=nb(i,dr,df);l=nb(m,dr,df) if m>=0 else -1
  t.append((m,l))
 J.append(t)
N=[0];L=35000;T={}
class A(Exception):pass
def cp(b,s,z,p,c,M):
 e=0
 for d in((0,1,2,3) if b[s] in(2,4) else(0,1) if z==0 else(2,3)):
  m,l=J[s][d]
  if l>=0 and not b[l] and b[m] and(b[m]-1)//2!=z:
   e=1;q=b[m];v=b[s];b[m]=0;b[s]=0;b[l]=v
   if v in(1,3) and R[l]==(7 if z==0 else 0):M.append((p+(l,),c+(m,)))
   else:cp(b,l,z,p+(l,),c+(m,),M)
   b[l]=0;b[m]=q;b[s]=v
 if not e and c:M.append((p,c))
def gn(b,z):
 C=[];P=[]
 for s in range(32):
  p=b[s]
  if p and(p-1)//2==z:
   for d in((0,1,2,3) if p in(2,4) else(0,1) if z==0 else(2,3)):
    m,l=J[s][d]
    if l>=0 and not b[l] and b[m] and(b[m]-1)//2!=z:P.append(s);break
 if P:
  for s in P:cp(b,s,z,(s,),(),C)
  return C
 M=[]
 for s in range(32):
  p=b[s]
  if p and(p-1)//2==z:
   for d in((0,1,2,3) if p in(2,4) else(0,1) if z==0 else(2,3)):
    l=S[s][d]
    if l>=0 and not b[l]:M.append(((s,l),()))
 return M
def ap(b,m,z):
 s=m[0][0];e=m[0][-1];v=b[s];b[s]=0
 for x in m[1]:b[x]=0
 b[e]=v+1 if v in(1,3) and R[e]==(7 if z==0 else 0) else v
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p==1:s+=103+6*R[i]+(8 if R[i]==0 else 0)-(3 if F[i] in(0,7) else 0)
   elif p==2:s+=200+9-abs(F[i]-3)-abs(R[i]-3)
   elif p==3:s-=103+6*(7-R[i])+(8 if R[i]==7 else 0)-(3 if F[i] in(0,7) else 0)
   else:s-=200+9-abs(F[i]-3)-abs(R[i]-3)
 if n<13:s+=s*(13-n)//12
 return s
def qs(b,z,a,be,y,n):
 N[0]+=1
 if N[0]>L:raise A
 if n>=40:return 0
 v=ev(b)
 if z:v=-v
 if v>=be:return be
 if v>a:a=v
 M=gn(b,z)
 if not M:return -10000+y
 for m in M:
  if not m[1]:continue
  c=b[:];ap(c,m,z)
  v=-qs(c,1-z,-be,-a,y+1,0)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,z,d,a,be,y,n):
 N[0]+=1
 if N[0]>L:raise A
 if n>=40:return 0
 M=gn(b,z)
 if not M:return -10000+y
 if d<=0:return qs(b,z,a,be,y,n)
 k=bytes(b)+bytes([z]);e=T.get(k);A0=a;B0=be
 if e and e[3]>=d and abs(e[1])<9000:
  if e[0]==0:return e[1]
  if e[0]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 M.sort(key=lambda m:-len(m[1]))
 if e and e[2] in M:M.remove(e[2]);M.insert(0,e[2])
 o=-10**9;B=None
 for m in M:
  c=b[:];ap(c,m,z)
  v=-sr(c,1-z,d-1,-be,-a,y+1,0 if m[1] else n+1)
  if v>o:o=v;B=m
  if v>a:a=v
  if a>=be:break
 if abs(o)<9000:T[k]=(0 if A0<o<B0 else 1 if o>=B0 else 2,o,B,d)
 return o
def ch(b,z,nc):
 M=gn(b,z)
 if len(M)==1:return ''.join(Q[i] for i in M[0][0])
 if len(T)>150000:T.clear()
 M.sort(key=lambda m:-len(m[1]));bm=M[0];N[0]=0
 for D in range(1,12):
  try:
   a=-10**9;bb=None
   for m in M:
    c=b[:];ap(c,m,z)
    v=-sr(c,1-z,D-1,-10**9,-a,1,0 if m[1] else nc+1)
    if v>a:a=v;bb=m
   bm=bb;M.remove(bb);M.insert(0,bb)
  except A:break
 return ''.join(Q[i] for i in bm[0])
MP={'.':0,'b':1,'B':2,'w':3,'W':4}
while 1:
 g=P('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  f=g['position'].split();b=[MP[c] for c in f[0]];z=0 if f[1]=='b' else 1
  mv=ch(b,z,int(f[2]))
  if mv not in g['legal_moves']:
   print('MISMATCH',g['position'],g['legal_moves'],mv,file=sys.stderr);mv=g['legal_moves'][0]
  g=P('/move',{'game':g['game'],'move':mv})
 print('game',g['game'],g.get('outcome'),g.get('reason'),file=sys.stderr)
