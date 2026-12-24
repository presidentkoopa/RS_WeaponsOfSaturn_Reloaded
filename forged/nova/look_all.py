# Saturn's Nova Rifle (make.py writes this beside each piece: change look_all.py, not the copy). Slabs of near-black alloy with an oil sheen, their edges bright; ground steel blades; brown blocks with white faces; blue cold fire behind the holes, green lights in the cell. No words on it.
NAME,PRE='@N@','@P@'
#< ../mp40/look_all.py
#< ../maschine/look_all.py
#< ../tools/look_shared.py
def slab(name,wear=1.0,tone=1.0):
    """Hard-coated alloy: smooth, green-black in one light and violet in another, scuffed grey on its faces and white on its corners."""
    h=M(name);big,mid,fine=h.noise(.36,5,.6),h.noise(2.2,7,.66),h.noise(70,3,.6);c=h.mix(h.rng(mid,.3,.7),(.0085*tone,.0095*tone,.0098*tone),(.0225*tone,.0238*tone,.0250*tone));c=h.mix(h.mul(h.rng(big,.46,.68),.65),c,(.0170*tone,.0185*tone,.0150*tone));c=h.mix(h.mul(h.rng(h.noise(.7,4,.6),.52,.70),.45),c,(.0165*tone,.0135*tone,.0235*tone))
    c=h.mix(h.mul(h.rng(h.noise(1.7,6,.70),.60,.74),.40),c,(.060*tone,.060*tone,.061*tone));e=h.mul(worn(h),1.28*wear);w=h.most(h.rng(e,.30,.80),h.mul(scratches(h,big),.60*wear));c=h.mix(w,c,(.62,.625,.635));g=grime(h);c=h.mix(h.mul(g,.70),c,(.0055,.0050,.0044))
    h.set(Base_Color=c,Metallic=h.math('SUBTRACT',h.add(.70,h.mul(w,.30)),h.mul(g,.4)),Roughness=h.add(h.math('SUBTRACT',h.rng(big,.40,.66,.42,.26),h.mul(w,.10)),h.mul(g,.25)),Normal=h.bump(fine,.10,.002));return h
def coldfire(name,e=1.0,deep=(.004,.030,.52),hot=(.050,.230,.95)):
    """Glass with blue fire in it. Kept low, so that it stays blue in the bake; the game's bloom does the rest."""
    h=M(name);a=h.noise(1.4,5,.6,dist=1.2);c=h.mix(h.rng(a,.32,.70),deep,hot);h.set(Base_Color=c,Metallic=0.0,Roughness=.16,Emission_Color=c,Emission_Strength=e*.55,Coat_Weight=.6,Coat_Roughness=.04);return h
def bronze(name):
    """The drawing's brown: old bronze, black in its corners, yellow where thumbs go."""
    h=M(name);big,mid=h.noise(.8,5,.6),h.noise(4,7,.68);c=h.mix(h.rng(mid,.3,.7),(.075,.040,.017),(.165,.094,.040));c=h.mix(h.mul(h.rng(big,.46,.68),.7),c,(.036,.021,.011));c=h.mix(h.mul(worn(h),.95),c,(.62,.42,.20));g=grime(h);c=h.mix(h.mul(g,.85),c,(.010,.007,.004))
    h.set(Base_Color=c,Metallic=h.math('SUBTRACT',.95,h.mul(g,.5)),Roughness=h.add(h.rng(mid,.3,.7,.28,.44),h.mul(g,.3)),Normal=h.bump(mid,.12,.004));return h
