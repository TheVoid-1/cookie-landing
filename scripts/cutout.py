# Cut-out of Pexels 31116124: isnet (rembg) mask, GrabCut refine, foreground decontamination.
# Run from a folder holding crop.png (region 1100,2400,4000,5200 of the original) and mask.png (isnet mask).
from PIL import Image; import numpy as np, cv2
from pymatting import estimate_foreground_ml
rgb=np.array(Image.open('crop.png').convert('RGB'))
m=np.array(Image.open('mask.png'))
# refine at full res with GrabCut inside a band around the net's mask
k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
core=cv2.erode((m>128).astype(np.uint8),k(28)); out=cv2.dilate((m>128).astype(np.uint8),k(30))
gm=np.full(m.shape,cv2.GC_BGD,np.uint8)
gm[out>0]=cv2.GC_PR_BGD; gm[m>128]=cv2.GC_PR_FGD; gm[core>0]=cv2.GC_FGD
lab=cv2.cvtColor(rgb,cv2.COLOR_RGB2BGR)
bg=np.zeros((1,65)); fg=np.zeros((1,65))
cv2.grabCut(lab,gm,None,bg,fg,4,cv2.GC_INIT_WITH_MASK)
b=((gm==cv2.GC_FGD)|(gm==cv2.GC_PR_FGD)).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(b); b=(l==1+st[1:,4].argmax()).astype(np.uint8)
# fill holes
ff=b.copy(); cv2.floodFill(ff,np.zeros((b.shape[0]+2,b.shape[1]+2),np.uint8),(0,0),1); b=b|(1-ff)
b=cv2.morphologyEx(b,cv2.MORPH_OPEN,k(2))
b=cv2.erode(b,k(2))
a=cv2.GaussianBlur(b.astype(np.float32),(0,0),1.3)
a=np.clip((a-0.5)*1.5+0.5,0,1)
F=estimate_foreground_ml(rgb/255.0,a.astype(np.float64))
F=(np.clip(F,0,1)*255).astype(np.uint8)
ys,xs=np.where(a>0.01); p=6
x0,x1,y0,y1=xs.min()-p,xs.max()+p,ys.min()-p,ys.max()+p
rgba=np.dstack([F,(a*255).astype(np.uint8)])[y0:y1,x0:x1]
Image.fromarray(rgba,'RGBA').save('cookie.png'); print(rgba.shape)
# proofs
for name,col in (('dark',(43,22,14)),('light',(250,214,110))):
    bgim=Image.new('RGBA',(rgba.shape[1],rgba.shape[0]),col+(255,))
    bgim.alpha_composite(Image.fromarray(rgba,'RGBA'))
    bgim.convert('RGB').save(f'proof-{name}.png')
