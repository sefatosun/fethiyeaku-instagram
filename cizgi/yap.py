import sys,subprocess,json,pathlib,base64,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent;R0='/home/claude/fethiyeaku-instagram/'
AD=sys.argv.pop(1)
import wave
w=wave.open(str(D/f'{AD}_v.wav'));pcm=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)
q=w.getframerate()//30;e=[float(np.sqrt((pcm[i:i+q]**2).mean())) for i in range(0,len(pcm)-q,q)];m=np.percentile([x for x in e if x>300],88)
z=[min(1,x/m) for x in e]
rng=np.random.default_rng(3)
g=rng.normal(0,1,(1920,1080));b=np.asarray(Image.fromarray(rng.normal(0,1,(48,27)).astype('f')).resize((1080,1920),3));b2=np.asarray(Image.fromarray(rng.normal(0,1,(240,135)).astype('f')).resize((1080,1920),3))
k=np.clip(247+g*6+b*3.5+b2*3,0,255);Image.fromarray(np.stack([k,k*.985,k*.94],-1).astype('uint8')).save(D/'kagit.png')
def gr(i,*c):return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">'+''.join(f'<stop offset="{o}" stop-color="{x}"/>' for o,x in c)+'</linearGradient>'
def pr(i,c):return f'<radialGradient id="pr_{i}"><stop offset="0" stop-color="{c}" stop-opacity=".9"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
defs='<defs>'+gr('gGece',(0,'#141d40'),(.7,'#38406f'))+gr('gSabah',(0,'#8fc2c4'),(.55,'#f6d8a0'))+gr('gKis',(0,'#8fb0cc'),(.55,'#e3e6e4'))+gr('gGun',(0,'#5fb0c0'),(.55,'#e6ecc4'))+'<linearGradient id="gFar"><stop offset="0" stop-color="#fff2a8" stop-opacity=".85"/><stop offset="1" stop-color="#fff2a8" stop-opacity="0"/></linearGradient><radialGradient id="yanak"><stop offset="0" stop-color="#e2553f" stop-opacity=".5"/><stop offset="1" stop-color="#e2553f" stop-opacity="0"/></radialGradient>'+pr('ay','#9fb0e6')+pr('sari','#ffdf86')+pr('kir','#ff5a3c')+'<filter id="el" x="0" y="0" width="1080" height="1920" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".013" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="9" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
logo=pathlib.Path(R0+'assets/logo-fethiyeaku.png').as_uri()
(D/f'{AD}.html').write_text(f'''<meta charset=utf8><style>body{{margin:0;background:#000}}svg,div{{position:absolute;left:0;top:0}}.k{{width:1080px;height:1920px;background:url(kagit.png);mix-blend-mode:multiply}}.v{{width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 45%,transparent 55%,rgba(40,12,20,.42))}}</style>
<svg width=1080 height=1920>{defs}<g id=d></g></svg><div class=k></div><div class=v></div><svg width=1080 height=1920><g id=u></g></svg><script>window.ZARF={json.dumps(z)};window.LOGO="{logo}"</script><script src=cizim.js></script><script src=sahne.js></script>{'' if AD=='far' else f'<script src={AD}.js></script>'}''')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920});pg.on('pageerror',lambda e:print('HATA',e));pg.goto((D/f'{AD}.html').as_uri());pg.evaluate('document.fonts.ready')
    pg.evaluate('''async()=>{window.__k=[];const u=new Set();for(let t=0;t<SURE;t+=.5){ciz(t);document.querySelectorAll('image').forEach(i=>u.add(i.href.baseVal))}
      for(const x of u){const i=new Image();i.src=x;await i.decode();i.style.cssText='position:absolute;left:-9999px';document.body.appendChild(i);__k.push(i)}}''');pg.wait_for_timeout(400)
    if sys.argv[1]=='kare':
        fs=[]
        for t in sys.argv[2].split(','):pg.evaluate('t=>ciz(t)',float(t));f=D/f'{AD}_{t}.jpg';pg.screenshot(path=str(f),type='jpeg',quality=90);fs.append(Image.open(f).resize((432,768)))
        n=min(5,len(fs));s=Image.new('RGB',(432*n,768*((len(fs)+n-1)//n)));[s.paste(f,(432*(i%n),768*(i//n))) for i,f in enumerate(fs)];s.save(D/f'{AD}_sheet.jpg',quality=88)
    elif sys.argv[1]=='kapak':pg.evaluate('kapak()');pg.screenshot(path=sys.argv[2],type='jpeg',quality=92)
    else:
        a,c=int(sys.argv[3]),int(sys.argv[4]);ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
        for i in range(a,c):pg.evaluate('t=>ciz(t)',i/30+1e-4);ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
        ff.stdin.close();print('bitti',ff.wait())
