"""Makes the page's frames from the page's previous frames (rover/N.jpg on the gh-pages branch before this rebuild: 1536x1152 JPEGs on
white; the original renders are not in the repository). Each frame is cut to one box, the same for all 360 so they line up: the
box the rover and its parts ever occupy, widened to a 48-pixel grid so that every size below comes out in whole pixels.

  size   picture      as wide as a whole frame of   used
  f/s    625x600       800                          first, for every picture, so the rover can be turned at once
  f/m    900x864      1152                          the working size on phones
  f/l    1200x1152    1536  (the previous frames)   the working size on larger screens: the previous frames' own pixels, not resized

    python3 tools/encode.py <folder of N.jpg> <site folder>
"""
import os, sys
from PIL import Image
from multiprocessing import Pool
SRC=sys.argv[1]; OUT=sys.argv[2]
BOX=(192,0,1392,1152)                        # of 1536x1152. The rover's own box over all 360 frames is (207,18)-(1347,1144)
SIZES=(('s',(625,600),80),('m',(900,864),84),('l',(1200,1152),90))
def one(n):
    c=Image.open(f'{SRC}/{n}.jpg').convert('RGB').crop(BOX)
    for k,size,q in SIZES: (c if size==c.size else c.resize(size,Image.LANCZOS)).save(f'{OUT}/f/{k}/{n}.webp',format='WEBP',quality=q,method=6)
    return n
if __name__=='__main__':
    for k,_,_ in SIZES: os.makedirs(f'{OUT}/f/{k}',exist_ok=True)
    with Pool(2) as p:
        for k,n in enumerate(p.imap_unordered(one,range(1,361),chunksize=4)):
            if k%120==119: print(k+1,flush=True)
    for k,_,_ in SIZES:
        s=[os.path.getsize(f'{OUT}/f/{k}/{n}.webp') for n in range(1,361)]; print(k,'total %.1f MB, mean %.1f KB, max %.1f KB'%(sum(s)/1e6,sum(s)/360/1e3,max(s)/1e3))
