import numpy as np
from PIL import Image
def arrow_cols(a):
    b=a.astype(int)
    g=(b[...,1]>80)&(b[...,1]-b[...,0]>40)&(b[...,1]-b[...,2]>30)
    cs=g.sum(0)
    xs=np.where(cs>4)[0]
    runs=[]; 
    for x in xs:
        if runs and x-runs[-1][1]<=3: runs[-1][1]=x
        else: runs.append([x,x])
    return [r for r in runs if r[1]-r[0]>=8], g
def split(src, box, n, out_prefix, pad=2):
    im=Image.open(src).convert('RGB').crop(box); a=np.asarray(im).copy()
    runs,g=arrow_cols(a)
    # keep runs that look like arrows between cards: choose n-1 runs best spread
    if len(runs)>n-1:
        W=a.shape[1]; targets=[W*(k+1)/n for k in range(n-1)]
        runs=[min(runs,key=lambda r:abs((r[0]+r[1])/2-t)) for t in targets]
    cuts=[0]+[ (r[0]+r[1])//2 for r in runs]+[a.shape[1]]
    for r in runs:
        x0,x1=max(0,r[0]-3),r[1]+4
        sub=a[:,x0:x1]; m=g[:,x0:x1]
        sub[m]=(255,255,255)
        # soften anti-aliased edge
        a[:,x0:x1]=sub
    files=[]
    for i in range(n):
        p=Image.fromarray(a[:,cuts[i]:cuts[i+1]])
        f=f"{out_prefix}{i+1}.jpg"; p.save(f,quality=92); files.append(f)
    return files, runs
def crop(src, box, out):
    Image.open(src).convert('RGB').crop(box).save(out,quality=92); return out
if __name__=="__main__":
    S={}
    S['st_seq']=split('fig/p88_1.jpg',(18,392,1400,676),5,'fig/l3_stacco_')
    S['st_var']=split('fig/p88_1.jpg',(22,748,1080,935),4,'fig/l3_stacco_v')
    S['sq_seq']=split('fig/p89_1.jpg',(18,450,1382,835),5,'fig/l3_squat_')
    crop('fig/p89_1.jpg',(22,893,478,1105),'fig/l3_squat_v1.jpg'); crop('fig/p89_1.jpg',(478,893,932,1105),'fig/l3_squat_v2.jpg')
    S['fa_seq']=split('fig/p90_1.jpg',(16,474,1378,840),5,'fig/l3_farmer_')
    S['fa_var']=split('fig/p90_1.jpg',(292,895,872,1105),3,'fig/l3_farmer_v')
    S['su_seq']=split('fig/p91_1.jpg',(20,445,1378,810),5,'fig/l3_step_')
    crop('fig/p91_1.jpg',(24,868,300,1105),'fig/l3_step_v1.jpg'); crop('fig/p91_1.jpg',(300,868,580,1105),'fig/l3_step_v2.jpg'); crop('fig/p91_1.jpg',(580,868,870,1105),'fig/l3_step_v3.jpg')
    S['pa_seq']=split('fig/p92_1.jpg',(18,438,1402,748),5,'fig/l3_pallof_')
    crop('fig/p92_1.jpg',(242,768,530,942),'fig/l3_pallof_v1.jpg'); crop('fig/p92_1.jpg',(530,768,830,942),'fig/l3_pallof_v2.jpg'); crop('fig/p92_1.jpg',(830,768,1142,942),'fig/l3_pallof_v3.jpg')
    for k,v in S.items(): print(k,v[1])
