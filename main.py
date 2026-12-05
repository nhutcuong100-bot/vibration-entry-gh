# trend classifier
import json,os
S=sorted
M=lambda a:S(a)[len(a)//2]
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];d=json.load(open(I+'/'+f));t,v=d.values()
w=S(v);m=M(v);n=len(v)
h=(w[0]*w[3*n//4])**.5 if 10*m<w[-1] else m/3
T,V=zip(*[(x,y)for x,y in zip(t,v)if y>h]);N=len(T)
L='insufficient_data';o=None;K=0
if N>14 and T[-1]-T[0]>13:
 p=S(V)[N//4];l=M(V[-N//4:]);c=0
 for y in V[::-1]:
  if y<=1.5*p:break
  c+=1
 if 2<=c<6 and M(V[-c-5:-c])<1.2*p:pass
 else:
  q=max(V);E=sum(y>1.5*p for y in V)
  if E>2 and q>2*p and q>2*l and l<1.5*p:L='spike_recovery';K=1.5
  elif l/p>1.2:L='c';K=1.2
  else:L='no_change'
  if K:
   i=next((i for i in range(6,N)if T[i]-T[0]>9 and min(V[i:i+3])>p*K),N-1);o=T[i]
   if L=='c':
    P=V[i:];q=len(P)//2;L='sustained_rise' if M(P[q:])/M(P[:q])>1.3 else 'step_stable'
json.dump({'label':L,'onset_time':o},open(O+'/'+f[:-2]+'out','w'))
