from bisect import*;import os
i=os.listdir('/input')[0]
t,*a=map(int,open('/input/'+i).read().split());r=''
while t:
 t-=1;b=[];n=a.pop(0)
 for x in a[:n]:b[(j:=bisect_left(b,x)):j+1]=x,
 a=a[n:];r+=f'{len(b)}\n'
open(f'/output/{i[:-2]}out','w').write(r)
