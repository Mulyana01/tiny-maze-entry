import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0];t=open(i+'/'+f).read().split();r='';p=1
for _ in[0]*int(t[0]):
 R,C=int(t[p]),int(t[p+1]);g='#'.join(t[p+2:p+2+R]);p+=2+R;W=C+1
 s=g.index('S');e=g.index('E');d={s:0};q=[s]
 for x in q:
  for y in(x-1,x+1,x-W,x+W):
   if y not in d and 0<=y<len(g)and g[y]!='#':d[y]=d[x]+1;q+=y,
 r+=f"{d.get(e,-1)}\n"
open(o+'/'+f[:-3]+'.out','w').write(r)
