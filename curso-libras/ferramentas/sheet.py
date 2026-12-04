import sys,glob,os
from PIL import Image,ImageDraw
d=sys.argv[1];names=sys.argv[3:] or sorted(os.path.basename(f)[:-4] for f in glob.glob(d+'/*.png'))
n=len(names);cols=6;s=260
c=Image.new('RGB',(cols*s,((n+cols-1)//cols)*s),'white');dr=ImageDraw.Draw(c)
for i,k in enumerate(names):
    c.paste(Image.open(f'{d}/{k}.png').resize((s,s)),((i%cols)*s,(i//cols)*s));dr.text(((i%cols)*s+6,(i//cols)*s+4),k,fill='red')
c.save(sys.argv[2])
