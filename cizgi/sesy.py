from sesk import *
import glob,os
def TH():q=tt(.3);return nm(np.sin(2*np.pi*70*q)*np.exp(-q*20)+.4*bp(nz(.3),300,2500)*np.exp(-q*45))
def patl():q=tt(1.1);return nm(np.sin(2*np.pi*np.cumsum(90*np.exp(-q*4)+38)/SR)*np.exp(-q*5)+.5*bp(nz(1.1),400,6000)*np.exp(-q*4)*(rg.random(len(q))>.35))
def isl():q=tt(.4);return np.sin(2*np.pi*np.cumsum(700+1500*q/.4)/SR)*np.sin(np.pi*q/.4)
def KW(o,f):  # ses yoksa ağız hareketi için kelime zarfı
    import json
    return json.load(open(f))
def var(g):return bool(glob.glob(R0+g+'/*.mp3'))
def zormars(d,r0=95,r1=62,dip=.45):  # zayıf aküyle zor dönen marş: devir her sıkıştırmada düşer, giderek yavaşlar
    q=tt(d);b=r0+(r1-r0)*(q/d);c=2*np.pi*np.cumsum(b/60*2)/SR  # 4 silindir: turda 2 sıkıştırma
    yuk=np.clip(np.sin(c),0,1)**1.5;rp=b*(1.25-dip*2*yuk*.5);ph=2*np.pi*np.cumsum(rp*132/60)/SR  # 132 diş volan
    dis=sum(np.sin(h*ph+h)/h**.8 for h in range(1,9));vin=np.sin(ph*2.7)*.35+np.sin(ph*5.4)*.2
    gur=bp(nz(d),120,1400)[:len(q)]*2.2*(.35+yuk);dum=np.sin(2*np.pi*58*q)*yuk*1.6
    y=(dis+vin)*(.45+.75*yuk)*.8+gur+dum;y=np.tanh(nm(bp(y,70,3800)[:len(q)])*1.8)
    kl=np.zeros(len(q));k=tik();kl[:len(k)]+=k*.8
    return nm(y*np.minimum(1,q*25)*np.minimum(1,(d-q)*9)+kl)
def hizmars(d):return zormars(d,300,300,.22)
W=sys.argv[1:] or['stst','marsses','yol5','yilbasi']
YG='yeni_ses'
def parca(o,g,L,wf=None):
    if var(g):
        for a,b,t in L:o.ses(g,a,b,t);
        return True
    for x in KW(o,wf):
        if '['in x['text']:continue
        for a,b,t in L:
            if a-.05<=x['start']<b:
                q=tt(max(.08,x['end']-x['start']));o.v[int((t+x['start']-a)*SR):][:len(q)]+=.0001*np.sin(2*np.pi*150*q)*(0.6+.4*np.sin(2*np.pi*5*q))
    return False
def bitir(o):
    if abs(o.v).max()<.01: # sessiz taslak: ağız zarfı var, ses yok
        v=o.v.copy();o.v=v;T=np.arange(o.N)/SR;m=nm(o.mz)*np.clip((o.D-T)/1.2,0,1);y0=nm(v)*.85;y=np.tanh((o.fx*.8+m*.2)*1.05)
        for ad,y in((o.ad+'_v',y0),(o.ad,y)):
            w=wave.open(ad+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32000).astype('<i2').tobytes());w.close()
        print(o.ad,'SESSIZ TASLAK')
    else:o.yaz();print(o.ad,'sesli')
