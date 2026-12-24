NAME,PRE,KINDS='body','',{'stock': 'walnut', 'tang': 'blued', 'action': 'blued', 'eyes': 'steel', 'face': 'ground', 'firing': 'steel', 'guard': 'blued', 'trigger': 'steel', 'lump': 'blued', 'cup': 'blued', 'pivot': 'steel', 'hbrass1': 'brass', 'hred1': 'red_hull', 'hbrass2': 'brass', 'hred2': 'red_hull', 'mbrass1': 'brass', 'mred1': 'red_hull', 'mbrass2': 'brass', 'mred2': 'red_hull', 'dial': 'steel', 'rivets': 'steel', 'shoe': 'steel', 'blockl': 'blued', 'blockr': 'blued', 'rib': 'blued', 'screws': 'steel', 'lumpscrews': 'steel'}
# Saturn's Coach Gun in sections (make.py writes this beside each piece: change look_all.py, not the copy). Browned barrels that have been polished by a coat, black iron round them, and pale wood. No words on it: "stop putting jargon on our guns".
_m=dict(body=60.0,barrel=30.97,barrel_long=45.97,barrel_bells=25.97).get(NAME,31.0)      # where its mouth is, from the joint
@material
def red_hull(h):
    big,mid=h.noise(.9,5),h.noise(7,5,.6);c=h.mix(h.rng(big,.35,.65),(.36,.010,.008),(.60,.022,.014));_finish(h,c,0.0,h.rng(mid,.3,.7,.28,.44),h.bump(mid,.08,.006),(.76,.30,.24),.5);h.set(Coat_Weight=.3,Coat_Roughness=.18)
def black(name,wear=1.0,tone=1.0,peb=0.0):
    """Black iron, oiled. peb: pebbled all over like a cast stove, its bumps rubbed bright where a hand works on it."""
    h=M(name);big,mid,fine=h.noise(.42,4),h.noise(2.6,7,.65),h.noise(55,2,.5,stretch=(.08,1,1))
    c=h.mix(h.rng(mid,.32,.68),(.0055*tone,.0055*tone,.006*tone),(.018*tone,.018*tone,.019*tone));fr=h.mul(h.rng(h.noise(7,8,.74),.60,.70),h.rng(big,.60,.40));c=h.mix(h.mul(fr,.7),c,(.120,.056,.025))
    sc=h.mul(h.most(h.rng(h.noise(1.1,2,.5,stretch=(.22,1.2,7.0),dist=.35),.70,.725),h.rng(h.noise(1.3,2,.5,stretch=(1.4,1.2,.20),dist=.5),.715,.74)),h.rng(big,.48,.62))
    w=h.most(h.mul(worn(h),1.35*wear),h.mul(sc,.55*wear));n=h.bump(fine,.10,.002);r=h.rng(mid,.3,.7,.22,.36)
    if peb:
        v=h.n('ShaderNodeTexVoronoi',i_Scale=6.5);h.L(h.co,v.inputs[0]);p=h.rng(v.outputs[0],.42,.10);n=h.bump(p,1.0,.045*peb,n);w=h.most(w,h.mul(h.mul(h.rng(p,.72,.98),h.rng(big,.40,.62)),.55));c=h.mix(h.mul(h.rng(p,.30,.02),.85),c,(.003,.0028,.0026));r=h.add(r,.10)
    c=h.mix(w,c,(.56,.555,.545));g=grime(h);c=h.mix(h.mul(g,.75),c,(.009,.007,.0055))
    h.set(Base_Color=c,Metallic=h.math('SUBTRACT',1.0,h.most(h.mul(g,.5),h.mul(fr,.45))),Roughness=h.add(r,h.mul(g,.35)),Normal=h.bump(fr,.35,.006,n));return h
def browned(name):
    """Barrels browned with salt and patience: near black, a brown fire down inside it where the light runs, and polished along the top by being drawn from under a coat. The mouths are burnt grey."""
    h=M(name);sp=h.xyz();big,mid,ln=h.noise(.42,4),h.noise(2.4,7,.65),h.noise(7,4,.55,stretch=(.05,1,1))
    tw=h.math('SINE',h.add(h.mul(sp[0],9.0),h.add(h.mul(h.math('ARCTAN2',sp[2],h.math('SUBTRACT',h.math('ABSOLUTE',sp[1]),2.02)),3.0),h.mul(h.math('SUBTRACT',mid,.5),7.0))))      # iron and steel twisted together and hammered into a tube: it shows when you look close
    c=h.mix(h.rng(mid,.30,.70),(.0085,.0060,.0048),(.040,.0215,.0125));c=h.mix(h.mul(h.rng(tw,.1,.8),.50),c,(.070,.036,.019));c=h.mix(h.rng(big,.50,.72,0,.5),c,(.024,.020,.019))
    t=h.rng(h.add(sp[0],h.mul(h.math('SUBTRACT',big,.5),5.0)),_m-11.0,_m-1.0);c=h.mix(h.mul(t,.62),c,(.052,.047,.043))
    sc=h.mul(h.most(h.rng(h.noise(1.1,2,.5,stretch=(.22,1.2,7.0),dist=.35),.70,.725),h.rng(h.noise(1.3,2,.5,stretch=(1.4,1.2,.20),dist=.5),.715,.74)),h.rng(big,.48,.62))
    w=h.most(h.mul(worn(h),1.35),h.mul(sc,.50));c=h.mix(w,c,(.60,.58,.555));g=grime(h);c=h.mix(h.mul(g,.72),c,(.009,.0062,.0045))
    h.set(Base_Color=c,Metallic=h.math('SUBTRACT',1.0,h.mul(g,.5)),Roughness=h.add(h.add(h.rng(mid,.3,.7,.17,.30),h.mul(g,.35)),h.mul(t,.14)),Normal=h.bump(ln,.10,.003));return h.m
