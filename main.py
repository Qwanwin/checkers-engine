import json,os,urllib.request as U
R=[(r,c)for r in range(8)for c in range(8)if r+c&1<1]
I={x:i for i,x in enumerate(R)}
S=[chr(97+c)+str(r+1)for r,c in R]
A=[[I.get((r+k*a,c+k*e),-1)for a,e in((-1,-1),(-1,1),(1,-1),(1,1))]for k in(1,2)for r,c in R]
L=12000
G=lambda p,s:[d for d in range(4)if p<'a'or(d>1)==(s=='b')]
def Q(b,i,j,p,s,m=-1):
 n=list(b);n[i]='.';
 if m>=0:n[m]='.'
 k=R[j][0]==7*(s=='b');n[j]=p.upper()if k else p
 return''.join(n),k
def C(b,i,s):
 o=[];p=b[i]
 for d in G(p,s):
  m,j=A[i][d],A[32+i][d]
  if m>=0<=j and b[m].lower()not in'.'+s and b[j]=='.':
   n,k=Q(b,i,j,p,s,m);o+=[([i]+x,y)for x,y in([]if k else C(n,j,s))]or[([i,j],n)]
 return o
def moves(b,s):
 c=[(''.join(S[x]for x in p),n)for i in range(32)if b[i].lower()==s for p,n in C(b,i,s)]
 return c or[(S[i]+S[t],Q(b,i,t,b[i],s)[0])for i in range(32)if b[i].lower()==s for d in G(b[i],s)if(t:=A[i][d])>=0 and b[t]=='.']
E=lambda b,s:sum((100+45*(p<'a')+(r if p=='b'else 7-r)*4+4-2*abs(c-3)+(i*131+H)%7-3)*(1-2*(p.lower()!=s))for i,p in enumerate(b)if'.'!=p for r,c in[R[i]])
def N(b,s,d,a,z):
 global n;n+=1;m=moves(b,s)
 if not m:return-1e5,None
 if d<1 or n>=L:return E(b,s),None
 v=-1e9;w=m[0][0]
 for x,y in m:
  t=-N(y,'bw'[s=='b'],d-1,-z,-a)[0]
  if t>v:v,w=t,x
  a=max(a,v)
  if a>=z or n>=L:break
 return v,w
def pick(t):
 global n,H
 p=t["position"].split();b=p[0];s=(t.get("colour")or p[1])[0].lower()
 m=moves(b,s);l=set(t.get("legal_moves")or[x for x,_ in m]);m=[x for x in m if x[0]in l]or m
 if len(m)<2:return m[0][0]
 H=sum((k+1)*ord(c)for k,c in enumerate(os.environ.get("MAKEFUN_TRIAL_SEED","0")))&65535;w=m[0][0]
 for d in range(1,5):
  n=0;x=N(b,s,d,-1e9,1e9)[1]
  if x in l:w=x
  if n>=L:break
 return w
def q(u,b):
 with U.urlopen(U.Request(u,json.dumps(b).encode(),{"Content-Type":"application/json"},method="POST"),timeout=9)as r:return json.load(r)
def main():
 u=os.environ.get("MAKEFUN_ENV_URL","").rstrip("/")
 if not u:return
 while 1:
  t=q(u+"/game",{})
  if t.get("status")=="done":break
  g=t.get("game")
  while t.get("status")=="your_move":t=q(u+"/move",{"game":g,"move":pick(t)})
if __name__=="__main__":main()
