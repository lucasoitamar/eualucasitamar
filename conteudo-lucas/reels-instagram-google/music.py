import numpy as np, wave, sys
SR=44100; D=66.4; BPM=96; beat=60/BPM
n=int(SR*D); out=np.zeros(n); rng=np.random.default_rng(3)
def note(f,d,amp):
    t=np.arange(int(SR*d))/SR
    y=(np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*2*f*t)*np.exp(-3*t)+0.12*np.sin(2*np.pi*3*f*t)*np.exp(-5*t))
    return y*np.exp(-2.2*t)*np.minimum(1,t/0.005)*amp
def pad(fs,d,amp):
    t=np.arange(int(SR*d))/SR; y=sum(np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*f*1.003*t) for f in fs)
    e=np.minimum(1,t/0.6)*np.minimum(1,(d-t)/0.6); return y*e*amp
def add(sig,at):
    s=int(at*SR); e=min(n,s+len(sig)); 
    if s<n: out[s:e]+=sig[:e-s]
m=lambda k:440*2**((k-69)/12)
# progression (Cmaj9 / Am7 / Fmaj7 / G6) one bar each (4 beats)
prog=[[48,55,60,64,67],[45,52,57,60,64],[41,48,53,57,64],[43,50,55,59,64]]
bar=4*beat; t0=0.0; b=0
while t0<D:
    ch=prog[b%4]
    add(pad([m(k) for k in ch[1:4]],bar,0.035),t0)
    add(note(m(ch[0]-12),bar*0.9,0.16),t0)              # bass
    arp=[ch[2],ch[3],ch[4],ch[3],ch[2]+12,ch[4],ch[3],ch[4]]
    for i,k in enumerate(arp): add(note(m(k),beat*1.5,0.05),t0+i*beat/2)
    for i in range(4):
        tt=np.arange(int(SR*0.25))/SR
        if i%2==0: add(np.sin(2*np.pi*(50+90*np.exp(-30*tt))*tt)*np.exp(-12*tt)*0.35,t0+i*beat)   # soft kick
        else: add(rng.standard_normal(len(tt))*np.exp(-40*tt)*0.05,t0+i*beat)                     # soft snare-ish
        h=np.arange(int(SR*0.05))/SR
        add(rng.standard_normal(len(h))*np.exp(-90*h)*0.025,t0+i*beat+beat/2)                    # hat
    t0+=bar; b+=1
t=np.arange(n)/SR; out*=np.minimum(1,t/1.5)*np.minimum(1,(D-t)/2.5)
out=out/np.max(np.abs(out))*0.8
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print('ok')
