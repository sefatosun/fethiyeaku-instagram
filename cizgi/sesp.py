from sesk import *
def ortak(o):
    for c in(4.7,10.3,12.35,14.55,16.05,17.5,19.5,22,26.8):o.e(c-.14,wh(),.22)
    for i in range(9):o.e(.27+i*.09,pop(300+i*35),.16)
    for i in range(14):o.e(6.6+i*.143,tik(),.13)
    o.e(8.6,zil(1568,1),.16);o.e(8.7,zil(2093,1),.12)
    q=tt(.3);TH=nm(np.sin(2*np.pi*70*q)*np.exp(-q*20)+.4*bp(nz(.3),300,2500)*np.exp(-q*45))
    for a in(10.3,12.35,14.55,16.05,17.5):o.e(a+.08,wh(.5),.08);o.e(a+.76,TH,.6);o.e(a+.86,zil(1318,.6),.1)
    o.e(11.15,mars(.35,9),.12);o.e(11.45,motor(.85),.13);o.e(13.2,motor(1.3),.10)
    q=tt(.5);o.e(15.5,nm(sum(np.sign(np.sin(2*np.pi*f*q)) for f in(233,294,349)))*np.minimum(1,(.5-q)*12),.09)
    for i in range(4):o.e(16.95+i*.14,gir(.09,1100,1100),.09)
    o.e(17.5,fis(2,150,700),.09)
    q=tt(.7);o.e(18.5,nm(np.sign(np.sin(2*np.pi*160*q))+np.sin(2*np.pi*240*q))*np.minimum(1,(.7-q)*8),.09)
    for i in range(4):o.e(19.6+i*.17,pop(360+i*60),.3);o.e(20.5+i*.12,zil(1047*(1.122**i),.4),.1)
    final(o,28.1);o.muzik(.1,AK1,116)
g='procharge_efb_arsiv'
o=V('prochargeb',31);o.ses(g,0,2.25,.75);o.ses(g,5.85,11.55,21.4);o.ses(g,11.7,14.0,26.95);ortak(o);o.yaz()
if len(sys.argv)>1:
    g=sys.argv[1];o=V('procharge',31)
    for a,b,t in((.05,3.95,.6),(4.42,9.95,4.8),(10.30,11.62,10.5),(11.74,13.4,12.5),(13.58,15.62,14.7),(15.74,16.72,17.75),(16.86,18.9,19.7),(19.02,23.64,22.1),(23.74,26.5,26.9)):o.ses(g,a,b,t)
    ortak(o);o.yaz()
