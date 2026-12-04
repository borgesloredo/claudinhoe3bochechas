import sys,glob,os
from PIL import Image,ImageChops
src,dst=sys.argv[1],sys.argv[2];os.makedirs(dst,exist_ok=True)
for f in glob.glob(src+'/*.png'):
    im=Image.open(f).convert('RGB');bb=ImageChops.difference(im,Image.new('RGB',im.size,'white')).getbbox()
    c=im.crop(bb);s=int(max(c.size)*1.12);o=Image.new('RGB',(s,s),'white');o.paste(c,((s-c.size[0])//2,(s-c.size[1])//2));o.resize((520,520),Image.LANCZOS).save(os.path.join(dst,os.path.basename(f)))
