# npy linear → webp sRGB dengan lengkung filmik lembut + nyah-hingar
import numpy as np,cv2,sys
A='./'
for n,e in(('pulau_siang',1.18),('pulau_malam',1.9),('bilik_siang',.95),('bilik_malam',2.1)):
    try: x=np.load(f'{n}.npy')*e
    except Exception as q: print(q);continue
    x=np.clip(x,0,None).astype(np.float32); x=x*(2.51*x*.6+.03)/(x*(2.43*x*.6+.59)*1+.14)*1.0 if 0 else (x*(1+x/9))/(1+x*.62)
    s=np.clip(np.where(x<.0031308,12.92*x,1.055*np.power(np.maximum(x,1e-6),1/2.4)-.055),0,1); i=(s*255+.5).astype(np.uint8)[:,:,::-1].copy()
    i=cv2.fastNlMeansDenoisingColored(i,None,3,4,5,11) if i.shape[0]>600 else i
    cv2.imwrite(A+n.replace('_','-')+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,88]); print(n,i.shape)
