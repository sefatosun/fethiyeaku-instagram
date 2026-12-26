from PIL import Image,ImageDraw,ImageFilter
import numpy as np,glob,os
from scipy import ndimage as nd
R='/home/claude/fethiyeaku-instagram/assets/'
M={'be60':'site-bosch-s4e-efb-60','ba60':'site-bosch-s5a-agm-60','ve60':'site-varta-dynamic-efb-60-n60','va60':'site-varta-dynamic-agm-60-a8','bs60':'site-bosch-s4-60'}
for k,v in M.items():
    im=Image.open(R+f'site/{v}.jpg').convert('RGB');a=np.asarray(im).astype(int);th=253
    h0=a.shape[0];yy=np.where((a.min(2)<th).any(1))[0];T=np.full(a.shape[:2],th);
    w=(a.min(2)>=T)&(a.max(2)-a.min(2)<4);l,n=nd.label(w);ed=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);ed.discard(0)
    fg=~np.isin(l,list(ed));fg=nd.binary_opening(fg,iterations=1)
    l,n=nd.label(fg);s=nd.sum(fg,l,range(1,n+1));fg=l==1+int(np.argmax(s));fg=nd.binary_fill_holes(fg)
    A=Image.fromarray((fg*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2));im.putalpha(A)
    ys,xs=np.where(fg);im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1));im=im.resize((620,int(im.height*620/im.width)),1)
    W,H=im.size;p=14;c=Image.new('RGBA',(W+2*p,H+2*p));m=Image.new('L',c.size);m.paste(im.split()[3],(p,p));o=m.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(1.5))
    c.paste(Image.new('RGBA',c.size,(42,26,23,255)),(0,0),o);c.alpha_composite(im,(p,p));c.save(f'pc/{k}.png');print(k,c.size)
