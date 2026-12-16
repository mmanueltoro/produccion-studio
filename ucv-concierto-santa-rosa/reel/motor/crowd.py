# Ambiente de público sintetizado (sin muestras de terceros): ruido rosa filtrado con oleadas en los cortes.
import numpy as np
from scipy.signal import butter, lfilter
from scipy.io import wavfile
SR = 48000; DUR = 56.8; N = int(SR*DUR); t = np.arange(N)/SR
rng = np.random.default_rng(7)
def bp(x, lo, hi):
    b, a = butter(2, [lo/(SR/2), hi/(SR/2)], btype='band'); return lfilter(b, a, x)
white = rng.standard_normal(N)
# ruido rosa aproximado (Paul Kellet)
b0=b1=b2=0.0; pink=np.zeros(N)
w=white
b0s = lfilter([0.049922035], [1, -0.95], w); b1s = lfilter([0.050612699], [1, -0.802], w); b2s = lfilter([0.0507], [1, -0.4], w)
pink = b0s + b1s + b2s
bed = bp(pink, 250, 2600)
# murmullo: modulación lenta aleatoria
slow = lfilter(*butter(2, 0.8/(SR/2)), rng.standard_normal(N)); slow = slow/np.abs(slow).max()
env = 0.55 + 0.45*slow
# oleadas (rugido) en: inicio, 13.1 (empieza el recorrido), 36.9 (comparación), 47.3 (gran noticia), 51.5
def swell(at, rise=0.6, hold=1.2, fall=2.2, g=1.0):
    e = np.zeros(N)
    i0 = int(at*SR); i1 = int((at+rise)*SR); i2 = int((at+rise+hold)*SR); i3 = int((at+rise+hold+fall)*SR)
    e[i0:i1] = np.linspace(0,1,max(1,i1-i0)); e[i1:i2] = 1; e[i2:i3] = np.linspace(1,0,max(1,i3-i2)); return g*e[:N]
roar = swell(0.0, 0.2, 1.5, 3.0, 1.0) + swell(13.1, 0.3, 0.8, 2.0, 0.7) + swell(36.9, 0.3, 1.0, 2.0, 0.6) + swell(47.3, 0.15, 2.0, 2.5, 1.2) + swell(51.5, 0.3, 1.0, 1.3, 0.6)
hi = bp(white, 1800, 6000)
sig = bed*env*0.9 + hi*roar*0.35 + bed*roar*0.8
sig = sig/np.abs(sig).max()
# nivel: -27 dBFS RMS aprox
rms = np.sqrt(np.mean(sig**2)); sig = sig*(10**(-27/20)/rms)
sig = np.clip(sig, -0.9, 0.9)
# fade final
sig[-int(0.6*SR):] *= np.linspace(1,0,int(0.6*SR))
wavfile.write('crowd.wav', SR, (np.stack([sig,sig],1)*32767).astype(np.int16))
print('ok crowd', round(DUR,1), 'peak', round(float(np.abs(sig).max()),3))