MT['barrell']=MT['barrelr']=browned('barrels')
MT['action']=black('action',1.0).m;MT['lump']=black('lump',1.15).m;MT['rib']=black('rib',.8).m;MT['guard']=MT['band']=MT['underrib']=black('guard',1.25).m;MT['tang']=black('tang',1.2).m;MT['cap']=black('cap',1.55,1.4).m;MT['cup']=black('cup',1.1,1.0,1.0).m
def pale(name,light=1.0,cut=0.0):
    """Pale wood gone brown at the edges, its grain burnt in, sweated on. The drawing's."""
    h=M(name);g_=h.noise(.70,7,.62,stretch=(.16,1.5,1.5),dist=1.6);ln=h.noise(5.6,4,.6,stretch=(.05,1.6,1.6));big=h.noise(.30,4)
    c=h.mix(h.rng(g_,.30,.68),tuple(x*light for x in(.150,.062,.022)),tuple(x*light for x in(.400,.205,.090)));c=h.mix(h.rng(ln,.50,.68,0,.66),c,(.080,.030,.011))
    c=h.mix(h.rng(big,.46,.72,0,.50),c,tuple(x*light for x in(.115,.046,.017)));c=h.mix(h.mul(worn(h),.55),c,(.60,.38,.20));g=grime(h);c=h.mix(h.mul(g,.82+.12*cut),c,(.014,.007,.0035))
    dent=h.rng(h.noise(1.6,3,.5),.67,.74);h.set(Base_Color=h.mix(h.mul(dent,.6),c,(.050,.020,.008)),Metallic=0.0,Roughness=h.add(h.rng(ln,.4,.7,.32,.50),h.mul(g,.25)),Coat_Weight=.32,Coat_Roughness=.24,Normal=h.bump(h.math('SUBTRACT',1.0,dent),.7,.045,h.bump(ln,.24,.010)));return h.m
MT['forend']=pale('forend');MT['stock']=pale('stock',.70,1.0)
MT['eyes']=LIB['bright_steel']()
MT['blockl']=MT['blockr']=MT['barrell'];MT['iron']=black('iron',1.35,1.3,1.0).m;MT['shoe']=MT['plate']=LIB['steel']();MT['rods']=black('rods',1.4,1.3).m
if 'cord' in KINDS:
    h=M('cord');n=h.noise(3.5,6,.65);f=h.noise(26,4,.6);c=h.mix(h.rng(n,.3,.7),(.022,.0125,.0065),(.095,.056,.028));c=h.mix(h.mul(worn(h),.6),c,(.210,.140,.080));g=grime(h);c=h.mix(h.mul(g,.85),c,(.006,.0035,.002));h.set(Base_Color=c,Metallic=0.0,Roughness=h.rng(n,.3,.7,.45,.72),Normal=h.bump(f,.45,.010));MT['cord']=h.m
_L={}
for _k,_v in KINDS.items():
    if _k not in MT:MT[_k]=_L.setdefault(_v,LIB[_v]())
h=M('dial');n_=h.noise(9,4);h.set(Base_Color=(.0022,.0030,.0026),Metallic=0.0,Roughness=h.rng(n_,.4,.7,.07,.14),Coat_Weight=.6,Coat_Roughness=.03);MT['dial']=h.m;MT['rivets']=LIB['steel']()
_c=(-1.82,0.00,-6.50);_r=19.60
CAM=dict(hero=((-.35,1,.34),_c,_r*2.3,0,.5),back=((-.55,-1,.40),_c,_r*2.3,0,.5))
STAGE=dict(fstop=9,wall=95,exp=.95)
APART=dict(hbrass1=(0,60,40),hred1=(0,60,40),hbrass2=(0,-60,40),hred2=(0,-60,40),mbrass1=(0,60,-40),mred1=(0,60,-40),mbrass2=(0,-60,-40),mred2=(0,-60,-40),action=(-40,0,0),face=(-40,0,0),firing=(-40,0,0),eyes=(-40,0,0),stock=(-90,0,0),tang=(-90,0,0),cap=(-90,0,0),ring=(-90,0,0),forend=(0,0,-50),cup=(0,0,-90))
APART.update(blockl=(0,40,0),blockr=(0,-40,0),shoe=(0,0,-60),cup=(60,0,0),lump=(60,0,0),cord=(0,0,-30),cap=(0,0,-60))
