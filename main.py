from bisect import*
from glob import*
i,=glob('/input/*');a=[*map(int,open(i).read().split())][:0:-1];o=open('/output/%sout'%i[7:-2],'w')
while a:
 d=[]
 for _ in[0]*a.pop():j=bisect_left(d,x:=a.pop());d[j:j+1]=x,
 print(len(d),file=o)
