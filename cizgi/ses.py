import numpy as np,wave,subprocess
SR=44100;D=22.2;N=int(SR*D);fx=np.zeros(N);mz=np.zeros(N);rg=np.random.default_rng(5)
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
# gece: cırcır + ıslık + kapı
t=tt(2);ek(fx,0,np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>0)*(np.sin(2*np.pi*2.2*t)>.1)*.5,.05)
for i,f in enumerate([1175,1319,1480,1175,988]):
    q=tt(.24);ek(fx,.15+i*.27,np.sin(2*np.pi*f*q+3*np.sin(2*np.pi*6*q))*np.sin(np.pi*q/.24),.1)
q=tt(.25);ek(fx,1.74,nm(np.sin(2*np.pi*85*q)*np.exp(-q*22)+.4*bp(nz(.25),200,1500)*np.exp(-q*40)),.55)
for c in(2.35,2.65,2.93):ek(fx,c,tik(),.6)
q=tt(.5);ek(fx,3.62,nm(np.sign(np.sin(2*np.pi*np.cumsum(300-260*q)/SR))*np.exp(-q*3))*.6,.16);ek(fx,3.6,zil(1500,.5),.12)
for c in(4.7,5.6,6.95,9.1,12.75,17):ek(fx,c-.14,wh(),.22)
ek(fx,4.8,pop(),.3);ek(fx,7.05,pop(300),.35);ek(fx,9.2,pop(500),.25);ek(fx,10.62,pop(260),.3);ek(fx,17.1,pop(520),.3)
for a,d in((5.7,1.2),(7.2,.8)):
    q=tt(d);ek(fx,a,nm(np.sign(np.sin(2*np.pi*100*q))*(rg.random(len(q))*.6+.4))*(np.sin(2*np.pi*11*q)>.2)*np.sin(np.pi*q/d),.045)
for i in range(4):ek(fx,7.3+i*.24,zil(700+i*140,.25),.12)
for i,f in enumerate((784,988,1175,1568)):ek(fx,8.0+i*.06,zil(f,.8),.12)
q=tt(1.45);f=60+70*np.minimum(1,q*2);m=sum(g*np.sin(2*np.pi*h*np.cumsum(f)/SR) for h,g in((1,1),(2,.7),(3,.4),(5,.2)));ek(fx,9.1,nm(m+bp(nz(1.45),100,900)*2)*np.minimum(1,(1.45-q)*5)*np.minimum(1,q*8),.13)
q=tt(.4);ek(fx,10.75,nm(np.sin(2*np.pi*np.cumsum(900+80*np.sin(q*60))/SR))*np.sin(np.pi*q/.4),.06);ek(fx,11.35,zil(1760,.6),.13);ek(fx,11.5,zil(1397,.6),.13)
for c in(13,13.3,13.6):ek(fx,c,zil(1250,.12),.13)
q=tt(.9);ek(fx,14.12,np.sin(2*np.pi*np.cumsum(520-300*q)/SR)*np.exp(-q*2.5),.1)
for i in range(9):ek(fx,17.4+i*.25,tik(),.12)
for i,f in enumerate((1047,1319,1568,2093)):ek(fx,19.8+i*.07,zil(f,1.2),.14)
# neşeli pizzicato (118 bpm)
b=60/118;AK=[(196,246.9,293.7),(164.8,196,246.9),(130.8*2,329.6,392),(146.8*2,370,440)];i=0;c=1.98
while c<21.6:
    a=AK[(i//4)%4];ek(mz,c,tel(a[0]/2,.6),.9)if i%2==0 else[ek(mz,c,tel(f,.35),.35)for f in a]
    if i%8 in(3,6,7):ek(mz,c+b/2,tel(a[(i*2)%3]*2,.4),.45)
    c+=b;i+=1
mz=nm(mz)*np.clip((np.arange(N)/SR-1.9)*3,0,1)*np.clip((D-np.arange(N)/SR)/1.2,0,1)
v=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','/home/claude/fethiyeaku-instagram/sesler/2026-12-24/Far_Acik_Kaldi.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
V=np.zeros(N);ek(V,1.8,v,1.);en=np.convolve(abs(V),np.ones(6000)/6000,'same');duck=1-.55*np.clip(en/.04,0,1)
y=nm(V)*.85+(fx*1.0+mz*.17)*duck;y=np.tanh(y*1.05)
w=wave.open('ses.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32000).astype('<i2').tobytes());w.close()
