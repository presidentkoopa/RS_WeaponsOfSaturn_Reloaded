NAME,PRE,KINDS='body','',{'slide': 'steel', 'bushing': 'steel', 'spring': 'steel', 'barrel': 'steel', 'extractor': 'steel', 'frame': 'blued', 'tang': 'blued', 'trigger': 'steel', 'hammer': 'steel', 'stop': 'blued', 'button': 'steel', 'safety': 'blued', 'gripl': 'walnut', 'gripr': 'walnut', 'plate': 'steel', 'screws': 'steel', 'bigscrew': 'steel', 'magazine': 'blued', 'base': 'blued', 'cbrass': 'brass', 'clead': 'copper', 'brass1': 'brass', 'brass2': 'brass', 'brass3': 'brass', 'brass4': 'brass', 'brass5': 'brass', 'brass6': 'brass', 'brass7': 'brass', 'lead1': 'copper', 'lead2': 'copper', 'lead3': 'copper', 'lead4': 'copper', 'lead5': 'copper', 'lead6': 'copper', 'lead7': 'copper', 'blade': 'blued', 'dial': 'steel'}
# Saturn's 1911 in sections (make.py writes this beside each piece: change look_all.py, not the copy). The one bright gun in a black set: hard steel, polished by use and beaten by everything else, on a black frame. No words on it.
def bright(name,dirt=1.0,tone=1.0):
    """Bare steel, once plated: hard white on the high places, a grey bloom on the flats, scraped along by a holster, dinged, black oil baked into every cut."""
    h=M(name);big,mid,br=h.noise(.42,5,.6),h.noise(2.8,7,.66),h.noise(48,3,.55,stretch=(.05,1,1))
    c=h.mix(h.rng(mid,.30,.70),(.235*tone,.236*tone,.242*tone),(.400*tone,.402*tone,.410*tone));c=h.mix(h.rng(br,.30,.72,0,.50),c,(.55*tone,.55*tone,.555*tone));c=h.mix(h.rng(big,.46,.72,0,.62),c,(.140*tone,.138*tone,.138*tone))
    fr=h.mul(h.rng(h.noise(6.5,8,.74),.60,.71),h.rng(big,.62,.42));c=h.mix(h.mul(fr,.75),c,(.105,.055,.029))
    sc=h.mul(h.most(h.rng(h.noise(1.1,2,.5,stretch=(.18,1.2,8.0),dist=.35),.69,.715),h.rng(h.noise(1.4,2,.5,stretch=(1.4,1.2,.20),dist=.5),.71,.735)),h.rng(big,.44,.60));c=h.mix(h.mul(sc,.55),c,(.76,.76,.77))
    c=h.mix(h.mul(worn(h),.90),c,(.86,.855,.845));g=grime(h);c=h.mix(h.mul(g,.90*dirt),c,(.011,.0085,.0065));ding=h.rng(h.noise(2.7,3,.5),.69,.76)
    h.set(Base_Color=c,Metallic=h.math('SUBTRACT',1.0,h.most(h.mul(g,.6),h.mul(fr,.45))),Roughness=h.add(h.add(h.rng(mid,.3,.7,.20,.36),h.mul(g,.40)),h.mul(h.rng(big,.46,.72),.10)),Normal=h.bump(h.math('SUBTRACT',1.0,ding),.55,.022,h.bump(fr,.35,.006,h.bump(br,.12,.002))));return h.m
MT['slide']=bright('slide');MT['bushing']=MT['extractor']=bright('small',1.1,.72);MT['hammer']=MT['trigger']=MT['button']=bright('levers',1.0,.92);MT['plate']=bright('plate',1.2,.70);MT['bigscrew']=bright('bigscrew',1.0,.95)
def black(name,wear=1.0,tone=1.0):
    """The frame's black: flat, dense, gone to grey where the hand lives and to steel on its corners."""
    h=M(name);big,mid,fine=h.noise(.42,4),h.noise(2.6,7,.65),h.noise(52,3,.6)
    c=h.mix(h.rng(mid,.32,.68),(.0050*tone,.0050*tone,.0054*tone),(.0155*tone,.0155*tone,.0165*tone));c=h.mix(h.rng(big,.48,.72,0,.55),c,(.030,.030,.030));fr=h.mul(h.rng(h.noise(7,8,.74),.60,.70),h.rng(big,.60,.40));c=h.mix(h.mul(fr,.6),c,(.110,.052,.024))
    sc=h.mul(h.most(h.rng(h.noise(1.1,2,.5,stretch=(.22,1.2,7.0),dist=.35),.70,.725),h.rng(h.noise(1.3,2,.5,stretch=(1.4,1.2,.20),dist=.5),.715,.74)),h.rng(big,.48,.62))
    w=h.most(h.mul(worn(h),1.30*wear),h.mul(sc,.50*wear));c=h.mix(w,c,(.50,.495,.485));g=grime(h);c=h.mix(h.mul(g,.70),c,(.008,.0065,.005))
    h.set(Base_Color=c,Metallic=h.math('SUBTRACT',1.0,h.most(h.mul(g,.5),h.mul(fr,.45))),Roughness=h.add(h.rng(mid,.3,.7,.34,.50),h.mul(g,.25)),Normal=h.bump(fr,.35,.006,h.bump(fine,.16,.003)));return h.m
