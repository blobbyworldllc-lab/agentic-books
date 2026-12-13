"""Clean Gemini 1752x2336 JPEGs to pure 1-bit B/W 300 DPI PNGs. Usage: process_full.py <page_no> <src.jpeg>"""
import sys
from PIL import Image
import numpy as np
from scipy import ndimage as ndi
n=int(sys.argv[1]); src=sys.argv[2]
im=Image.open(src).convert("L")
a=np.array(im)
bw=a<150                      # True = ink
lab,k=ndi.label(bw)           # remove specks smaller than 60 px
if k:
    sizes=ndi.sum(bw,lab,range(1,k+1))
    for i,s in enumerate(sizes,1):
        if s<60: bw[lab==i]=False
out=Image.fromarray(((~bw)*255).astype("uint8")).convert("1")
out.save(f"art/pages/p{n:02d}.png",dpi=(300,300))
print(n,im.size,"ink%%=%.1f"%(100*bw.mean()),"specks removed" )
