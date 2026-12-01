import json,os,sys,urllib.request as R,urllib.error as E
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh";DR=(1,1,-1,-1);DF=(-1,1,-1,1);ST=[-1]*128;JU=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)<<1|(q>>2&1)
 for d in range(4):
  a,b=r+DR[d],f+DF[d]
  if 0<=a<8 and 0<=b<8:ST[q*4+d]=a*4+(b>>1)
  a,b=a+DR[d],b+DF[d]
  if 0<=a<8 and 0<=b<8:JU[q*4+d]=a*4+(b>>1)
def nm(q):return F[(q&3)<<1|(q>>2&1)]+str((q>>2)+1)
MP={".":0,"b":1,"B":2,"w":5,"W":6}
PB=[];PW=[];PK=[]
for q in range(32):
 r=q>>2;f=(q&3)<<1|(q>>2&1);c=6-abs(f*2-7)
 PB.append(r*7+c+(4 if r==0 else 6 if r==6 else 0));PW.append((7-r)*7+c+(4 if r==7 else 6 if r==1 else 0));PK.append(c*2)
TT={};N=[0];BUD=12000
def gen(bd,sd):
 caps=[];steps=[]
 for q,p in enumerate(bd):
  if not p or (p>>2)!=sd:continue
  ds=range(4) if p&3==2 else ((0,1) if sd==0 else (2,3));hj=False
  for d in ds:
   s=ST[q*4+d];j=JU[q*4+d]
   if s>=0 and not bd[s]:steps.append((q,s))
   if s>=0 and j>=0 and bd[s] and (bd[s]>>2)!=sd and not bd[j]:hj=True
  if hj:
   st=[(list(bd),q,[q])]
   while st:
    bb,cur,pa=st.pop();pc=bb[cur];dd=range(4) if pc&3==2 else ((0,1) if sd==0 else (2,3));ex=False
    for d in dd:
     m=ST[cur*4+d];t=JU[cur*4+d]
     if m>=0 and t>=0 and bb[m] and (bb[m]>>2)!=sd and not bb[t]:
      ex=True;nb=bb[:];nb[cur]=0;nb[m]=0;cr=pc&3==1 and ((sd==0 and t>=28) or (sd==1 and t<4));nb[t]=pc+1 if cr else pc;np=pa+[t]
      if cr:caps.append((tuple(np),tuple(nb),1))
      else:st.append((nb,t,np))
    if not ex and len(pa)>1:caps.append((tuple(pa),tuple(bb),1))
 if caps:return caps
 out=[]
 for a,z in steps:
  nb=list(bd);pc=nb[a];nb[a]=0;cr=pc&3==1 and ((sd==0 and z>=28) or (sd==1 and z<4));nb[z]=pc+1 if cr else pc;out.append(((a,z),tuple(nb),0))
 return out
def ev(bd,sd):
 s=0
 for q,p in enumerate(bd):
  if p==1:s+=100+PB[q]
  elif p==2:s+=300+PK[q]
  elif p==5:s-=100+PW[q]
  elif p==6:s-=300+PK[q]
 return s if sd==0 else -s
def od(ms,bd):
 return sorted(ms,key=lambda m:-(m[2]*20+len(m[0])*5+(5 if bd[m[0][0]]&3==1 and (m[0][-1]>=28 or m[0][-1]<4) else 0)))
def ab(bd,sd,dp,al,be,nc):
 N[0]+=1
 if N[0]>BUD:raise TimeoutError
 if nc>=40:return 0
 k=(bd,sd);e=TT.get(k)
 if e and e[0]>=dp:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>al:al=e[1]
  if e[2]==2 and e[1]<be:be=e[1]
  if al>=be:return e[1]
 ms=gen(bd,sd)
 if not ms:return -100000-dp
 if dp<=0:
  if not ms[0][2]:return ev(bd,sd)
  be2=-10**9
  for p,nb,c in od(ms,bd):
   v=-ab(nb,1-sd,dp-1,-be,-al,0)
   if v>be2:be2=v
   if v>al:al=v
   if al>=be:break
  return be2
 bs=-10**9;fl=2
 for p,nb,c in od(ms,bd):
  v=-ab(nb,1-sd,dp-1,-be,-al,0 if c else nc+1)
  if v>bs:bs=v
  if v>al:al=v;fl=0
  if al>=be:fl=1;break
 TT[k]=(dp,bs,fl);return bs
def choose(pos,legal):
 if len(legal)==1:return legal[0]
 a=pos.split();bd=tuple(MP[x] for x in a[0]);sd=0 if a[1]=="b" else 1;nc=int(a[2]) if len(a)>2 else 0
 mp={}
 for p,nb,c in gen(bd,sd):mp["".join(nm(x) for x in p)]=(nb,c)
 cand=[m for m in legal if m in mp]
 if not cand:return legal[0]
 if len(cand)==1:return cand[0]
 TT.clear();bm=cand[0]
 for dp in range(1,13):
  N[0]=0;cur=None;cv=-10**9
  try:
   for m in cand:
    nb,c=mp[m];v=-ab(nb,1-sd,dp-1,-10**9,10**9,0 if c else nc+1)
    if v>cv:cv=v;cur=m
   bm=cur;cand=[bm]+[m for m in cand if m!=bm]
   if cv>90000:break
  except TimeoutError:break
 return bm
def post(p,b):
 r=R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(r) as x:return json.load(x)
 except E.HTTPError as e:return {"status":"error","code":e.code}
while 1:
 g=post("/game",{})
 if g.get("status")=="done":break
 if g.get("status")=="error":sys.exit(2)
 tr=set()
 while g.get("status")=="your_move":
  mv=choose(g["position"],g["legal_moves"])
  if mv in tr:
   rs=[m for m in g["legal_moves"] if m not in tr];mv=rs[0] if rs else mv
  tr.add(mv);h=post("/move",{"game":g["game"],"move":mv})
  if h.get("status")=="error":
   if len(tr)>=len(g["legal_moves"]):g=post("/resign",{"game":g["game"]});break
   continue
  g=h;tr=set()
 print(g.get("outcome"),file=sys.stderr)
print("done",file=sys.stderr)
