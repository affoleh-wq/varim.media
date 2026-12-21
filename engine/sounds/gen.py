# Synth library: 6 distinct 20 s beds, own work (no licensing issues).
import numpy as np, wave, os
SR=44100; D=20.0; N=int(SR*D); t=np.arange(N)/SR
out=os.path.dirname(os.path.abspath(__file__))
def env(n,a=0.002,d=0.2):
    x=np.arange(n)/SR; return np.minimum(1,x/a)*np.exp(-x/d)
def place(buf,sig,pos):
    i=int(pos*SR); j=min(len(buf),i+len(sig)); buf[i:j]+=sig[:j-i]
def kick(f0=150,f1=45,d=0.35):
    n=int(SR*d); x=np.arange(n)/SR; f=f1+(f0-f1)*np.exp(-x*30); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*env(n,0.001,d/2.5)
def snare(d=0.18):
    n=int(SR*d); return (np.random.randn(n)*0.6+np.sin(2*np.pi*190*np.arange(n)/SR)*0.4)*env(n,0.001,0.06)
def hat(d=0.05):
    n=int(SR*d); s=np.random.randn(n); s=np.diff(s,prepend=0); return s*env(n,0.0005,0.012)*0.5
def tone(f,d,wave_='sin',a=0.01,dec=0.5):
    n=int(SR*d); x=np.arange(n)/SR; ph=2*np.pi*f*x
    w={'sin':np.sin(ph),'saw':2*((f*x)%1)-1,'sq':np.sign(np.sin(ph)),'tri':2*np.abs(2*((f*x)%1)-1)-1}[wave_]
    return w*env(n,a,dec)
def lp(x,k=0.08):
    y=np.zeros_like(x); acc=0.0
    # simple one-pole via cumulative trick (vectorised approx)
    from scipy.signal import lfilter
    return lfilter([k],[1,k-1],x)
def norm(x,p=0.85): return x/np.max(np.abs(x))*p
def save(name,x):
    x=norm(x); fade=int(SR*0.8); x[-fade:]*=np.linspace(1,0,fade)
    s=(np.clip(x,-1,1)*32767).astype(np.int16)
    st=np.stack([s,s],1).ravel()
    w=wave.open(os.path.join(out,name+'.wav'),'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
np.random.seed(7)
midi=lambda m:440*2**((m-69)/12)

# 1 phonk: 140bpm cowbell melody + distorted 808
b=np.zeros(N); bpm=140; beat=60/bpm
cow=[midi(m) for m in [75,75,78,75,73,75,70,73]]
for i in range(int(D/beat*2)):
    tt=i*beat/2
    place(b,np.tanh(3*(tone(cow[i%8],0.15,'sq',0.002,0.06)+tone(cow[i%8]*1.48,0.15,'sq',0.002,0.06)))*0.25,tt)
for i in range(int(D/beat)):
    tt=i*beat
    if i%4 in (0,2) or i%8==7: place(b,np.tanh(4*kick(120,38,0.6))*0.9,tt)
    if i%4 in (1,3): place(b,snare()*0.5,tt)
    place(b,hat()*0.6,tt+beat/2)
save('phonk',b)

# 2 lofi: 80bpm, soft chords (maj7), vinyl noise
b=np.zeros(N); beat=60/80
chords=[[57,60,64,67],[53,57,60,64],[55,59,62,66],[52,55,59,62]]
for i in range(int(D/(beat*4))+1):
    for m in chords[i%4]: place(b,lp(tone(midi(m),beat*4,'tri',0.05,2.0),0.15)*0.18,i*beat*4)
for i in range(int(D/beat)):
    if i%2==0: place(b,kick(90,45,0.3)*0.6,i*beat)
    else: place(b,snare(0.12)*0.25,i*beat)
    place(b,hat()*0.25,i*beat+beat/2)
b+=np.random.randn(N)*0.006+ (np.random.rand(N)<0.0003)*np.random.randn(N)*0.3
save('lofi',b)

# 3 epic: slow orchestral swell + boom hits every 2 bars
b=np.zeros(N)
for m,amp in [(45,0.3),(52,0.2),(57,0.2),(60,0.15),(64,0.12)]:
    x=sum(tone(midi(m)*(1+d),D,'saw',3.0,60) for d in (-0.004,0,0.004))
    b+=lp(x,0.05)*amp*np.minimum(1,t/6)
for i,tt in enumerate(np.arange(0,D,3.43)):
    place(b,np.tanh(3*kick(80,30,1.5))*1.2,tt); place(b,np.random.randn(int(SR*1.5))*env(int(SR*1.5),0.005,0.4)*0.25,tt)
save('epic',b)

# 4 tension: clock ticks + low drone + heartbeat, rising pitch
b=np.zeros(N)
for i,tt in enumerate(np.arange(0,D,0.5)):
    place(b,tone(2500 if i%2 else 1900,0.03,'sin',0.0005,0.008)*0.5,tt)
dr=np.sin(2*np.pi*(55+t*1.2)*t)*0.25+np.sin(2*np.pi*(82.5+t*1.8)*t)*0.12
b+=dr
for tt in np.arange(0,D,0.85):
    place(b,kick(70,40,0.25)*0.7,tt); place(b,kick(70,40,0.25)*0.45,tt+0.22)
save('tension',b)

# 5 edm build & drop: riser 0-8s, drop 8-20s 128bpm
b=np.zeros(N); beat=60/128
rise=t<8
b+=rise*np.random.randn(N)*(t/8)**2*0.25
b+=rise*np.sin(2*np.pi*np.cumsum(200+t*120)/SR)*(t/8)*0.2
for i,tt in enumerate(np.arange(0,8,beat/ (1+int(i>8)) if False else beat)):
    place(b,snare(0.1)*0.3*(tt/8),tt)
for i in range(int((D-8)/beat)):
    tt=8+i*beat
    place(b,kick(140,45,0.35)*1.0,tt); place(b,hat()*0.5,tt+beat/2)
    m=[45,45,48,43][(i//4)%4]
    place(b,np.tanh(2*lp(tone(midi(m+12),beat*0.9,'saw',0.005,0.25),0.2))*0.35,tt+beat/2)
save('edm',b)

# 6 piano: minimal emotional piano arpeggio 70bpm
b=np.zeros(N); beat=60/70
arp=[57,64,69,72,64,69,53,60,65,69,60,65,55,62,67,71,62,67,52,59,64,67,59,64]
for i in range(int(D/(beat/2))):
    m=arp[i%len(arp)]; place(b,(tone(midi(m),2.5,'sin',0.003,0.9)+0.3*tone(midi(m)*2,2.5,'sin',0.003,0.4))*0.25,i*beat/2)
save('piano',b)
print('ok')
