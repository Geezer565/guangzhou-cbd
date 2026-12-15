"""云游珠江 / A Virtual Journey on the Pearl River. Original 60-second instrumental with synthetic air and water."""
import sys, wave, math
from pathlib import Path
from functools import lru_cache
root=Path(__file__).resolve()

import numpy as np

S=48000
N=60*S
R=np.random.default_rng(23412026)
u=R.uniform
pi=math.pi
tau=2*pi
bus=np.zeros((N,2),'f')
air=np.zeros_like(bus)
def tspan(d):
    return np.arange(round(d*S),dtype='f')/S
def smooth(x):
    x=np.clip(x,0,1)
    return x*x*(3-2*x)
def hz(k):
    return 440*2**((k-69)/12)
def put(at,y,p=.5,dst=bus):
    i=round(at*S); j=max(0,i); k=min(i+len(y),N)
    if k<=j:return
    z=y[j-i:k-i]
    dst[j:k,0]+=z*math.sqrt(1-p)
    dst[j:k,1]+=z*math.sqrt(p)
def band(n,l,h):
    # Smoothed bandpass, no hard spectral edges.
    f=np.fft.rfftfreq(n,1/S).astype('f')
    x=R.standard_normal(n,dtype='f')
    z=np.fft.irfft(np.fft.rfft(x)*(1-np.exp(-(f/l)**2))*np.exp(-(f/h)**2),n)
    return z/z.std()

@lru_cache(None)
def key_sample(k):
    # Soft hammered strings. Spread the unisons, stretch and damp the partials individually.
    t=tspan(5.8)
    f=hz(k)
    x=np.zeros_like(t)
    for h,a in enumerate([1,.56,.23,.123,.091,.046,.044,.029,.014,.009,.007,.005],1):
        v=tau*f*math.sqrt(1+.000095*h*h)*h*t
        sig=.63*np.sin(v)+.235*np.sin(v*1.00091+.29)+.135*np.sin(v*.99919-.42)
        rate=.51*2**((k-52)/31)+.16*(h-1)**1.21
        x+=sig*(np.exp(-rate*t)+.25*np.exp(-rate*3.4*t))*a*u(.93,1.03)
    x*=1-np.exp(-218*t)
    j=int(.09*S)
    x[:j]+=(.22*band(j,120,450)+.036*band(j,900,4180))*np.exp(-68*t[:j])*smooth(t[:j]/.004)
    return x
def key(at,k,vel,dur,pan=None):
    n=min(round((dur+.46)*S),round(5.8*S))
    v=key_sample(k)[:n].copy()
    v[-22080:]*=np.linspace(1,0,22080,dtype='f')**2
    put(at+u(-.014,.014),v*vel,pan if pan!=None else .486+(k-58)*.006+u(-.039,.039))
def velvet(at,k,dur,vel,side):
    # Slow string-like swell; tune the two desks independently and avoid synchronized vibrato.
    t=tspan(dur); f=hz(k)
    env=smooth(t/min(1.64,dur*.38))*smooth((dur-t)/min(1.91,dur*.43))
    v=(tau*f*t*(1+side*u(.00094,.0032))+u(0,tau)
       +f*.00082*np.sin(t*u(22.5,28.8)+u(0,tau))+f*.0029*np.sin(t*u(1.5,2.3)+u(0,tau)))
    a=np.zeros_like(t)
    for h,g in enumerate([1,.46,.245,.139,.075,.045,.032,.019],1):
        a+=np.sin(v*h+u(-.35,.35))*g/(1+(f*h/2300)**3)
    put(at,env*a*vel*(1+.09*np.sin(t*4.51+u(0,tau))),.5+side*u(.23,.41))
def pulse(at,k,vel):
    t=tspan(1.52)
    p=tau*hz(k)*t
    f=np.exp(-t*5.28)
    x=np.sin(p+.46*np.sin(p*2.003)*f)+.143*np.sin(p*3.005-.63)*f
    put(at,x*np.exp(-t*3.7)*smooth(t/.031)*smooth((1.52-t)/.2)*vel,u(.24,.76))
