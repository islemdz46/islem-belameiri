import numpy as np,subprocess
from scipy.signal import butter,sosfilt
sr=48000;N=int(35.34*sr);o=np.zeros(N);r=np.random.default_rng(1)
def add(t,x,g):
    i=max(0,int(t*sr));x=x[:N-i];o[i:i+len(x)]+=x*g
def T(d):return np.arange(int(d*sr))/sr
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def whoosh(d=.36):
    t=T(d);n=r.standard_normal(len(t));m=t/d
    x=bp(n,300,1200)*(1-m)+bp(n,1200,5000)*m;x*=np.sin(np.pi*m)**2;return x/abs(x).max()
def pop():t=T(.09);return np.sin(2*np.pi*(420*t+2200*t*t))*np.exp(-t*45)
def hit():
    t=T(.5);return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*22))))*np.exp(-t*8)+.35*bp(r.standard_normal(len(t)),200,3500)*np.exp(-t*40)
def tick(f=1500):t=T(.06);return np.sin(2*np.pi*f*t)*np.exp(-t*70)
def ding():t=T(.6);return (np.sin(2*np.pi*1320*t)+.5*np.sin(2*np.pi*1980*t))*np.exp(-t*8)
for c in (2.5,5.8333,13.1,18.3667,21.5,31.4667):add(c-.18,whoosh(),.20)
for c in (10.44,10.9,11.32):add(c,hit(),.42)
add(12.05-.12,whoosh(.25),.14);add(0,hit(),.3)
add(15.14,hit(),.55)
for c in (14,14.38,14.76):add(c,tick(),.22)
for c in (17.34,17.88,20.4,22.15,25.85,26.65,27.9,31.75):add(c,pop(),.22)
for c in (28.86,30.18,30.84):add(c,ding(),.08)
for i in range(18):add(32.2+i*.083,tick(2600),.05)
add(34.06,ding(),.10)
np.clip(o,-1,1).astype(np.float32).tofile('sfx.f32')
