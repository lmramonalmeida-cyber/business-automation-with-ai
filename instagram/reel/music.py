import numpy as np, wave
sr=44100;B=.6;N=50;T=N*B;n=int(T*sr);L=np.zeros(n+sr*2);R=L.copy();duck=np.ones(n+sr*2);rg=np.random.default_rng(4)
cuts=[0,1.5,3.2,5.7,7.4,9.9,12.4,14.75,17.3,20.5,22.7,25.7,27.65]
def add(s,t,g=1,p=0):
    i=int(t*sr);m=min(len(s),len(L)-i);L[i:i+m]+=s[:m]*g*(1-max(p,0));R[i:i+m]+=s[:m]*g*(1+min(p,0))
def tt(d): return np.arange(int(d*sr))/sr
def hp(x,k=1): 
    for _ in range(k): x=np.diff(x,prepend=0)
    return x
def lp(x,fc):
    f=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(f/(1+(q/fc)**4),len(x))
t=tt(.35);kick=np.sin(2*np.pi*(48*t+ (110/28)*(1-np.exp(-28*t))))*np.exp(-9*t);kick[:80]+=.3*np.linspace(1,0,80)
t=tt(.22);w=rg.normal(size=len(t));clap=lp(hp(w),6500);clap*=np.exp(-22*t)+.7*np.exp(-160*np.abs(t-.012))+.6*np.exp(-160*np.abs(t-.024));clap/=abs(clap).max()
t=tt(.06);hat=hp(rg.normal(size=len(t)),2)*np.exp(-75*t);hat/=abs(hat).max()
def bass(f,d):
    t=tt(d);x=np.tanh(1.8*(np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t)));return x*np.minimum(1,t/.005)*np.exp(-1.6*t)*np.minimum(1,(d-t)/.03)
def pluck(f,d=.9):
    t=tt(d);x=sum(np.sin(2*np.pi*f*k*t)*np.exp(-(4+2.5*k)*t)/k for k in range(1,7));return x*np.minimum(1,t/.003)
def pad(fs,d):
    t=tt(d);x=sum(np.sin(2*np.pi*f*q*t+f) + .3*np.sin(4*np.pi*f*q*t) for f in fs for q in(.997,1.003));return lp(x,1800)*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.25)
m=lambda k:440*2**((k-69)/12)
ch=[(33,[57,60,64,71]),(29,[53,57,60,67]),(36,[55,60,64,67]),(31,[55,59,62,67])]
for b in range(0,N,4):
    r,c=ch[(b//4)%4];d=min(4,N-b)*B;add(pad([m(k) for k in c],d),b*B,.035)
    if b>=2 or 1:
        for o,l in((0,1.4),(1.5,.5),(2.5,.9)):
            if b+o<N-1: add(bass(m(r+12 if r<33 else r),l*B*1.1),(b+o)*B,.42)
    for i,o in enumerate([0,.75,1.5,2,2.75,3.5]):
        if b+o<N-1: add(pluck(m(c[(i*2+b//4)%4]+12)),(b+o)*B,.13,.35*(-1)**i)
for b in range(N-1):
    for o in ([0,2.5] if b%4==0 else []):
        if b+o<N-1:
            add(kick,(b+o)*B,.85);i=int((b+o)*B*sr);k=int(.2*sr);duck[i:i+k]=np.minimum(duck[i:i+k],np.linspace(.55,1,k))
    if b%4 in(1,3): add(clap,b*B,.32)
    for o in(0,.5)+((.25,.75) if b%4==3 else ()): add(hat,(b+o)*B,.10 if o else .15,.25)
t=tt(.35);wh=lp(hp(rg.normal(size=len(t))),5000);wh*=(t/.35)**3;wh/=abs(wh).max()
for c in cuts[1:]: add(wh,c-.35,.16)
add(kick,(N-1)*B,.9);add(pluck(m(57),1.5),(N-1)*B,.2)
x=np.stack([L,R])[:, :n]; x=np.tanh(1.15*x);f=int(.35*sr);x[:,-f:]*=np.linspace(1,0,f);x*=.85/abs(x).max()
w=wave.open("beat4.wav","wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x.T*32767).astype("<i2").tobytes());w.close()
