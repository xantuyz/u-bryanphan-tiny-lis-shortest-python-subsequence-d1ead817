import os;from bisect import*
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
s=''
for _ in' '*next(a):
 d=[]
 for _ in' '*next(a):
  j=bisect_left(d,v:=next(a));d[j:j+1]=v,
 s+=f'{len(d)}\n'
open('/output/'+f[:-2]+'out','w').write(s)