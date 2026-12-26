from sesk import *
import glob,os
def TH():q=tt(.3);return nm(np.sin(2*np.pi*70*q)*np.exp(-q*20)+.4*bp(nz(.3),300,2500)*np.exp(-q*45))
def patl():q=tt(1.1);return nm(np.sin(2*np.pi*np.cumsum(90*np.exp(-q*4)+38)/SR)*np.exp(-q*5)+.5*bp(nz(1.1),400,6000)*np.exp(-q*4)*(rg.random(len(q))>.35))
def isl():q=tt(.4);return np.sin(2*np.pi*np.cumsum(700+1500*q/.4)/SR)*np.sin(np.pi*q/.4)
def KW(o,f):  # ses yoksa ağız hareketi için kelime zarfı
    import json
    return json.load(open(f))
def var(g):return bool(glob.glob(R0+g+'/*.mp3'))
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
    o=V('marsses',26.4);parca(o,'2026-12-30m',[(0,2.95,0),(3.36,5.92,4.0),(6.46,10.2,7.2),(10.36,13.3,12.4),(13.48,17.75,16.5),(18.1,20.88,21.0)],'mars_w.json')
    for c in(.2,.5,.82,1.12):o.e(c,tik(),.45)
    for c in(3.0,6.6,11.0,15.4,20.95):o.e(c-.14,wh(),.2)
    for c in(3.05,3.32,3.59):o.e(c,tik(),1.0)
    o.e(6.75,tik(),1.1);o.e(6.75,TH(),.35);o.e(11.05,mars(1.3,3.2),.42);o.e(15.45,mars(1.0,11),.40)
    for c in(5.55,14.1):o.e(c,gir(.4,330,200),.14)
    for c in(19.0,21.9):o.e(c,zil(1568,.8),.16)
    final(o,23.9);o.muzik(3.9,AK2,108);bitir(o)
if 'yol5' in W:
    o=V('yol5',16);g='2026-12-29';o.ses(g,0,2.25,.05);o.ses(g,2.6,3.85,2.62);o.ses(g,4.1,7.3,4.9);o.ses(g,7.4,9.58,8.4);o.ses(g,9.98,11.98,11.0)
    o.e(0,fis(2.6),.07);o.e(.1,motor(2.3),.06)
    for c in(2.55,4.85,5.95,6.9,8.3,10.95):o.e(c-.14,wh(),.2)
    for c in(3.1,5.4,6.5,7.45,8.9):o.e(c,zil(1318,.5),.13);o.e(c,zil(1760,.5),.09)
    for i in range(4):o.e(4.95+i*.25,fis(.18,1500,6000),.07)
    for c in(6.0,6.35,6.7):o.e(c,fis(.3,600,2500),.10)
    o.e(7.05,tik(),.6);o.e(8.75,TH(),.45);o.e(10.95,motor(2.6),.12)
    for i in range(5):o.e(11.1+i*.12,pop(420+i*60),.2)
    q=tt(.35);o.e(13.0,nm(np.sign(np.sin(2*np.pi*370*q))+np.sign(np.sin(2*np.pi*466*q)))*np.minimum(1,(.35-q)*14),.07);final(o,13.2);o.muzik(.05,AK1,124);bitir(o)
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
