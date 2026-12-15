import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
FS='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
def text_in(im, box, txt, font, size, fill, bg):
    d=ImageDraw.Draw(im); d.rectangle(box, fill=bg)
    f=ImageFont.truetype(font,size)
    w=d.textlength(txt,font=f); cx=(box[0]+box[2])/2; cy=(box[1]+box[3])/2
    d.text((cx-w/2,cy),txt,font=f,fill=fill,anchor='lm')
# p20: rettilineizzazione
im=Image.open('fig/p20_1.jpg').convert('RGB')
col=(232,116,38); bg=im.getpixel((520,100))
# find exact orange colour
a=np.asarray(im)[88:114,545:740].reshape(-1,3); o=a[(a[:,0]>200)&(a[:,1]<160)]; col=tuple(int(x) for x in np.median(o,axis=0))
text_in(im,(515,86,785,115),"(RETTILINEIZZAZIONE)",FB,16.5,col,bg)
im.save('fig/p20_1_v3.jpg',quality=93)
# p21: anteroversione
im=Image.open('fig/p21_1.jpg').convert('RGB')
red=im.getpixel((730,75)); 
text_in(im,(722,66,1045,86),"(ANTEROVERSIONE DEL BACINO)",FS,12.5,(255,255,255),red)
a=np.asarray(im)[292:306,862:1010].reshape(-1,3); r=a[(a[:,0]>150)&(a[:,1]<90)]; rc=tuple(int(x) for x in np.median(r,axis=0))
text_in(im,(845,289,1030,308),"ANTEROVERSIONE DEL BACINO",FB,10.5,rc,im.getpixel((840,298)))
d=ImageDraw.Draw(im); bgw=im.getpixel((1040,380))
d.rectangle((981,390,1052,405),fill=bgw)
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Regular.otf',10)
d.text((983,391),"Anteroversione:",font=f,fill=(45,45,45))
im.save('fig/p21_1_v3.jpg',quality=93)
# p31: move arrow of 'lombare appiattita' lower
img=cv2.imread('fig/p31_1.jpg')
mask=np.zeros(img.shape[:2],np.uint8)
cv2.line(mask,(396,354),(478,403),255,7); cv2.circle(mask,(477,402),9,255,-1)
img=cv2.inpaint(img,mask,6,cv2.INPAINT_TELEA)
cv2.line(img,(398,356),(470,548),(235,235,235),2,cv2.LINE_AA)
cv2.circle(img,(470,548),5,(235,235,235),-1,cv2.LINE_AA)
cv2.imwrite('fig/p31_1_v3.jpg',img,[cv2.IMWRITE_JPEG_QUALITY,93])
# p58: remove circle
im=Image.open('fig/p58_1.jpg').convert('RGB'); d=ImageDraw.Draw(im)
bg=im.getpixel((1750,1000)); d.rectangle((1395,925,1720,1192),fill=bg)
im.save('fig/p58_1_v3.jpg',quality=93)
# p41: skeleton row in increasing curvature (swap 2<->3 and 4<->5), keeping column colours
import colorsys
im=Image.open('fig/p41_scoliosi.jpg').convert('RGB')
A=np.asarray(im).astype(np.float32)/255
y0,y1=488,738
cols={2:(295,515),3:(562,782),4:(842,1062),5:(1110,1330)}
def tile(c): x0,x1=cols[c]; return A[y0:y1,x0:x1].copy()
def linecolor(t):
    import cv2
    hsv=cv2.cvtColor((t*255).astype(np.uint8),cv2.COLOR_RGB2HSV)
    m=(hsv[...,1]>140)&(hsv[...,2]>110)
    return m,hsv
import cv2
def recolor(t, ref):
    m,hsv=linecolor(t); mr,hr=linecolor(ref)
    target=np.median(hr[mr],axis=0)
    hsv[m,0]=target[0]; hsv[m,1]=np.clip(hsv[m,1]*0+target[1],0,255); hsv[m,2]=np.clip(hsv[m,2]*0+target[2],0,255)
    return cv2.cvtColor(hsv,cv2.COLOR_HSV2RGB).astype(np.float32)/255
T={c:tile(c) for c in cols}
B=A.copy()
for a,b in [(2,3),(3,2),(4,5),(5,4)]:
    x0,x1=cols[a]
    B[y0:y1,x0:x1]=recolor(T[b],T[a])
Image.fromarray((B*255).astype(np.uint8)).save('fig/p41_scoliosi_v3.jpg',quality=93)
