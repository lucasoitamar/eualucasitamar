import numpy as np, wave, sys
SR=44100; TOTAL=69.2
out=np.zeros(int(SR*(TOTAL+1)))
rng=np.random.default_rng(7)
def t_(d): return np.arange(int(SR*d))/SR
def env(n,a,r):
    e=np.ones(n); na=max(1,int(a*SR)); nr=max(1,int(r*SR))
    e[:na]=np.linspace(0,1,na); e[-nr:]*=np.linspace(1,0,nr); return e
def lp(x,alpha):  # one-pole lowpass, alpha array or scalar
    y=np.zeros_like(x); s=0.0
    a=np.broadcast_to(alpha,x.shape)
    for i in range(len(x)): s+=a[i]*(x[i]-s); y[i]=s
    return y
def whoosh(d=0.5):
    n=int(SR*d); x=rng.standard_normal(n)
    sweep=np.concatenate([np.linspace(0.02,0.35,n//2),np.linspace(0.35,0.03,n-n//2)])
    y=lp(x,sweep); y=y-lp(y,0.01)
    return y/np.max(np.abs(y))*env(n,d*0.45,d*0.5)*0.55
def pop(f0=900,d=0.12):
    t=t_(d); return np.sin(2*np.pi*(f0*t-2500*t*t))*np.exp(-30*t)*0.6
def ding(f=1320,d=0.7):
    t=t_(d); return (np.sin(2*np.pi*f*t)*np.exp(-7*t)+0.4*np.sin(2*np.pi*f*1.5*t)*np.exp(-9*t))*0.35
def hit(d=0.8):
    t=t_(d); boom=np.sin(2*np.pi*(55*t+60*(1-np.exp(-25*t))/25*0+0)*1+2*np.pi*90*np.exp(-20*t)*t)*np.exp(-4.5*t)
    noise=lp(rng.standard_normal(len(t)),0.25)*np.exp(-18*t)
    y=boom*0.9+noise*2.5; return y/np.max(np.abs(y))*0.8
def riser(d=1.5):
    t=t_(d); n=len(t); x=rng.standard_normal(n)
    y=lp(x,np.linspace(0.01,0.5,n)); y=y/np.max(np.abs(y))
    tone=np.sin(2*np.pi*(150*t+300*t*t))
    return (y*0.6+tone*0.25)*(t/d)**2*0.6
def click(): t=t_(0.03); return rng.standard_normal(len(t))*np.exp(-160*t)*0.25
def coin():
    return np.concatenate([ding(1975,0.09)*1.2, ding(2637,0.6)*1.2])
def chime():
    parts=[ding(1047,0.5),ding(1319,0.5),ding(1568,0.9)]
    y=np.zeros(int(SR*1.4))
    for i,p in enumerate(parts): s=int(i*0.11*SR); y[s:s+len(p)]+=p
    return y
def add(sig,at,g=1.0):
    s=int(at*SR); e=min(len(out),s+len(sig)); out[s:e]+=sig[:e-s]*g
W=whoosh(0.5)
for at in [2.1,4.6,11.8,14.2,16.55,20.42,26.52,31.44,34.64,41.38,45.55,48.48,56.92,63.45]: add(W,at,0.9)
for at in [5.03,7.91,10.1,11.07,15.09,21.11,25.55,34.8,36.5,38.38,39.68,43.3,46.6,58.62,59.83,61.33,64.89]: add(pop(),at)
for k in range(15): add(click(),2.55+k*0.09)
for k in range(27): add(click(),27.64+k/19)
add(ding(1568,0.6),29.1,0.8); add(coin(),29.85,0.8)
add(chime(),19.9,0.8)
add(riser(1.4),31.64,0.7); add(hit(),33.04,0.9)
for at in [51.02,52.51,54.2,56.23]: add(ding(1319,0.6),at,0.9)
add(hit(),46.79,0.5); add(chime(),46.85,0.7)
add(coin(),64.11,0.8)
out=np.clip(out,-1,1)
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print("ok")
