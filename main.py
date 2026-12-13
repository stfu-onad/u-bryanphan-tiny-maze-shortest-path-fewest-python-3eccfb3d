import os,glob
g=os.environ.get;p=glob.glob(g('MAKEFUN_INPUT_DIR','/input')+'/*')[0];o=[]
l=iter(open(p).read().split()[1:])
for r in l:
 c=int(next(l))+1;s='#'+'#'.join(next(l)for _ in' '*int(r))+'#'*c
 q=[s.find('S')];v={q[0]:0}
 for x in q:
  for j in x-1,x+1,x-c,x+c:
   if s[j]!='#'and j not in v:v[j]=v[x]+1;q+=j,
 o+=str(v.get(s.find('E'),-1)),
open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+p.split('/')[-1][:-3]+'.out','w').write('\n'.join(o))
