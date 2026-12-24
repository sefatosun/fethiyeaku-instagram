from sesk import *
o=V('pazar',19.4);o.ses('2026-12-24',2.9,3.62,6.55);o.ses('2026-12-13',0,2.4,11.0);
import re
L=subprocess.run(['ffmpeg','-hide_banner','-i',__import__('glob').glob(R0+'2026-12-10/*.mp3')[0],'-af','silencedetect=n=-35dB:d=0.1','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall('silence_end: ([0-9.]+)',L)];b=[x for x in st if 19<x<21.5][-1];print('kesim',b);o.ses('2026-12-10',b-.05,21.98,14.35)
for i,f in enumerate((1568,1760,1568,2093,1976)):q=tt(.13);o.e(.15+i*.16+(i>2)*.25,np.sin(2*np.pi*(f+250*np.sin(2*np.pi*14*q))*q)*np.sin(np.pi*q/.13),.07)
for c in(1.7,3.7,6.3,7.4,10.7,14.1):o.e(c-.14,wh(),.22)
for c in(1.95,2.2,2.45):o.e(c,tik(),.6)
q=tt(.5);o.e(2.62,nm(np.sign(np.sin(2*np.pi*np.cumsum(300-260*q)/SR))*np.exp(-q*3)),.12)
o.e(3.7,fis(2.6,250,800),.12);
for i,f in enumerate((392,370,349,330)):o.e(4.0+i*.42,gir(.5 if i==3 else .36,f,f*.96)+.4*gir(.5 if i==3 else .36,f*2,f*1.92),.12)
o.e(6.35,pop(500),.3)
q=tt(.9);o.e(7.55,nm(bp(nz(.9),300,3000)*(np.sin(2*np.pi*22*q)>0)),.13);o.e(8.45,zil(1760,1),.2);o.e(8.6,zil(2217,1.2),.2);o.e(8.5,pop(420),.35)
for i,f in enumerate((784,988,1175,1568)):o.e(8.7+i*.08,zil(f,.8),.12)
for i in range(8):o.e(11.0+i*.25,tik(),.1)
o.e(13.3,zil(1568,.7),.16);final(o,16.2);o.ses('2026-12-25',26.5,28.0,8.65);o.muzik(6.35,AK1,120);o.yaz()
