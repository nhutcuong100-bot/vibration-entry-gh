import json,os
S=sorted
M=lambda a:S(a)[len(a)//2]
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];d=json.load(open(I+'/'+f));t,v=d['timestamps'],d['values']
w=S(v);m=w[len(v)//2];n=len(v)
a=[(x,y)for x,y in zip(t,v)if y>m/3];T=[x for x,y in a];V=[y for x,y in a];N=len(a)
L='insufficient_data';o=None;F=0
if w[-1]>10*m:
 u=[x for x,y in zip(t,v)if y>(w[n//10]*w[-1])**.5]
 F=u and u[-1]==t[-1] and(len(u)<15 or u[-1]-u[0]<14)
if not F and N>14 and T[-1]-T[0]>13:
 p=S(V)[N//4];l=M(V[-N//4:]);c=0
 for y in V[::-1]:
  if y>1.5*p:c+=1
  else:break
 if 2<=c<6 and M(V[-c-5:-c])<1.2*p:L='insufficient_data'
 else:
  q=max(V);E=sum(y>1.5*p for y in V)
  if q>2*p and q>2*l and l<1.5*p and E>2:L='spike_recovery';K=1.5
  elif l/p>1.2:L='change';K=1.2
  else:L='no_change'
  if L!='no_change':
   i=next((i for i in range(N-2)if i>5 and T[i]-T[0]>9 and min(V[i:i+3])>p*K),N-1);o=T[i]
   if L=='change':
    P=V[i:];q=len(P)//2;L='sustained_rise' if M(P[q:])/M(P[:q])>1.3 else 'step_stable'
json.dump({'label':L,'onset_time':o},open(O+'/'+f[:-3]+'.out','w'))
