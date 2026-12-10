import os,sys
from bisect import*
if'--check'in sys.argv:
 d=[]
 for x in 10,9,2,5,3,7:
  j=bisect_left(d,x);d[j:j+1]=[x]
 assert len(d)==3;exit()
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
o=[];i=1
for _ in[0]*a[0]:
 d=[]
 for x in a[i+1:i+1+a[i]]:
  j=bisect_left(d,x);d[j:j+1]=[x]
 i+=a[i]+1;o+=[str(len(d))]
open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
