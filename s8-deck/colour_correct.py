import numpy as np, glob, os, colorsys
from PIL import Image, ImageEnhance
def stretch(a,lo,hi):
    l=np.percentile(a,lo); h=np.percentile(a,hi); return np.clip((a-l)/(h-l),0,1)
def wb(a,s):
    lum=a.mean(2); m=(lum>0.15)&(lum<0.85)
    me=np.array([a[...,c][m].mean() for c in range(3)]); g=me.mean()
    return np.clip(a*(1+s*(g/me-1)),0,1)
def neutral_wb(a):
    # neutralise near-neutral pixels (walls, white chairs): make their R,G,B equal
    lum=a.mean(2); ch=a.max(2)-a.min(2)
    m=(lum>0.35)&(lum<0.97)&(ch<0.12)
    if m.sum()<2000: m=(lum>0.25)&(ch<0.18)
    me=np.array([a[...,c][m].mean() for c in range(3)])
    return np.clip(a*(me.mean()/me),0,1)
def kill_magenta(a, amount=0.85):
    # desaturate pink/magenta hues (about 290-350 deg); skin (0-45) untouched
    mx=a.max(2); mn=a.min(2); d=mx-mn+1e-6
    r,g,b=a[...,0],a[...,1],a[...,2]
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
    w=np.clip(1-np.abs(h-322)/32,0,1)*np.clip(d/0.04,0,1)*amount
    gray=a.mean(2,keepdims=True)
    return np.clip(a+(gray-a)*w[...,None],0,1)
def bias(a):
    lum=a.mean(2); ch=a.max(2)-a.min(2); m=(lum>0.3)&(ch<0.15)
    return 255*(a[...,1][m].mean()-(a[...,0][m].mean()+a[...,2][m].mean())/2)
for f in sorted(glob.glob('raw_frames/*.png')):
    n=os.path.basename(f); log=n.split('_')[0] in ('nas','nakache','luca')
    a=np.asarray(Image.open(f).convert('RGB')).astype(np.float32)/255
    if log:
        a=stretch(a,0.3,99.7); a=wb(a,0.6); a=neutral_wb(a)
        a=np.clip(0.5+(a-0.5)*1.25,0,1)**1.15; sat=1.35
    else:
        a=stretch(a,0.1,99.9); a=neutral_wb(a); sat=1.0
    a=kill_magenta(a)
    im=ImageEnhance.Color(Image.fromarray((a*255).astype(np.uint8))).enhance(sat)
    o=np.asarray(im).astype(np.float32)/255
    o=kill_magenta(o,0.6)
    Image.fromarray((o*255).astype(np.uint8)).save('cc/'+n.replace('.png','.jpg'),quality=92)
    print(f"{n:24s} neutral G-(R+B)/2 = {bias(o):+.1f}")
