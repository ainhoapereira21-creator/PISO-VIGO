import numpy as np, sys
from PIL import Image
from scipy.ndimage import gaussian_filter as G
W,H=3755,2775
name,r,g,b=sys.argv[1],*map(int,sys.argv[2:5])
rng=np.random.default_rng(3)
fib=G(rng.normal(0,1,(H,W)),(0.6,3))*1.2+G(rng.normal(0,1,(H,W)),(3,0.6))*1.2
cloud=G(rng.normal(0,1,(H//8,W//8)),18); cloud=np.kron(cloud/cloud.std(),np.ones((8,8))); cloud=np.pad(cloud,((0,8),(0,8)),mode="edge")[:H,:W]
grain=rng.normal(0,1,(H,W))
n=fib*2.2+cloud*3.0+grain*1.4
yy,xx=np.mgrid[0:H,0:W]
vig=1-0.025*((((xx-W*0.75)/W)**2+((yy-H*0.45)/H)**2)*4)
img=np.array([r,g,b],float)[None,None,:]*vig[...,None]+n[...,None]
Image.fromarray(np.clip(img,0,255).astype(np.uint8)).save(name,quality=93,dpi=(300,300))