MT['frame']=black('frame');MT['tang']=MT['stop']=MT['safety']=black('controls',1.35);MT['sights']=black('sights',.9);MT['magazine']=MT['base']=black('magazine',1.15,1.5)
def scorched(name):
    h=M(name);sp=h.xyz();big,mid,ln=h.noise(.5,4),h.noise(2.8,7,.65),h.noise(50,3,.5,stretch=(1,.05,.05));c=h.mix(h.rng(mid,.3,.7),(.24,.24,.245),(.42,.42,.425));t=h.rng(h.add(sp[0],h.mul(h.math('SUBTRACT',big,.5),1.2)),13.1,14.5);c=h.mix(h.mul(t,.8),c,(.060,.050,.042))
    c=h.mix(h.mul(worn(h),.7),c,(.80,.79,.78));g=grime(h);c=h.mix(h.mul(g,.85),c,(.010,.008,.006));h.set(Base_Color=c,Metallic=h.math('SUBTRACT',1.0,h.mul(g,.5)),Roughness=h.add(h.rng(mid,.3,.7,.20,.34),h.mul(g,.35)),Normal=h.bump(ln,.10,.002));return h.m
MT['barrel']=scorched('barrel')
def darkwood(name):
    """Walnut nearly black with hands, red still down in it; the diamonds rubbed smooth in the palm and pale at their points."""
    h=M(name);g_=h.noise(1.0,7,.62,stretch=(1.5,1.5,.22),dist=1.4);ln=h.noise(7.5,4,.6,stretch=(1.6,1.6,.06));big=h.noise(.6,4)
    c=h.mix(h.rng(g_,.30,.68),(.030,.0095,.0042),(.135,.046,.0165));c=h.mix(h.rng(ln,.50,.70,0,.60),c,(.021,.0072,.0032));c=h.mix(h.rng(big,.50,.72,0,.45),c,(.185,.070,.026))
    c=h.mix(h.mul(worn(h),.70),c,(.34,.165,.070));g=grime(h);c=h.mix(h.mul(g,.92),c,(.0075,.0040,.0024));h.set(Base_Color=c,Metallic=0.0,Roughness=h.add(h.rng(ln,.4,.7,.30,.46),h.mul(g,.28)),Coat_Weight=.30,Coat_Roughness=.24,Normal=h.bump(ln,.18,.006));return h.m
MT['gripl']=MT['gripr']=darkwood('grips')
MT['tip']=scorched('tip');MT['comp']=bright('comp',1.1,.92);MT['compscrews']=bright('compscrews',1.1,.6);MT['blade']=MT['sights'];MT['sight']=MT['sights'];MT['sleeve']=MT['magazine']
MT['strip']=MT['frame'] if NAME!='front_weight' else bright('strip',1.1,.8);MT['heel']=MT['frame'];MT['leg']=bright('leg',1.1,.82);MT['knuckle']=MT['shoe']=black('shoe',1.4);MT['rods']=black('rods',1.3);MT['ferrule']=bright('ferrule',1.1,.7);MT['wood']=darkwood('wood');MT['frontscrews']=MT['stockscrews']=bright('fscr',1.1,.6)
if NAME.startswith('stock'):MT['plate']=bright('plate_',1.1,.75)
_L={}
for _k,_v in KINDS.items():
    if _k not in MT and _v in LIB:MT[_k]=_L.setdefault(_v,LIB[_v]())
q=M('glass');q.set(Base_Color=(.10,.02,.01),Roughness=.04,Coat_Weight=1.0,Coat_Roughness=.02,Alpha=.18);MT['glass']=q.m
q=M('cross');q.set(Base_Color=(.8,.03,.02),Emission_Color=(1.0,.06,.03),Emission_Strength=9.0);MT['cross']=q.m
h=M('dial');n_=h.noise(9,4);h.set(Base_Color=(.0022,.0030,.0026),Metallic=0.0,Roughness=h.rng(n_,.4,.7,.07,.14),Coat_Weight=.6,Coat_Roughness=.03);MT['dial']=h.m;MT['rivets']=LIB['steel']()
_c=(2.02,0.06,-5.82);_r=14.61
CAM=dict(hero=((-.35,1,.34),_c,_r*2.3,0,.5),back=((-.55,-1,.40),_c,_r*2.3,0,.5))
STAGE=dict(fstop=9,wall=48,exp=.80,nearer=1.2)
APART=dict(slide=(0,0,40),sights=(0,0,40),whitebar=(0,0,40),extractor=(0,0,40),bushing=(0,0,80),spring=(0,0,110),barrel=(60,0,40),hammer=(-40,0,0),gripl=(0,40,0),plate=(0,70,0),bigscrew=(0,70,0),gripr=(0,-40,0),magazine=(0,0,-40),base=(0,0,-40),
           cbrass=(90,0,0),clead=(90,0,0),**{'%s%d'%(k,i):(0,60,-60) for k in('brass','lead') for i in range(1,8)})
APART.update(blade=(0,0,40),tip=(0,0,0),whitebar=(0,0,0) if NAME!='body' else (0,0,40),sight=(0,0,0),xbrass=(0,40,0),xlead=(0,40,0),compscrews=(0,0,40))
