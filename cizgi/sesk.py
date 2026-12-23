import numpy as np,wave,subprocess,sys
SR=44100;N=0;rg=np.random.default_rng(5)
tt=lambda d:np.arange(int(d*SR))/SR
def ek(b,t,x,g):
    i=int(t*SR);n=min(N-i,len(x));b[i:i+n]+=g*x[:n]
def bp(x,a,b):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(a/np.maximum(f,1))**4)/(1+(f/b)**4),len(x))
nz=lambda d:rg.standard_normal(int(d*SR))
def nm(x):return x/(abs(x).max()+1e-9)
def tel(f,d=.7):
    n=int(SR/f);b=bp(rg.uniform(-1,1,n*8),60,3500)[:n];o=np.zeros(int(d*SR));
    for i in range(0,len(o),n):
        m=min(n,len(o)-i);o[i:i+m]=b[:m];b=.985*.5*(b+np.roll(b,1))
    return nm(o)*np.exp(-tt(d)[:len(o)]*4)
def pop(f=420,d=.12):t=tt(d);return np.sin(2*np.pi*np.cumsum(f*(1+t*9))/SR)*np.exp(-t*28)
def wh(d=.35):t=tt(d);return nm(bp(nz(d),500,3500)[:len(t)])*np.sin(np.pi*t/d)**2
def tik():t=tt(.09);return nm(bp(nz(.09),900,6000)*np.exp(-t*90)+.7*np.sin(2*np.pi*240*t)*np.exp(-t*45))
def zil(f,d=1):t=tt(d);return(np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2.76*f*t))*np.exp(-t*5)

R0='/home/claude/fethiyeaku-instagram/sesler/'
class V:
    def __init__(s,ad,D):
        s.ad,s.D,s.N=ad,D,int(SR*D);s.fx,s.mz,s.v=np.zeros(s.N),np.zeros(s.N),np.zeros(s.N)
    def e(s,t,x,g):s.put(s.fx,t,x,g)
    def put(s,b,t,x,g):
        i=int(t*SR);n=min(s.N-i,len(x));b[i:i+n]+=g*x[:n]
    def ses(s,gun,a,b,t):
        f=__import__('glob').glob(R0+gun+'/*.mp3')[0]
        x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)[int(a*SR):int(b*SR)].astype(float)
        r=x[abs(x)>.02];x=x*(.11/np.sqrt((r**2).mean()));n=900;x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);s.put(s.v,t,x,1)
    def muzik(s,t0,AK,bpm=118):
        b=60/bpm;c=t0;i=0
        while c<s.D-.6:
            a=AK[(i//4)%4]
            if i%2==0:s.put(s.mz,c,tel(a[0]/2,.6),.9)
            else:
                for f in a:s.put(s.mz,c,tel(f,.35),.35)
            if i%8 in(3,6,7):s.put(s.mz,c+b/2,tel(a[(i*2)%3]*2,.4),.45)
            c+=b;i+=1
    def yaz(s):
        T=np.arange(s.N)/SR;m=nm(s.mz)*np.clip((s.D-T)/1.2,0,1);en=np.convolve(abs(s.v),np.ones(6000)/6000,'same');du=1-.55*np.clip(en/.04,0,1)
        for ad,y in((s.ad+'_v',nm(s.v)*.85),(s.ad,np.tanh((nm(s.v)*.85+(s.fx+m*.17)*du)*1.05))):
            w=wave.open(ad+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32000).astype('<i2').tobytes());w.close()
AK1=[(196,246.9,293.7),(164.8,196,246.9),(261.6,329.6,392),(293.6,370,440)];AK2=[(174.6,220,261.6),(233,293.7,349),(196,233,293.7),(261.6,329.6,392)]
def fis(d,b=300,c=1500):return nm(bp(nz(d),b,c))*np.minimum(1,np.minimum(tt(d)*3,(d-tt(d))*3))
def gir(d,a=500,b=200):q=tt(d);return np.sin(2*np.pi*np.cumsum(a+(b-a)*q/d)/SR)*np.exp(-q*2)
def motor(d):q=tt(d);f=60+70*np.minimum(1,q*2);m=sum(g*np.sin(2*np.pi*h*np.cumsum(f)/SR) for h,g in((1,1),(2,.7),(3,.4),(5,.2)));return nm(m+bp(nz(d),100,900)*2)*np.minimum(1,(d-q)*5)*np.minimum(1,q*8)
def mars(d,h=6):q=tt(d);f=np.cumsum(h*(1-.45*q/d))/SR;return nm((np.sign(np.sin(2*np.pi*85*q))*.5+bp(nz(d),200,2000)*2)*(.2+np.clip(np.sin(2*np.pi*f),0,1)))*np.minimum(1,(d-q)*10)
def cizz(d):q=tt(d);return nm(np.sign(np.sin(2*np.pi*100*q))*(rg.random(len(q))*.6+.4))*np.sin(np.pi*q/d)
def final(o,t):
    for i,f in enumerate((1047,1319,1568,2093)):o.e(t+i*.07,zil(f,1.2),.14)
