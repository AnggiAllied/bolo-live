import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
for c in('bolo','cewek'):
    for l in('extra','eyes','mouth'):
        im=Image.open(f'../bolo-kit/tex/{c}_atlas_{l}.png').convert('RGBA'); w,h=im.size; a=np.asarray(im).astype(np.float32); al=a[...,3]/255
        p=a[...,:3]*al[...,None]; g=gaussian_filter(al,6)+1e-4
        col=np.stack([gaussian_filter(p[...,i],6)/g for i in range(3)],-1); m=al<.5
        a[...,:3][m]=np.clip(col,0,255)[m]; q=Image.fromarray(a.astype(np.uint8)); q=q.resize((w*3//4,h*3//4),Image.LANCZOS); q.save(f'web/model/{c}_{l}.png'); print(c,l,q.size)
Image.open('../bolo-kit/tex/logo_b.png').save('web/model/logo_b.png')
