import os,sys
from bisect import*
def L(s):
 d=[]
 for x in s:j=bisect_left(d,x);d[j:j+1]=x,
 return len(d)
if'--check'in sys.argv:assert L('bac')==2;exit()
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
o=[];i=1
for _ in[0]*a[0]:o+=str(L(a[i+1:i+1+a[i]])),;i+=a[i]+1
open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