def low(at,k,dur,v):
    t=tspan(dur)
    a=tau*hz(k)*t
    y=np.sin(a)+.217*np.sin(a*2+.08)+.069*np.sin(a*3-.052)
    y*=smooth(t/.16)*smooth((dur-t)/.76)*(.75+.25*np.exp(-1.4*t))
    put(at,y*v)
def bell(at,k,v):
    t=tspan(4.0);a=tau*hz(k)*t
    y=(np.sin(a)+.17*np.sin(2.008*a)*np.exp(-3.1*t)+.09*np.sin(3.99*a)*np.exp(-4.5*t))
    y*=smooth(t/.052)*np.exp(-1.07*t)*smooth((4-t)/.49)
    put(at,y*v,u(.19,.81))
def breath(at,dur,gain):
    t=tspan(dur)
    y=band(len(t),1600,5930)*np.sin(np.pi*t/dur)**3
    put(at,y*gain*(.78+.22*np.sin(16*t)),u(.26,.74))

# E-flat, 80 bpm. Each row is one bar; the last two share a sustained tonic.
bars=[
 (39,[46,55,58,65],[(.9,70),(2.35,75),(3.22,77)]),
 (38,[46,53,58,62],[(.5,74),(2.71,70)]),
 (36,[43,51,58,62],[(0,67),(1.46,70),(2.45,72)]),
 (32,[44,51,55,60],[(.35,67),(2.5,63),(3.41,65)]),
 (43,[46,51,58,63],[(0,67),(1.5,70),(2.75,75)]),
 (41,[48,51,56,60],[(0,77),(1.52,75),(2.43,72),(3.5,68)]),
 (36,[43,51,55,58],[(0,67),(1.7,63),(3.03,70)]),
 (34,[46,53,58,62],[(.5,65),(1.46,62),(3.39,65)]),
 (32,[44,51,55,60],[(.14,63),(2.15,67)]),
 (43,[48,51,58,60],[(.49,70),(1.85,72),(3.05,67)]),
 (41,[48,51,56,60],[(.45,68),(1.75,72),(2.49,75)]),
 (34,[46,53,58,63],[(.02,77),(1.47,75),(3.26,70)]),
 (32,[44,51,55,60],[(0,75),(.96,79),(2.42,82)]),
 (34,[46,53,55,62],[(0,77),(1.46,74),(2.5,70),(3.49,72)]),
 (36,[43,51,58,62],[(0,75),(1.31,79),(2.47,77),(3.23,75)]),
 (43,[46,51,55,63],[(0,70),(1.49,67),(2.32,65),(3.36,67)]),
 (32,[44,51,55,60],[(0,68),(1.41,70),(2.41,75)]),
 (34,[46,53,58,62],[(0,77),(1.49,74),(2.49,70)]),
 (39,[46,51,55,65],[(.12,67),(.29,70),(.58,75)])]
energy=[.52,.58,.68,.72,.79,.77,.83,.76,.63,.67,.72,.8,.98,1,.97,.91,.79,.72,.66]
for i,(bass,ch,melody) in enumerate(bars):
    at=i*3+.32; v=energy[i]; dur=5.18 if i<18 else 6.34
    for j,k in enumerate(ch):
        if i<2 and j==0:continue
        for side in (-1,1):
            velvet(at-1.18+u(-.16,.15),k,dur,v*[.056,.052,.044,.035][j],side)
    if i>0: low(at-.116,bass,3.41 if i<18 else 5.39,.121*v)
    key(at,bass if bass>35 else bass+12,.166*v,3.31)
    key(at+.057,ch[1],.117*v,3.27)
    if i in (0,3,6,8,11,15,18):key(at+.113,ch[2],.101*v,3.19)
    for j,(b,k) in enumerate(melody):
        length=min(2.55,.75*((melody[j+1][0] if j+1<len(melody) else 5.56)-b)+.66)
        key(at+.75*b,k,(.168+.122*v)*u(.85,1.06),4.3 if i==18 else length)
    if i in (0,4,8,12,16,18):
        bell(at+.75*melody[0][0]+.086,melody[0][1]+12,.037*v)
    if 3<=i<18:
        cells=[[(.49,0),(1.53,2),(2,1),(3.02,3)],[(.51,1),(1.01,3),(2.49,2),(3.52,0)],
               [(.49,2),(1.48,1),(2.52,0),(3.49,2)],[(.52,1),(1.51,2),(2.5,3)]][i%4]
        for b,j in cells:
            if i in (3,8,9,17) and j in (0,1):continue
            pulse(at+b*.75+u(-.019,.019),ch[j]+(12 if j==0 else 0),.108*v*u(.83,1.04))
    if 4<=i<17 and i not in (8,9):
        for b in ([0,2.53] if i in (6,12,13,14) else [0]):
            t=tspan(.75)
            y=smooth(t/.025)*np.exp(-8.5*t)*np.sin(tau*(55*t-.78*np.exp(-19*t)))
            put(at+b*.75,.16*y*v)
        for b in (.5,1.5,2.5,3.5):
            t=tspan(.2)
            y=band(len(t),2600,7350)*np.exp(-23*t)*smooth(t/.018)
            put(at+b*.75+u(-.016,.012),y*v*u(.009,.017),u(.25,.75))
