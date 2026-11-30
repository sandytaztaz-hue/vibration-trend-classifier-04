import os,json
from statistics import*
I,O=[os.getenv('MAKEFUN_'+x.upper()+'_DIR','/'+x)for x in('input','output')]
for f in os.listdir(I):
 d=json.load(open(I+'/'+f));t,v=d['timestamps'],d['values']
 L='insufficient_data';o=None;J=-1
 s=sorted(v)or[0]
 A=[(x,y)for x,y in zip(t,v)if y>3*s[0]or s[len(s)//2]<=4*s[0]]
 if len(A)>14 and A[-1][0]-A[0][0]>=14:
  T,V=zip(*A);n=len(V)
  W=[median(V[i:i+4])for i in range(0,n,4)]
  e=sorted(W[:3])[1];q=sorted(W[-3:])[1];r=min(4*e/3,(q*e)**.5);b=1.15*e;g=4*r/3
  for i in range(len(W)-1):
   if W[i]>max(r,b) and W[i+1]>r:
    j=i*4 or 1
    while j<n and V[j]<=r:j+=1
    if q>b or(W[i]>g and sorted(V[i*4:i*4+8])[1]>g):J=j;break
  j=n
  while j>0 and V[j-1]>b:j-=1
  if J>=0:j=J
  m=sum(T[j-1:j+1])/2
  if 1<n-j<6 and T[-1]-m<7:L='insufficient_data';J=-1
  elif J<0:L='no_change'
  else:
   o=m;K=J//4
   if max(W[K:])>1.25*q and q<3*e/2:L='spike_recovery'
   elif sum(W[-2:])>1.1*sum(W[-4:-2]):L='sustained_rise'
   elif len(W)>K+4 and q>1.1*sorted(W[K+2:K+5])[1] and sum(W[-2:])>1.02*sum(W[-4:-2]):L='sustained_rise'
   else:L='step_stable'
 json.dump({'label':L,'onset_time':o},open(O+'/'+f[:-2]+'out','w'))