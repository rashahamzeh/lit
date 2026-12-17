# Strong pink removal for hero images: neutral surfaces go to a clean warm-neutral,
# every pink/magenta/mauve hue is desaturated; skin (hue ~40-75 deg in Lab) is kept.
import numpy as np,sys
from PIL import Image
from skimage import color
def fix(a):
    L=color.rgb2lab(a); A=L[...,1]; B=L[...,2]
    C=np.hypot(A,B); h=np.degrees(np.arctan2(B,A))%360
    # 1) low-chroma surfaces (walls, chairs, shelves): kill red/magenta axis
    low=np.clip((22-C)/10,0,1)
    A[:]=A*(1-low)+np.minimum(A,-0.5)*low
    # 2) pink / magenta / mauve hues anywhere: 280..360..38 deg
    d=np.abs(((h-339)+180)%360-180)          # distance from 339 deg
    w=np.clip(1-(d-45)/14,0,1)                # full inside +-45 deg, fade to 0 by +-59
    A[:]=A*(1-w)+np.minimum(A,0)*w
    B[:]=B+w*np.clip(L[...,1],0,None)*0
    return np.clip(color.lab2rgb(L),0,1)
for f in sys.argv[1:]:
    a=np.asarray(Image.open(f).convert('RGB')).astype(float)/255
    Image.fromarray((fix(a)*255+.5).astype(np.uint8)).save(f,quality=93); print('fixed',f)
