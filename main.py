import json,os,urllib.request as R
U=os.getenv("MAKEFUN_ENV_URL")
def P(p,b={}):
 q=R.Request(U+p,json.dumps(b).encode())
 try:return json.load(R.urlopen(q))
 except:return {}
J=range(32);RF=[(i//4,(i%4)*2+(i//4&1))for i in J];D=[(1,-1),(1,1),(-1,-1),(-1,1)]
def nb(s,a,b):
 r,f=RF[s];r+=a;f+=b;return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 else -1
ST=[[nb(s,a,b)for a,b in D]for s in J]
V=[[0]*32 for _ in[0]*5]
for s in J:
 r,f=RF[s];m=[0,0,2,4,7,11,16,0][r]+3*(2<=r<=5 and 2<=f<=5)-(f%7==0)+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0);k=3*(min(f,7-f)+min(r,7-r))-6
 u=100+m;w=175+k;t=31-s;V[3][s]=u;V[4][s]=w;V[1][t]=u;V[0][t]=w
B=[0]*32;N=[0];L=15e3;T={};K=[[0,0]for _ in[0]*256];C=[175,100,0,100,175];W=[];G=10**5
AB=Exception
def cr(o,w):return (o==1 and RF[w][0]==7)or(o==-1 and RF[w][0]==0)
def pf(o):
 global S,Q
 f=o.split()
 S=1 if f[1]=='b' else -1;Q=int(f[2])
 for i,z in enumerate(f[0]):B[i]=[0,1,2,-1,-2][".bBwW".find(z)]
def dm(q):
 global S,Q
 p,w=q;f=p[0];t=p[-1];o=B[f];d=[(z,B[z])for z in w];n=Q
 B[f]=0
 for z,k in d:B[z]=0
 r=cr(o,t);u=(2 if o>0 else -2) if r else o
 B[t]=u
 Q=0 if w else Q+1;S=-S;W.append((o,d,r,n))
def um(y):
 global S,Q
 p,z=y;o,d,r,n=W.pop();f=p[0];t=p[-1];u=B[t]
 B[t]=0
 for k,q in d:B[k]=q
 B[f]=o
 Q=n;S=-S
def cf(s,o,p,z,a):
 e=B;h=ST;n=False
 for i in (range(4) if o*o>1 else (0,1) if o==1 else (2,3)):
  t2=h[s][i];l=-1 if t2<0 else h[t2][i]
  if l<0 or e[l]:continue
  k=h[s][i];q=e[k]
  if not q or (q>0)==(o>0):continue
  n=True;e[k]=0;p.append(l);z.append(k)
  if cr(o,l):a.append((tuple(p),tuple(z)))
  else:cf(l,o,p,z,a)
  p.pop();z.pop();e[k]=q
 if not n and z:a.append((tuple(p),tuple(z)))
def gn():
 e=B;h=ST;a=[]
 for s in J:
  o=e[s]
  if o and (o>0)==(S>0):e[s]=0;cf(s,o,[s],[],a);e[s]=o
 if a:return a
 b=[]
 for s in J:
  o=e[s]
  if not o or (o>0)!=(S>0):continue
  for d in (range(4) if o*o>1 else (0,1) if o==1 else (2,3)):
   t=h[s][d]
   if t>=0 and not e[t]:b.append(((s,t),()))
 return b
def ev():
 s=w=n=0
 for i,p in enumerate(B):
  if p:s+=V[p+2][i] if p>0 else -V[p+2][i];w+=C[p+2]*(1 if p>0 else -1);n+=1
 return (s+w*(24-n)//96)*(1 if S>0 else -1)
def od(x,t,y):
 def k(q):
  p,z=q
  if q==t:return G
  if z:return G//2+sum(175 if B[j]>1 or B[j]<-1 else 100 for j in z)
  w=p[-1];o=B[p[0]]
  if cr(o,w):return 40000
  if q in K[y]:return 30000+(K[y][0]==q)
  return 0
 x.sort(key=k,reverse=True);return x
def qs(a,b,y):
 N[0]+=1
 if N[0]>L:raise AB()
 if Q>=40:return 0
 x=gn()
 if not x:return -G+y
 s=ev()
 if s>=b:return b
 if s>a:a=s
 x=[q for q in x if q[1]]
 if not x:return a
 for q in od(x,0,y):
  dm(q);s=-qs(-b,-a,y+1);um(q)
  if s>=b:return b
  if s>a:a=s
 return a
def sr(d,a,b,y):
 N[0]+=1
 if N[0]>L:raise AB()
 if Q>=40:return 0
 if d<=0:return qs(a,b,y)
 x=gn()
 if not x:return -G+y
 k=(tuple(B),Q,S);w=T.get(k);t=None
 if w and w[0]>=d:
  s=w[1];f=w[2]
  if f==0:return s
  if f==1 and s>=b:return s
  if f==2 and s<=a:return s
  t=w[3]
 x=od(x,t,y);a0=a;g=-G-1;h=x[0]
 for i,q in enumerate(x):
  dm(q);r=1 if i>=3 and d>=3 and not q[1] else 0
  if i:
   s=-sr(d-1-r,-a-1,-a,y+1)
   if s<=a:um(q);continue
   s=-sr(d-1,-b,-a,y+1)
  else:s=-sr(d-1,-b,-a,y+1)
  um(q)
  if s>g:g=s;h=q
  if s>=b:
   if not q[1]:
    if K[y][0]!=q:K[y][1]=K[y][0];K[y][0]=q
   break
  if s>a:a=s
 else:
  if abs(g)<G-1000:T[k]=(d,g,2 if g<=a0 else 0,h)
  return g
 if abs(g)<G-1000:T[k]=(d,g,1,h)
 return g
def rt(l):
 def pm(n):
  q=[n[i:i+2]for i in range(0,len(n),2)];z=[]
  for s in q:
   f=ord(s[0])-97;r=int(s[1])-1;z.append(r*4+(f-(r&1))//2)
  c=[]
  for a,b in zip(z,z[1:]):
   x,y=RF[a];u,v2=RF[b]
   if abs(u-x)==2:c.append(ST[a][(u<x)*2+(v2>y)])
  return (tuple(z),tuple(c))
 r=[pm(n)for n in l]
 if len(r)==1:return l[0]
 b=l[0];N[0]=0
 for d in range(2,12):
  try:
   o=None;n=-G-1
   for n2,q in zip(l,r):
    dm(q);w=-sr(d-1,-G-1,G+1,1);um(q)
    if w>n:n=w;o=n2
   b=o
   if n>G-200:break
  except AB:break
 return b
g=P("/game")
while g["status"]!="done":
 while g["status"]=="your_move":
  pf(g["position"]);g=P("/move",{"game":g["game"],"move":rt(g["legal_moves"])})
 g=P("/game")