for at,dur in [(9.94,4.5),(21.11,5.9),(32.27,7.8),(45.01,6.08)]:
    breath(at,dur,.0057)

# Stereo depth: mild reflected notes and a diffuse room with high-frequency damping.
dry=bus.copy()
for delay,amount in [(.38,.079),(.753,.054),(1.126,.046)]:
    n=round(delay*S)
    bus[n:]+=dry[:-n,::-1]*amount
for c in (0,1):
    t=tspan(3.31)
    impulse=(band(len(t),245,6400)*np.exp(-4.82*t)+.77*band(len(t),91,1860)*np.exp(-2.29*t))*smooth((t-.024)/.059)
    impulse/=np.sqrt(np.sum(impulse**2))
    n=2**22
    wet=np.fft.irfft(np.fft.rfft(.8*dry[:,c]+.2*dry[:,1-c],n)*np.fft.rfft(impulse,n),n)[:N]
    bus[:,c]+=.278*wet

# Breeze and eddies. Separate perspectives for the left and right banks.
t=tspan(60)
for c in (0,1):
    w=np.interp(t,np.arange(0,63,2),u(.45,1,32))
    h=np.interp(t,[0,6,14,22,28,35,46,50,58,60],[1,.9,.5,.46,.8,1,.35,.54,.7,.6])
    air[:,c]+=w*(band(N,95,510)*.009+band(N,365,1600)*.003)
    air[:,c]+=h*(band(N,920,5200)*.004+band(N,290,1490)*.0075)
for i in range(114):
    at=u(0,59)
    if 9<at<24 and R.random()<.6:continue
    d=u(.36,1.96);t=tspan(d)
    m=np.sin(pi*t/d).clip(0,1)**2*(.76+.24*np.sin(t*u(10,25)))
    y=(band(len(t),245,1190)+.54*band(len(t),1180,4320))*m
    put(at,y*u(.002,.009),u(.025,.975),air)
for i in range(78):
    at=u(.08,59)
    if 13<at<45 and R.random()<.71:continue
    t=tspan(.086)
    y=np.sin(tau*u(478,1044)*(t+u(.23,1.31)*t**2))*np.exp(-t*u(74,115))*smooth(t/.0015)
    put(at,y*u(.0027,.014),u(.064,.946),air)
t=tspan(60)
out=bus+air
out*=smooth(t[:,None]/1.68)*smooth((60-t[:,None])/3.92)
out*=.14/np.sqrt(np.mean(out*out))
out=.855*np.tanh(out/.855)
q=np.round(out*32767).astype('<i2')
path=root.with_suffix('.wav')
with wave.open(str(path),'wb')as f:
    f.setparams((2,2,S,0,'NONE',''));f.writeframes(q.tobytes())
with wave.open(str(path))as f:
    assert (f.getnchannels(),f.getsampwidth(),f.getframerate(),f.getnframes())==(2,2,48000,2880000)
    assert np.all(q[0]==0) and np.all(q[-1]==0) and np.isfinite(out).all()
    print(f.getparams(),np.max(np.abs(out)),np.round(np.sqrt(np.mean(out.reshape((12,-1))**2,axis=1)),3))
