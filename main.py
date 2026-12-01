import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
N=[chr(97+(i%4)*2+(i//4&1))+str(i//4+1) for i in range(32)]
D=((1,1),(1,-1),(-1,1),(-1,-1))
def E(i,a,b):
 r=i//4;f=(i%4)*2+(r&1);x=r+a;y=f+b
 return x*4+(y-(x&1))//2 if 0<=x<8 and 0<=y<8 else -1
A=[100+4*(i//4)+(2 if 2<=(i%4)*2+(i//4&1)<6 else 0)+(3 if i<4 else 0) for i in range(32)]
K=[175+(2 if 2<=(i%4)*2+(i//4&1)<6 and 8<=i<24 else 0) for i in range(32)]
R=A[::-1];W=K[::-1]
def V(b,t):
 s=0
 while b:
  l=b&-b;s+=t[l.bit_length()-1];b^=l
 return s
def ev(a,b,c,d):return V(a,A)+V(b,K)-V(c,R)-V(d,W)
def jp(a,b,c,d,w,s,k,o,e,p,q,u):
 f=0
 for r,g in D:
  if not k and r!=1-2*w:continue
  t=E(s,2*r,2*g);j=E(s,r,g)
  if t<0 or o>>t&1 or not e>>j&1:continue
  f=1;A,B,C,F=a,b,c,d
  if k:B=B^1<<s|1<<t
  else:A=A^1<<s|1<<t
  if c>>j&1:C^=1<<j
  else:F^=1<<j
  if not k and t//4==7-7*w:
   A^=1<<t;B|=1<<t;u.append((p+(t,),q+(j,)))
  elif not jp(A,B,C,F,w,t,k,o^1<<s^1<<t^1<<j,e^1<<j,p+(t,),q+(j,),u):u.append((p+(t,),q+(j,)))
 return f
def gn(a,b,c,d,s,z=0):
 o=a|b|c|d;e=c|d;u=[]
 for k,x in enumerate((a,b)):
  while x:
   l=x&-x;i=l.bit_length()-1;jp(a,b,c,d,s,i,k,o,e,(i,),(),u);x^=l
 if u:return u
 if z:return u if qm(a,b,s,o) else None
 return qm(a,b,s,o)
def qm(a,b,s,o):
 v=[]
 for x,k in((a,0),(b,1)):
  while x:
   l=x&-x;i=l.bit_length()-1
   for r,f in D:
    if not k and r!=1-2*s:continue
    t=E(i,r,f)
    if t>=0 and not o>>t&1:v.append(((i,t),()))
   x^=l
 return v
def ap(a,b,c,d,s,v):
 p,q=v;f,l=p[0],p[-1]
 k=b>>f&1
 if k:b=b^1<<f|1<<l
 else:
  a=a^1<<f|1<<l
  if l//4==7-7*s:a^=1<<l;b|=1<<l
 for j in q:
  if c>>j&1:c^=1<<j
  else:d^=1<<j
 return a,b,c,d
M=100000;G=30000;H=14;Y={};n=0;Z=[0]
class X(Exception):pass
def sc(a,b,c,d,s,e,f,g,h,y):
 global n
 n+=1
 if n>G:raise X
 if y>39:return 0
 if e==0:return qs(a,b,c,d,s,f,g,h,0)
 k=(a,b,c,d,s);t=Y.get(k)
 if t and t[0]>=e and(t[2]==0 or t[2]==1 and t[1]>=g or t[2]==2 and t[1]<=f):return t[1]
 w=gn(a,b,c,d,s)
 if not w:return -M+h
 w.sort(key=lambda v:-len(v[1]))
 if t and t[3] in w:w.remove(t[3]);w.insert(0,t[3])
 B=-M;V=w[0];o=f
 for v in w:
  r=ap(a,b,c,d,s,v)
  x=-sc(r[2],r[3],r[0],r[1],1-s,e-1,-g,-o,h+1,0 if v[1] else y+1)
  if x>B:B=x;V=v
  if B>o:o=B
  if o>=g:break
 if h==0:Z[0]=V
 Y[k]=(e,B,2 if B<=f else 1 if B>=g else 0,V)
 return B
def qs(a,b,c,d,s,f,g,h,q):
 global n
 n+=1
 if n>G:raise X
 t=ev(a,b,c,d)if s==0 else-ev(c,d,a,b)
 if t>=g:return t
 o=max(f,t)
 if q>20:return o
 w=gn(a,b,c,d,s,1)
 if w is None:return -M+h
 if not w:return o
 w.sort(key=lambda v:-len(v[1]))
 for v in w:
  r=ap(a,b,c,d,s,v)
  x=-qs(r[2],r[3],r[0],r[1],1-s,-g,-o,h+1,q+1)
  if x>o:o=x
  if o>=g:break
 return o
def rt(a,b,c,d,s,w,y):
 global n
 if len(w)==1:return w[0]
 Z[0]=w[0];n=0
 try:
  for e in range(1,H+1):sc(a,b,c,d,s,e,-M,M,0,y)
 except X:pass
 return Z[0]
def ps(p):
 q=p.split();z=[0]*4
 for i,h in enumerate(q[0]):
  j="bBwW".find(h)
  if j>=0:z[j]|=1<<i
 s=q[1]=='w'
 if s:z=z[2:]+z[:2]
 return(*z,1 if s else 0,int(q[2]))
def pt(p,y):
 r=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 return json.load(u.urlopen(r))
def ch(p,l):
 a,b,c,d,s,y=ps(p)
 w=gn(a,b,c,d,s)
 if {''.join(N[i] for i in v[0]) for v in w}!=set(l):return max(l,key=len)
 return ''.join(N[i] for i in rt(a,b,c,d,s,w,y)[0])
while 1:
 g=pt("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=pt("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