_fire=coldfire('fire',1.1).m
if NAME=='body':
    MT['receiver']=slab('receiver',1.35,1.15).m;MT['lamps']=coldfire('lamps',1.5,(.004,.012,.62),(.030,.090,1.0)).m;MT['blades']=bright('blades',1.0,1.15,.5).m;MT['core']=phosphate('core',.8,.6).m;MT['coil']=_fire;MT['lower']=nylon('lower',1.2).m;MT['grip']=rubber('grip',1.3).m
    MT['guard']=slab('guard',1.4,.9).m;MT['trigger']=bright('trigger',1.0,.8).m;MT['tailblock']=bronze('tailblock').m;MT['taillamp']=glows('taillamp',(.80,.012,.008),1.0).m;MT['screws']=bright('screws',1.3,.5,.4).m;MT['cell']=slab('cell',1.3,.95).m;MT['contacts']=copper('contacts').m
    _g=coldfire('pips',1.0,(.008,.34,.018),(.050,.85,.080)).m
    for _i in range(1,11):MT['pip%d'%_i]=_g
elif NAME.startswith('barrel'):
    MT['tube']=phosphate('tube',1.1,.85).m;MT['head']=bright('head',1.0,1.2,.6).m;MT['ringlight']=_fire
elif NAME.startswith('front'):
    MT['hood']=slab('hood',1.4,1.1).m;MT['shell']=slab('shell',1.4,1.1).m;MT['post']=slab('post',1.4,.9).m;MT['glow']=coldfire('glow',.9).m;MT['clamp']=iron('clamp').m;MT['clampscrew']=iron('clampscrew').m
    MT['cage']=bright('cage',1.05,1.05,.6).m;MT['sleeve']=phosphate('sleeve',.8,.6).m;MT['coil']=_fire;MT['pads']=rubber('pads',1.2).m;MT['grip2']=rubber('grip2',1.3).m
elif NAME.startswith('stock'):
    MT['end']=slab('end',1.35,1.05).m;MT['capbolts']=bright('capbolts',1.3,.6,.4).m;MT['shell']=slab('shell',1.35,1.1).m;MT['blades']=bright('blades',1.0,1.15,.5).m;MT['pad']=rubber('pad',.8).m;MT['rod']=bright('rod',1.0,.85,.4).m;MT['plate']=slab('plate',1.4,.95).m;MT['sleeve']=rubber('sleeve',1.2).m
else:
    MT['blocks']=bronze('blocks').m;MT['white']=whitish('white').m;MT['base']=slab('base',1.4,.95).m;MT['tscrews']=bright('tscrews',1.3,.55,.4).m
q=M('glass');q.set(Base_Color=(.02,.04,.10),Roughness=.04,Coat_Weight=1.0,Coat_Roughness=.02,Alpha=.22);MT['glass']=q.m
q=M('cross');q.set(Base_Color=(.8,.03,.02),Emission_Color=(1.0,.06,.03),Emission_Strength=9.0);MT['cross']=q.m
h=M('dial');n_=h.noise(9,4);h.set(Base_Color=(.0022,.0030,.0026),Metallic=0.0,Roughness=h.rng(n_,.4,.7,.07,.14),Coat_Weight=.6,Coat_Roughness=.03);MT['dial']=h.m
_c=(@C@);_r=@R@
CAM=dict(hero=((-.35,1,.34),_c,_r*2.3,0,.5),back=((-.55,-1,.40),_c,_r*2.3,0,.5))
STAGE=dict(fstop=12,wall=80,exp=.85)
APART=dict(lamps=(0,0,60),dial=(0,0,90),blades=(0,0,0),core=(0,140,0),coil=(0,180,0),trigger=(0,60,-60),tailblock=(-60,0,0),taillamp=(-90,0,0),cell=(0,0,-60),contacts=(0,60,-60),head=(60,0,0),ringlight=(60,90,0),glow=(0,120,0),clamp=(0,-90,0),clampscrew=(0,-150,0),post=(0,0,60),pads=(0,0,-60),sleeve=(0,90,0),grip2=(0,0,-60),pad=(-60,0,0),plate=(-60,0,0),white=(-60,0,0),rod=(0,60,0),
    **{'pip%d'%i:(0,90+9*i,-90) for i in range(1,11)})