if 'stst' in W:
    o=V('stst',39.6);parca(o,'2026-12-28s',[(0,37.04,0)],'stst_w.json')
    for c in(.55,1.35):o.e(c,TH(),.5);o.e(c+.04,zil(1318,.5),.14)
    for c in(2.02,5.5,7.9,14.2,18.9,20.65,25.05,29.48,33.78):o.e(c-.14,wh(),.2)
    q=tt(.55);o.e(4.08,nm(np.sign(np.sin(2*np.pi*150*q))+np.sign(np.sin(2*np.pi*158*q)))*np.minimum(1,(.55-q)*8),.10)
    o.e(5.75,pop(500),.3);o.e(7.9,motor(2.1),.12);o.e(9.95,gir(.45,300,80),.16);o.e(12.35,mars(.35,10),.13);o.e(12.65,motor(1.5),.15)
    for i in range(9):o.e(14.4+i*.23,mars(.2,12),.10);o.e(14.4+i*.23,pop(300+i*30),.16)
    q=tt(.9);o.e(17.3,gir(.9,420,130),.13);o.e(17.15,TH(),.4)
    for c in(19.05,20.8,21.0,21.2,25.3,25.55,29.6,31.6):o.e(c,pop(380),.28)
    for c in(23.3,27.4,33.0):o.e(c,zil(1318,.7),.13)
    final(o,37.2);o.muzik(.05,AK1,118);bitir(o)
if 'marsses' in W:
    o=V('marsses',24.6);parca(o,'2026-12-30m',[(0,2.95,1.15),(10.36,13.3,5.75),(6.40,10.2,9.29),(13.48,15.55,14.25),(16.6,17.8,16.3),(18.08,20.88,18.05)],'mars_w.json')
    o.e(0,zormars(1.35),.62);o.e(4.25,zormars(1.65,92,48),.62);o.e(13.2,hizmars(1.0),.42)
    for c in(4.15,8.75,13.15,17.75,21.2):o.e(c-.14,wh(),.2)
    o.e(8.9,tik(),1.1);o.e(8.9,TH(),.35)
    for c in(7.45,16.45):o.e(c,gir(.4,330,200),.14)
    for i in range(3):o.e(17.9+i*.18,pop(380+i*70),.25)
    o.e(22.1,zil(1568,.8),.16);final(o,22.2);o.muzik(6.0,AK2,108);bitir(o)
if 'yol5' in W:
    o=V('yol5',20.8);g='2026-12-29'
    for a,b,t in((0,2.25,.05),(2.6,3.85,2.62),(4.1,5.2,5.0),(5.2,6.13,7.25),(6.13,7.3,9.25),(7.4,9.58,11.25),(10.36,11.98,16.45)):o.ses(g,a,b,t)
    o.e(0,fis(2.6),.07);o.e(.1,motor(2.3),.06)
    for c in(2.55,4.85,7.05,9.05,11.15,13.85,16.35):o.e(c-.14,wh(),.2)
    for c in(3.1,5.4,7.6,9.6,11.75):o.e(c,zil(1318,.5),.13);o.e(c,zil(1760,.5),.09)
    for c in(5.5,6.0):o.e(c,pop(380),.28)
    for c in(7.1,7.45,7.8,8.15,8.5):o.e(c,fis(.3,600,2500),.10)
    o.e(9.2,tik(),.6);o.e(11.6,TH(),.45);o.e(16.35,motor(2.2),.10)
    for i in range(5):o.e(14.0+i*.12,pop(420+i*60),.2)
    final(o,18.4);o.muzik(.05,AK1,124);bitir(o)
if 'yilbasi' in W:
    o=V('yilbasi',16.4);g='2026-12-31';o.ses(g,0,2.88,6.0);o.ses(g,13.8,15.45,10.35)
    for i in range(4):o.e(i*.95,tik(),.7);o.e(i*.95,zil(880,.5),.2)
    for c in(3.8,4.1,4.4):o.e(c,patl(),.32)
    for c in(4.75,5.05,5.35):o.e(c,tik(),1.0)
    o.e(5.95-.14,wh(),.22);o.e(7.5,TH(),.6);o.e(7.6,mars(.3,10),.14);o.e(7.75,motor(1.3),.15)
    for i in range(4):o.e(7.8+i*.25,patl(),.18)
    for i in range(16):
        o.e(max(0,9.0+i*.42-.3),isl(),.03);o.e(9.0+i*.42,patl(),.26)
    final(o,13.0);final(o,9.05);o.muzik(8.9,AK1,126);bitir(o)
