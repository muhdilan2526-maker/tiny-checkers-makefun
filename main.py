import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def p(a,b):
 q=u.Request(E+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as r:return json.load(r)
N=[]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;w=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x=r+a;y=f+b;w.append((x*4+y//2 if 0<=x<8 and 0<=y<8 else -1,(r+2*a)*4+(f+2*b)//2 if 0<=r+2*a<8 and 0<=f+2*b<8 else -1))
 N.append(w)
def J(b,s,v,t,h,c):
 o=[]
 for d in range(4) if abs(v)==2 else (0,1) if t==1 else (2,3):
  m,j=N[s][d]
  if j>=0 and b[j]==0 and b[m]*t<0:
   q=b[m];b[m]=0;b[s]=0;b[j]=v;r=j//4
   if abs(v)==1 and ((t==1 and r==7) or (t==-1 and r==0)):o.append((h+(j,),c+(m,)))
   else:
    z=J(b,j,v,t,h+(j,),c+(m,));o+=z if z else [(h+(j,),c+(m,))]
   b[m]=q;b[s]=v;b[j]=0
 return o
def C(b,t):
 c=[]
 for s,v in enumerate(b):
  if v*t>0:c+=J(b,s,v,t,(s,),())
 return c
def G(b,t):
 c=C(b,t)
 if c:return c
 m=[]
 for s,v in enumerate(b):
  if v*t>0:
   for d in range(4) if abs(v)==2 else (0,1) if t==1 else (2,3):
    x=N[s][d][0]
    if x>=0 and b[x]==0:m.append(((s,x),()))
 return m
M=(106, 110, 112, 108, 107, 111, 109, 105, 110, 114, 116, 112, 117, 121, 119, 115, 120, 124, 126, 122, 127, 131, 129, 125, 130, 134, 136, 132, 137, 141, 139, 135)
W=(170, 176, 179, 173, 173, 179, 176, 170, 170, 176, 179, 173, 173, 179, 176, 170, 170, 176, 179, 173, 173, 179, 176, 170, 170, 176, 179, 173, 173, 179, 176, 170)
def V(b,t):
 s=0
 for i,v in enumerate(b):
  if v==1:s+=M[i]
  elif v==2:s+=W[i]
  elif v==-1:s-=M[31-i]
  elif v==-2:s-=W[31-i]
 return s*t
D=[0];L=40000;T={};K={}
class X(Exception):pass
def Q(b,t,a,z,q):
 D[0]+=1
 if D[0]>L:raise X
 if q>=40:return 0
 s=V(b,t)
 if s>=z:return s
 if s>a:a=s
 for m in C(b,t):
  o=A(b,m);w=-Q(b,-t,-z,-a,0);R(b,m,o)
  if w>a:a=w
  if a>=z:break
 return a
def A(b,m):
 o=b[m[0][0]];b[m[0][0]]=0;v=[]
 for c in m[1]:v.append(b[c]);b[c]=0
 x=m[0][-1];w=o;r=x//4
 if abs(o)==1 and ((o>0 and r==7) or (o<0 and r==0)):w=2 if o>0 else -2
 b[x]=w;return(o,tuple(v))
def R(b,m,o):
 x=m[0][-1];b[x]=0;b[m[0][0]]=o[0]
 for c,v in zip(m[1],o[1]):b[c]=v
def S(b,t,d,a,z,y,q):
 D[0]+=1
 if D[0]>L:raise X
 if q>=40:return 0
 if d==0:return Q(b,t,a,z,q)
 k=(tuple(b),t,d);e=T.get(k)
 if e is not None:return e
 m=G(b,t)
 if not m:return -9999+y
 m.sort(key=lambda m:(-len(m[1]),m[0][-1]//4 not in(0,7),K.get(y)!=m))
 v=-10**9;f=False
 for n in m:
  o=A(b,n);w=-S(b,-t,d-1,-z,-a,y+1,0 if n[1] else q+1);R(b,n,o)
  if w>v:v=w
  if v>a:a=v
  if a>=z:K[y]=n;f=True;break
 if not f:T[k]=v
 return v
def F(i):
 r=i//4;return "abcdefgh"[(i%4)*2+r%2]+str(r+1)
def H(b,t,q=0):
 m=G(b,t)
 if len(m)==1:return "".join(F(i) for i in m[0][0])
 m.sort(key=lambda m:(-len(m[1]),m[0][-1]//4 not in(0,7),K.get(0)!=m))
 w=m[0];D[0]=0;T.clear()
 for d in(4,6,8,10,12):
  try:
   a=-10**9;c=w
   for n in m:
    o=A(b,n);s=-S(b,-t,d-1,-10**9,-a,1,0 if n[1] else q+1);R(b,n,o)
    if s>a:a=s;c=n
   w=c
  except X:break
 return "".join(F(i) for i in w[0])
def Y(o):
 f=o.split();M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
 return[ M[c] for c in f[0]],1 if f[1]=='b' else -1,int(f[2])
while True:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,t,q=Y(g["position"]);g=p("/move",{"game":g["game"],"move":H(b,t,q)})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
