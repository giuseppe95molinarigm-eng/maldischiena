import json, sys
from PIL import Image, ImageDraw
import unicodedata, os
B={unicodedata.normalize('NFC',k):v for k,v in json.load(open('boxes.json')).items()}
FILES={unicodedata.normalize('NFC',f):f for f in os.listdir('ph')}
def box(name):
    name=unicodedata.normalize('NFC',name); b=B[name+'.jpg']; W,H=b['size']
    l=b['lm']; s=b['seg'] or l
    x0=min(l[0],s[0]); y0=min(l[1],s[1]); x1=max(l[2],s[2]); y1=max(l[3],s[3])
    return [max(0,x0)*W,max(0,y0)*H,min(1,x1)*W,min(1,y1)*H],W,H
def crop(name, aspect, pad=0.08, out=None, size=1200, bias=0.0, zoom=1.0):
    (x0,y0,x1,y1),W,H=box(name)
    bw,bh=x1-x0,y1-y0
    m=pad*max(bw,bh)
    x0-=m; x1+=m; y0-=m; y1+=m*0.7
    bw,bh=x1-x0,y1-y0
    cx,cy=(x0+x1)/2,(y0+y1)/2+bias*bh
    if bw/bh>aspect: h=bw/aspect; w=bw
    else: w=bh*aspect; h=bh
    w*=zoom; h*=zoom
    if w>W: w=W; h=w/aspect
    if h>H: h=H; w=h*aspect
    l=min(max(0,cx-w/2),W-w); t=min(max(0,cy-h/2),H-h)
    im=Image.open('ph/'+FILES[unicodedata.normalize('NFC',name)+'.jpg']).crop((int(l),int(t),int(l+w),int(t+h)))
    tw=size if aspect>=1 else int(size*aspect)
    im=im.resize((tw,int(tw/aspect)),Image.LANCZOS)
    if out: im.save(out,quality=88)
    return im
