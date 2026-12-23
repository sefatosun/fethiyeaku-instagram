from PIL import Image,ImageDraw,ImageFilter
import numpy as np,glob,os
from scipy import ndimage as nd
R='/home/claude/fethiyeaku-instagram/assets/'
M={'b50':'50-ah','b60':'60-ah','b75':'75-ah','b80':'80-ah-alcak','b100':'100-ah','b105':'105-ah-yuksek-tip','a115':'agir-hizmet-115-ah','a165':'agir-hizmet-165-ah','e60':'efb-60-ah','e70':'efb-70-ah','m135':'marin-135-ah-tam-kapali','m180':'marin-180-ah-tam-kapali-marin','m225':'marin-225-ah-tam-kapali-marin'}
for k,v in M.items():
    im=Image.open(R+f'site/pc-{v}.jpg').convert('RGB');a=np.asarray(im).astype(int);th=247 if k[0]=='m' else 232
    h0=a.shape[0];yy=np.where((a.min(2)<th).any(1))[0];T=np.full(a.shape[:2],th);T[int(yy.min()+(yy.max()-yy.min())*.82):]=222 if k[0]=='m' else 95
    w=(a.min(2)>=T)&(a.max(2)-a.min(2)<14);l,n=nd.label(w);ed=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);ed.discard(0)
    fg=~np.isin(l,list(ed));fg=nd.binary_opening(fg,iterations=4)
    l,n=nd.label(fg);s=nd.sum(fg,l,range(1,n+1));fg=l==1+int(np.argmax(s));fg=nd.binary_fill_holes(fg)
    A=Image.fromarray((fg*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2));im.putalpha(A)
    ys,xs=np.where(fg);im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1));im=im.resize((620,int(im.height*620/im.width)),1)
    W,H=im.size;p=14;c=Image.new('RGBA',(W+2*p,H+2*p));m=Image.new('L',c.size);m.paste(im.split()[3],(p,p));o=m.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1.5))
    c.paste(Image.new('RGBA',c.size,(42,26,23,255)),(0,0),o);c.alpha_composite(im,(p,p));c.save(f'pc/{k}.png');print(k,c.size)
l=Image.open(R+'logo-procharge.png');print('logo',l.size,l.mode,l.convert('RGBA').getextrema())
fs=sorted(glob.glob('pc/*.png'));s=Image.new('RGB',(1500,900),(79,128,120))
for i,f in enumerate(fs+[R+'logo-procharge.png']):
    x=Image.open(f).convert('RGBA');x.thumbnail((290,280));s.paste(x,(5+(i%5)*300,5+(i//5)*300),x)
s.save('pcs.jpg')
