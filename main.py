from bisect import*
from glob import*
f,=glob('/input/*');v=[*map(int,open(f).read().split())][:0:-1];w=open('/output/%sout'%f[7:-2],'w')
while v:
 p=[]
 for _ in[0]*v.pop():j=bisect_left(p,x:=v.pop());p[j:j+1]=x,
 print(len(p),file=w)
