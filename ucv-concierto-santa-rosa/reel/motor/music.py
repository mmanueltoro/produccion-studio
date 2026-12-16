# Pista original: salsa sintetizada (sin samples, sin canciones de terceros). 96 BPM, Do menor, clave 2-3.
import numpy as np, sys
from scipy.signal import butter, lfilter
from scipy.io import wavfile
SR = 48000; BPM = 96; DUR = 57.0
beat = 60.0/BPM; bar = 4*beat
N = int(SR*DUR); t = np.arange(N)/SR
out = np.zeros(N)
def add(sig, at):
    i = int(at*SR)
    if i >= N: return
    n = min(len(sig), N-i); out[i:i+n] += sig[:n]
def env(n, a, d, s=0.0, r=0.0, sus=0.0):
    e = np.ones(n); A=int(a*SR); D=int(d*SR); R=int(r*SR)
    e[:A] = np.linspace(0,1,A) if A else 1
    if D: e[A:A+D] = np.linspace(1,s,min(D,n-A)) if n-A>0 else e[A:A+D]
    if sus > 0: e[A+D:] = s
    if R and n>R: e[-R:] *= np.linspace(1,0,R)
    return e
def lp(x, fc, o=2): b,a = butter(o, fc/(SR/2)); return lfilter(b,a,x)
def hp(x, fc, o=2): b,a = butter(o, fc/(SR/2), 'high'); return lfilter(b,a,x)
rng = np.random.default_rng(7)
def noise(n): return rng.standard_normal(n)
# instruments
def conga(f0=190, dur=0.25, slap=False, g=1.0):
    n=int(dur*SR); tt=np.arange(n)/SR
    f = f0*(1+0.6*np.exp(-tt*40))
    s = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*14)
    if slap: s = 0.6*s + 0.5*hp(noise(n),1500)*np.exp(-tt*60)
    return g*s
def clave(g=0.9):
    n=int(0.08*SR); tt=np.arange(n)/SR
    return g*(np.sin(2*np.pi*2500*tt)+0.5*np.sin(2*np.pi*3600*tt))*np.exp(-tt*90)
def timbal(g=0.8):
    n=int(0.2*SR); tt=np.arange(n)/SR
    return g*(0.6*np.sin(2*np.pi*330*tt*(1+0.3*np.exp(-tt*30)))*np.exp(-tt*25) + 0.5*hp(noise(n),2500)*np.exp(-tt*45))
def cascara(g=0.35):
    n=int(0.06*SR); tt=np.arange(n)/SR
    return g*hp(noise(n),4000)*np.exp(-tt*120)
def bass(f, dur, g=0.9):
    n=int(dur*SR); tt=np.arange(n)/SR
    s = np.sin(2*np.pi*f*tt)+0.35*np.sin(2*np.pi*2*f*tt)+0.15*np.sign(np.sin(2*np.pi*f*tt))
    return g*lp(s,300)*env(n,0.005,0.08,0.7,0.06,sus=1)
def piano(freqs, dur, g=0.22):
    n=int(dur*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for f in freqs:
        s += np.sin(2*np.pi*f*tt)*np.exp(-tt*4) + 0.4*np.sin(2*np.pi*2*f*tt)*np.exp(-tt*7) + 0.15*np.sin(2*np.pi*3*f*tt)*np.exp(-tt*9)
    return g*s*env(n,0.003,0.1,0.6,0.05,sus=1)
def whoosh(dur=0.5, g=0.5):
    n=int(dur*SR); tt=np.arange(n)/SR
    fc = 400+6000*(tt/dur)**2
    x = noise(n); y=np.zeros(n); chunk=2048
    for i in range(0,n,chunk):
        y[i:i+chunk] = lp(x[i:i+chunk], min(fc[min(i,n-1)],20000), 1)
    return g*y*np.sin(np.pi*tt/dur)
def hit(g=1.0):
    n=int(0.6*SR); tt=np.arange(n)/SR
    return g*(np.sin(2*np.pi*55*tt*(1+2*np.exp(-tt*25)))*np.exp(-tt*6) + 0.3*hp(noise(n),3000)*np.exp(-tt*30))
def riser(dur=3.0, g=0.35):
    n=int(dur*SR); tt=np.arange(n)/SR
    return g*lp(noise(n),4000)*(tt/dur)**2
# notes (Hz) Cm: C2 65.41, Eb2 77.78, F2 87.31, G2 98, Ab2 103.83, Bb2 116.54
C2,Eb2,F2,G2,Ab2,Bb2 = 65.41,77.78,87.31,98.0,103.83,116.54
Cm=[261.63,311.13,392.0]; Fm=[349.23,415.30,523.25]; G7=[392.0,493.88,587.33,698.46]; Ab=[415.30,523.25,622.25]
prog=[(Cm,C2),(Fm,F2),(G7,G2),(Cm,C2)]
nbars = int(DUR/bar)+1
for b in range(nbars):
    t0 = b*bar; ch, root = prog[b%4]
    # clave 2-3: (2) beats 2, 3 ; (3) 1, 2.5, 4 of next bar -> pattern over 2 bars
    if b%2==0: hits=[1.0,2.0]
    else: hits=[0.0,1.5,3.0]
    for h in hits: add(clave(), t0+h*beat)
    # cascara on timbal shell (eighths with accents)
    for e in range(8):
        add(cascara(0.42 if e in (0,2,3,5,6) else 0.25), t0+e*beat/2)
    # congas tumbao: open tones on 4 and 4&, slaps on 2
    add(conga(170,0.2,True,0.8), t0+1*beat); add(conga(210,0.3,False,0.9), t0+3*beat); add(conga(200,0.3,False,0.9), t0+3.5*beat)
    add(conga(260,0.15,True,0.5), t0+0.5*beat); add(conga(260,0.15,True,0.5), t0+2.5*beat)
    if b%4==3: add(timbal(), t0+3.5*beat)
    # bass tumbao: anticipated (beat 2.5 and 4)
    add(bass(root,0.9), t0+1.5*beat); add(bass(root*1.5 if b%4!=2 else root*2**(7/12),0.9), t0+3*beat)
    if b%2==1: add(bass(root,0.5), t0+0*beat)
    # piano montuno: syncopated chords
    for k in (0.0,0.75,1.5,2.0,2.75,3.5):
        add(piano(ch, 0.4), t0+k*beat)
# cues alineados a los cortes de la referencia
cuts=[4.4,8.6,11.3,13.1,16.5,19.9,23.3,26.7,30.1,33.5,36.9,43.7,47.3,51.5,53.8,55.0]
for c in cuts: add(whoosh(0.35,0.35), c-0.3); add(hit(0.6), c)
add(hit(1.0), 0.0); add(riser(3.0,0.4), 44.3); add(hit(1.2), 47.3)
# master: soft clip, loudness
out = hp(out, 30)
y = np.tanh(out*1.6)
rms = np.sqrt(np.mean(y**2)); y *= 10**(-16/20)/rms   # ≈ -16 dBFS RMS ~ -14 LUFS
y = np.clip(y, -0.89, 0.89)
# fade out
fo=int(1.5*SR); y[-fo:] *= np.linspace(1,0,fo)
wavfile.write('music.wav', SR, (y*32767).astype(np.int16))
print('ok', len(y)/SR, 'peak', np.abs(y).max())
