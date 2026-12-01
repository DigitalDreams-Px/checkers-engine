import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL")
F="abcdefgh"
R=[i//4 for i in range(32)]
L=[(i%4)*2+(i//4)%2 for i in range(32)]
D=((1,-1),(1,1),(-1,-1),(-1,1))
ST=[[-1]*4 for _ in range(32)]
JU=[[-1]*4 for _ in range(32)]
for q in range(32):
 r,f=R[q],L[q]
 for d in range(4):
  a,b=r+D[d][0],f+D[d][1]
  if 0<=a<8 and 0<=b<8:ST[q][d]=a*4+(b//2 if a%2==0 else (b-1)//2)
  a,b=r+2*D[d][0],f+2*D[d][1]
  if 0<=a<8 and 0<=b<8:JU[q][d]=a*4+(b//2 if a%2==0 else (b-1)//2)
M=100000
B=14000
N=[0]
T={}
H={}
class A(Exception):pass
def Q(n):
 f=ord(n[0])-97;r=ord(n[1])-49
 return r*4+(f//2 if r%2==0 else (f-1)//2)
def W(s):return F[L[s]]+str(R[s]+1)
def P(p):
 f=p.split();b=[0]*32
 for i,c in enumerate(f[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 return b,1 if f[1]=="b" else -1
def K(p,s):return (p==1 and R[s]==7) or (p==-1 and R[s]==0)
def C(b,s):
 o=[]
 def d(z,x,p,a):
  f=0
  for k in ((0,1,2,3) if abs(p)==2 else ((0,1) if p>0 else (2,3))):
   m=ST[x][k];l=JU[x][k]
   if m<0 or l<0 or z[l] or not z[m] or z[m]*s>0:continue
   f=1
   c=list(z);c[m]=0;c[x]=0
   if K(p,l):c[l]=2 if p>0 else -2;o.append(a+(l,))
   else:
    c[l]=p
    if not d(c,l,p,a+(l,)):o.append(a+(l,))
  return f
 for x in range(32):
  if b[x]*s>0:d(b,x,b[x],(x,))
 return o
def G(b,s):
 c=C(b,s)
 if c:return c
 o=[]
 for x in range(32):
  p=b[x]
  if p*s<=0:continue
  for k in ((0,1,2,3) if abs(p)==2 else ((0,1) if p>0 else (2,3))):
   l=ST[x][k]
   if l>=0 and not b[l]:o.append((x,l))
 return o
def Y(b,m):
 c=list(b);p=c[m[0]];c[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(R[z]-R[a])==2:
   r=(R[a]+R[z])//2;f=(L[a]+L[z])//2;c[r*4+(f//2 if r%2==0 else (f-1)//2)]=0
 l=m[-1];c[l]=(2 if p>0 else -2) if K(p,l) else p
 return c
def E(b):
 s=0;n=0
 for q,p in enumerate(b):
  if not p:continue
  n+=1;r,f=R[q],L[q]
  if p==1:v=100+5*r+(8 if r==0 else 0)
  elif p==-1:v=-(100+5*(7-r)+(8 if r==7 else 0))
  else:v=(175+2*(3-abs(2*f-7)//2))*(1 if p>0 else -1)
  s+=v
 return s+s*(24-n)//32
def O(v,t):
 def k(m):
  c=len(m)-1 if len(m)>1 and abs(R[m[1]]-R[m[0]])==2 else 0
  return (0 if m==t else 1,-c,-(1 if K(1,m[-1]) or K(-1,m[-1]) else 0),-H.get((m[0],m[-1]),0))
 return sorted(v,key=k)
def S(b,s,d,a,e,p):
 N[0]+=1
 if N[0]>B:raise A
 y=(bytes([x+2 for x in b]),s)
 z=T.get(y);t=None
 if z and z[0]>=d:
  t=z[3]
  if z[1]==0:return z[2]
  if z[1]==1 and z[2]>=e:return z[2]
  if z[1]==2 and z[2]<=a:return z[2]
 if d<=0:return V(b,s,a,e,6)
 v=G(b,s)
 if not v:return -M+p
 v=O(v,t)
 w=-M;m0=v[0];x=a
 for m in v:
  r=-S(Y(b,m),-s,d-1,-e,-x,p+1)
  if r>w:w=r;m0=m
  if r>x:x=r
  if x>=e:break
 f=2 if w<=a else 1 if w>=e else 0
 if len(T)<200000:T[y]=(d,f,w,m0)
 if w>=e:H[(m0[0],m0[-1])]=H.get((m0[0],m0[-1]),0)+d*d
 return w
def V(b,s,a,e,q):
 N[0]+=1
 if N[0]>B:raise A
 t=s*E(b)
 if t>=e:return e
 if t>a:a=t
 if q<=0:return a
 c=C(b,s)
 if not c:return a
 for m in O(c,None):
  r=-V(Y(b,m),-s,-e,-a,q-1)
  if r>a:a=r
  if a>=e:break
 return a
def X(b,s,l):
 v=[tuple(Q(m[i:i+2]) for i in range(0,len(m),2)) for m in l]
 if len(v)==1:return l[0]
 best=v[0];T.clear();H.clear();N[0]=0
 for d in range(1,17):
  try:
   o=O(v,best);cb=o[0];cv=-M;x=-M
   for m in o:
    r=-S(Y(b,m),-s,d-1,-M,-x,1)
    if r>cv:cv,cb=r,m
    if r>x:x=r
   best=cb
  except A:break
 return "".join(W(q) for q in best)
def Z(p,y):
 q=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except e.HTTPError as x:sys.exit(f"{p}: HTTP {x.code}")
def main():
 if not U:sys.exit("MAKEFUN_ENV_URL is not set")
 while 1:
  g=Z("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,s=P(g["position"])
   g=Z("/move",{"game":g["game"],"move":X(b,s,g["legal_moves"])})
  print("game",g["game"],g["outcome"],g["reason"],file=sys.stderr)
 print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
if __name__=="__main__":main()
