import numpy as np, wave, sys
import sys as _s
SR=44100; D=58.2+float(_s.argv[2]); BPM=96; beat=60/BPM
n=int(SR*D); out=np.zeros(n); rng=np.random.default_rng(5)
def note(f,d,amp):
    t=np.arange(int(SR*d))/SR
    y=(np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t)*np.exp(-3*t)+0.1*np.sin(2*np.pi*3*f*t)*np.exp(-5*t))
    return y*np.exp(-1.8*t)*np.minimum(1,t/0.006)*amp
def pad(fs,d,amp):
    t=np.arange(int(SR*d))/SR; y=sum(np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*f*1.004*t) for f in fs)
    e=np.minimum(1,t/0.8)*np.minimum(1,(d-t)/0.8); return y*e*amp
def add(sig,at):
    s=int(at*SR); e=min(n,s+len(sig))
    if s<n: out[s:e]+=sig[:e-s]
m=lambda k:440*2**((k-69)/12)
# Am - F - C - G, batida desde o começo (tom de provocação)
prog=[[45,52,57,60,64],[41,48,53,57,60],[48,55,60,64,67],[43,50,55,59,62]]
bar=4*beat; t0=0.0; b=0
while t0<D:
    ch=prog[b%4]
    add(pad([m(k) for k in ch[1:4]],bar,0.04),t0)
    add(note(m(ch[0]-12),bar*0.9,0.15),t0)
    arp=[ch[2],ch[3],ch[4],ch[3]+12,ch[4],ch[3],ch[2]+12,ch[4]]
    for i,k in enumerate(arp): add(note(m(k),beat*1.6,0.045),t0+i*beat/2)
    if t0>=2:
        for i in range(4):
            tt=np.arange(int(SR*0.25))/SR
            if i%2==0: add(np.sin(2*np.pi*(50+90*np.exp(-30*tt))*tt)*np.exp(-12*tt)*0.33,t0+i*beat)
            else: add(rng.standard_normal(len(tt))*np.exp(-40*tt)*0.05,t0+i*beat)
            h=np.arange(int(SR*0.05))/SR
            add(rng.standard_normal(len(h))*np.exp(-90*h)*0.022,t0+i*beat+beat/2)
    t0+=bar; b+=1
t=np.arange(n)/SR; out*=np.minimum(1,t/2.0)*np.minimum(1,(D-t)/3.0)
out=out/np.max(np.abs(out))*0.8
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print('ok')
