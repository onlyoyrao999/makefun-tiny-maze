from glob import*
p=glob('/input/*')[0];t=open(p).read().split();o='';i=1
while t[i:]:
 R,C=map(int,t[i:i+2]);i+=2;s='#'.join(t[i:i+R]);i+=R;d=[-1]*-~R*-~C;q=[s.find('S')];d[q[0]]=0
 for x in q:
  for y in x-1,x+1,x+~C,x-~C:
   if d[y]<0<=y<len(s)and s[y]!='#':d[y]=d[x]+1;q+=y,
 o+=str(d[s.find('E')])+'\n'
open('/output/'+p[7:-3]+'.out','w').write(o)
