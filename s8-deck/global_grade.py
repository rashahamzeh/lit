# Global-only grade (no per-pixel hue edits): white balance, contrast, saturation,
# colour-noise smoothing, then one global Lab shift that puts walls/chairs at neutral.
import numpy as np,sys
from PIL import Image
from skimage import color
from scipy.ndimage import gaussian_filter, median_filter
def stretch(a,lo,hi):
    l=np.percentile(a,lo);h=np.percentile(a,hi);return np.clip((a-l)/(h-l),0,1)
def grade(a,log):
    if log:
        a=stretch(a,0.3,99.7)
        lum=a.mean(2);ch=a.max(2)-a.min(2);m=(lum>0.35)&(ch<0.12)
        me=np.array([a[...,c][m].mean() for c in range(3)]);a=np.clip(a*(me.mean()/me),0,1)
        a=np.clip(0.5+(a-0.5)*1.25,0,1)**1.15
    L=color.rgb2lab(a)
    for c in (1,2): L[...,c]=gaussian_filter(median_filter(L[...,c],5),1.5)
    C=np.hypot(L[...,1],L[...,2]);h=np.degrees(np.arctan2(L[...,2],L[...,1]))%360
    neutral=(L[...,0]>50)&(C<14)&~((h>15)&(h<80)&(C>6))
    L[...,1]-=L[...,1][neutral].mean()+1.0       # neutrals sit just on the green side: no pink
    L[...,1]*=1.15 if log else 1.0; L[...,2]*=1.15 if log else 1.0
    return np.clip(color.lab2rgb(L),0,1)
src,dst,log=sys.argv[1],sys.argv[2],sys.argv[3]=='log'
a=np.asarray(Image.open(src).convert('RGB')).astype(float)/255
Image.fromarray((grade(a,log)*255+.5).astype(np.uint8)).save(dst,quality=93)
L=color.rgb2lab(np.asarray(Image.open(dst)).astype(float)/255);C=np.hypot(L[...,1],L[...,2])
print(dst,'neutral a* %+.2f'%L[...,1][(L[...,0]>55)&(C<12)].mean())
