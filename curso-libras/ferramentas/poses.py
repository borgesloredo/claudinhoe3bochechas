"""Biblioteca de configurações de mão (poses do modelo 3D)."""
import json,sys
F={'i':'index-finger','m':'middle-finger','r':'ring-finger','p':'pinky-finger'}
ST={'E':(0,0,0),'C':(-85,-95,-60),'H':(-5,-95,-70),'B':(-85,0,0),'R':(-35,-45,-30),
 'K':(-25,-105,-70),'O':(-55,-55,-35),'D':(-60,-50,-30),'F':(-50,-20,-10),'h':(-45,-90,-60)}
TH={'out':((25,0,0),(0,0,0),(0,0,0)),
 'side':((-32,8,0),(8,0,0),(0,0,0)),
 'across':((-55,30,0),(-20,0,0),(-30,0,0)),
 'over':((-45,35,0),(-30,0,0),(-40,0,0)),
 'opp':((0,40,0),(0,20,0),(0,25,0)),
 'up':((-30,0,0),(10,0,0),(0,0,0)),
 'o':((-10,45,0),(-5,25,0),(0,30,0)),
 'mid':((-35,35,0),(-10,10,0),(-10,0,0)),
 'tuck':((-60,35,0),(-30,0,0),(-45,0,0))}
TOG={'i':-5,'m':0,'r':4,'p':9}
SPR={'i':9,'m':0,'r':-7,'p':-14}
def pose(fing,thumb,spread=None,extra=None):
    p={}
    for k,st in zip('imrp',fing):
        a=ST[st] if isinstance(st,str) else st
        for s,x in zip(['phalanx-proximal','phalanx-intermediate','phalanx-distal'],a):
            p[F[k]+'-'+s]=[x,0,0]
    if spread:
        for k,z in spread.items(): p[F[k]+'-phalanx-proximal'][1]=z
    t=TH[thumb] if isinstance(thumb,str) else thumb
    for s,v in zip(['metacarpal','phalanx-proximal','phalanx-distal'],t): p['thumb-'+s]=list(v)
    if extra: p.update(extra)
    return p
PALM=[-1,0.08,0.22,[0,-1,0]]
Q34=[-1,0.1,0.9,[0,-1,0]]
SIDE=[-0.25,0.08,1,[0,-1,0]]
DOWN=[-1,-0.08,0.22,[0,1,0]]
Q34D=[-1,0.25,0.9,[0,0.3,-1]]
KH=['E',(-70,0,0),'C','C']
F3={'i':0,'m':0,'r':-7,'p':-14}
P={
 'A':(pose('CCCC','side'),PALM),
 'B':(pose('EEEE','across',TOG),PALM),
 'C':(pose('RRRR','opp',TOG),SIDE),
 'D':(pose('EDDD','o',TOG),SIDE),
 'E':(pose('KKKK','tuck',TOG),PALM),
 'F':(pose([(-45,-25,-10),'E','E','E'],((-50,25,0),(15,0,0),(10,0,0)),F3),PALM),
 'G':(pose('ECCC','up'),PALM),
 'H':(pose(KH,'mid'),Q34),
 'I':(pose('CCCE','over'),PALM),
 'K':(pose(KH,'mid'),Q34),
 'L':(pose('ECCC','out'),PALM),
 'M':(pose('EEEC','over',TOG),DOWN),
 'N':(pose('EECC','over',TOG),DOWN),
 'O':(pose('OOOO','o',TOG),SIDE),
 'P':(pose(KH,'mid'),[-1,0.1,0.9,[0,1,0]]),
 'Q':(pose('ECCC','up'),DOWN),
 'R':(pose([(-3,0,0),(-14,0,0),'C','C'],'over',{'i':-14,'m':14}),PALM),
 'S':(pose('CCCC','over'),PALM),
 'T':(pose([(-55,-80,-45),'E','E','E'],((-48,30,0),(-10,0,0),(-10,0,0)),F3),Q34),
 'U':(pose('EECC','over',{'i':-5,'m':3}),PALM),
 'V':(pose('EECC','over',{'i':11,'m':-8}),PALM),
 'W':(pose('EEEC','over',{'i':12,'m':0,'r':-10}),PALM),
 'X':(pose('HCCC','over'),SIDE),
 'Y':(pose('CCCE','out'),PALM),
 '1':(pose('ECCC','over'),PALM),
 '2':(pose('EECC','over',{'i':11,'m':-8}),PALM),
 '3':(pose('EEEC','over',{'i':12,'m':0,'r':-10}),PALM),
 '0':(pose('OOOO','o',TOG),SIDE),
 '4':(pose('EEEE','across',SPR),PALM),
 '5':(pose('EEEE','out',SPR),PALM),
 'GARRA':(pose('hhhh',((20,20,0),(0,25,0),(0,35,0)),SPR),PALM),
 'PLANA':(pose('EEEE','side',TOG),PALM),
 'PINCA':(pose('DCCC','o'),SIDE),
 'BICO':(pose('DDDD','o',TOG),SIDE),
 'MEDIO':(pose(['E',(-60,-10,0),'E','E'],'out',SPR),Q34),
}
if __name__=='__main__':
    names=sys.argv[2:] or list(P)
    json.dump([{"pose":P[n][0],"view":P[n][1],"out":f"{sys.argv[1]}/{n}.png"} for n in names],open('jobs.json','w'))
