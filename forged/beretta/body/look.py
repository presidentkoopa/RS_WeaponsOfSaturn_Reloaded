NAME,PRE,KINDS='body','',{'slide': 'blued', 'reddots': 'red_paint', 'extractor': 'blued', 'loaded': 'red_paint', 'sights': 'blued', 'dots': 'white_paint', 'barrel': 'steel', 'rod': 'steel', 'spring': 'steel', 'frame': 'blued', 'trigger': 'blued', 'bar': 'steel', 'takedown': 'blued', 'hammer': 'blued', 'stop': 'blued', 'button': 'steel', 'safety': 'blued', 'gripl': 'ebonite', 'gripr': 'ebonite', 'screws': 'steel', 'weld': 'steel', 'magazine': 'blued', 'follower': 'red_paint', 'base': 'blued', 'cbrass': 'brass', 'clead': 'copper', 'brass1': 'brass', 'brass2': 'brass', 'brass3': 'brass', 'brass4': 'brass', 'brass5': 'brass', 'brass6': 'brass', 'brass7': 'brass', 'brass8': 'brass', 'brass9': 'brass', 'brass10': 'brass', 'lead1': 'copper', 'lead2': 'copper', 'lead3': 'copper', 'lead4': 'copper', 'lead5': 'copper', 'lead6': 'copper', 'lead7': 'copper', 'lead8': 'copper', 'lead9': 'copper', 'lead10': 'copper', 'dial': 'steel'}
# Saturn's Beretta in sections (make.py writes this beside each piece: change look_all.py, not the copy). Oil black with green down in it, as the drawing has from behind; the edges rubbed white, the barrel bare. No words on it.
def oiled(name,wear=1.0,tone=1.0,green=1.0):
    """Black that was laid over a green phosphate: green where the light rakes it and in the hollows, wet with oil, bright steel at every corner."""
    h=M(name);big,mid,fine=h.noise(.46,5,.6),h.noise(2.6,7,.65),h.noise(50,3,.6)
    c=h.mix(h.rng(mid,.32,.68),(.0042*tone,.0048*tone,.0042*tone),(.0130*tone,.0155*tone,.0125*tone));c=h.mix(h.mul(h.rng(big,.44,.70),.85*green),c,(.0225*tone,.0340*tone,.0165*tone));c=h.mix(h.mul(h.rng(h.noise(5.5,7,.72),.58,.72),.40*green),c,(.040,.052,.028))
    fr=h.mul(h.rng(h.noise(7,8,.74),.61,.71),h.rng(big,.62,.42));c=h.mix(h.mul(fr,.6),c,(.105,.055,.024))
    sc=h.mul(h.most(h.rng(h.noise(1.1,2,.5,stretch=(.20,1.2,7.5),dist=.35),.695,.72),h.rng(h.noise(1.3,2,.5,stretch=(1.4,1.2,.20),dist=.5),.715,.74)),h.rng(big,.46,.62))
    w=h.most(h.mul(worn(h),1.45*wear),h.mul(sc,.62*wear));c=h.mix(w,c,(.60,.60,.575));g=grime(h);c=h.mix(h.mul(g,.70),c,(.0065,.0070,.0045))
    h.set(Base_Color=c,Metallic=h.math('SUBTRACT',1.0,h.most(h.mul(g,.5),h.mul(fr,.45))),Roughness=h.add(h.rng(mid,.3,.7,.17,.32),h.mul(g,.28)),Normal=h.bump(fr,.35,.006,h.bump(fine,.10,.002)));return h.m
MT['slide']=oiled('slide');MT['frame']=oiled('frame',.85,1.1,.8);MT['hammer']=MT['stop']=MT['safety']=MT['takedown']=MT['trigger']=oiled('levers',1.35,.9,.6);MT['sights']=MT['extractor']=oiled('small',1.0,.9,.4);MT['magazine']=MT['base']=oiled('magazine',1.2,2.1,.5)
def bare(name,near=None,tone=1.0):
    """Bare steel with powder on it. near: burnt toward the muzzle from there."""
    h=M(name);sp=h.xyz();big,mid,ln=h.noise(.5,4),h.noise(2.8,7,.65),h.noise(50,3,.5,stretch=(1,.05,.05));c=h.mix(h.rng(mid,.3,.7),(.24*tone,.24*tone,.24*tone),(.45*tone,.45*tone,.445*tone));c=h.mix(h.rng(big,.48,.72,0,.55),c,(.15*tone,.148*tone,.14*tone))
    if near is not None:c=h.mix(h.mul(h.rng(h.add(sp[0],h.mul(h.math('SUBTRACT',big,.5),1.6)),near,near+1.6),.75),c,(.055,.046,.038))
    if name=='barrel':                                                  # soot fanned back from each port
        for x in(7.15,8.10,9.05):c=h.mix(h.mul(h.mul(h.rng(h.math('SQRT',h.add(h.math('POWER',h.math('SUBTRACT',sp[0],x*1.04),2.0),h.math('POWER',sp[1],2.0))),.62,.22),h.rng(sp[2],.55,.75)),.88),c,(.014,.012,.010))
    c=h.mix(h.mul(worn(h),.8),c,(.84,.83,.81));g=grime(h);c=h.mix(h.mul(g,.88),c,(.010,.009,.006));h.set(Base_Color=c,Metallic=h.math('SUBTRACT',1.0,h.mul(g,.5)),Roughness=h.add(h.rng(mid,.3,.7,.17,.32),h.mul(g,.35)),Normal=h.bump(ln,.10,.002));return h.m
MT['barrel']=bare('barrel',13.0);MT['button']=MT['bar']=MT['rod']=bare('bits',None,.75)
def beadwork():
    """A weld nobody dressed: a dull silver chain, straw and violet-brown at its edges."""
    h=M('weld');big,mid=h.noise(1.4,5),h.noise(9,6,.65);c=h.mix(h.rng(mid,.3,.7),(.16,.155,.15),(.36,.35,.335));c=h.mix(h.mul(h.rng(big,.48,.62),.7),c,(.20,.125,.055));c=h.mix(h.mul(h.rng(big,.62,.74),.6),c,(.070,.050,.055));c=h.mix(h.mul(worn(h),.5),c,(.62,.61,.59));g=grime(h);c=h.mix(h.mul(g,.8),c,(.012,.010,.008))
    h.set(Base_Color=c,Metallic=.9,Roughness=h.add(h.rng(mid,.3,.7,.34,.56),h.mul(g,.2)),Normal=h.bump(mid,.4,.012));return h.m
MT['weld']=beadwork()
def pebbled():
    """Hard black rubber, the lumps polished by a palm, grey dust and old sweat between them."""
    h=M('pebbled');big,mid=h.noise(.7,5),h.noise(18,3,.5);c=h.mix(h.rng(big,.35,.65),(.0075,.0080,.0075),(.0200,.0215,.0195));c=h.mix(h.mul(worn(h),.55),c,(.105,.110,.100));g=grime(h);c=h.mix(h.mul(g,.70),c,(.030,.030,.022))
    h.set(Base_Color=c,Metallic=0.0,Roughness=h.add(h.rng(big,.42,.66,.50,.30),h.mul(g,.35)),Normal=h.bump(mid,.18,.004));return h.m
MT['gripl']=MT['gripr']=pebbled()
MT['tip']=bare('tip');MT['comp']=oiled('comp',1.4,1.1,.8);MT['compscrews']=bare('compscrews',None,.6);MT['sight']=MT['sights'];MT['sleeve']=MT['magazine']
MT['strip']=MT['heel']=MT['frame'];MT['leg']=pebbled();MT['knuckle']=MT['shoe']=oiled('shoe',1.4,1.0,.6);MT['rods']=oiled('rods',1.3,1.1,.6);MT['plate']=oiled('plate',1.5,1.2,.7);MT['beak']=bare('beak',None,.8);MT['loop']=bare('loop',None,.8);MT['frontscrews']=MT['stockscrews']=bare('fscr',None,.6)
_L={}
for _k,_v in KINDS.items():
    if _k not in MT and _v in LIB:MT[_k]=_L.setdefault(_v,LIB[_v]())
q=M('glass');q.set(Base_Color=(.10,.02,.01),Roughness=.04,Coat_Weight=1.0,Coat_Roughness=.02,Alpha=.18);MT['glass']=q.m
q=M('cross');q.set(Base_Color=(.8,.03,.02),Emission_Color=(1.0,.06,.03),Emission_Strength=9.0);MT['cross']=q.m
h=M('dial');n_=h.noise(9,4);h.set(Base_Color=(.0022,.0030,.0026),Metallic=0.0,Roughness=h.rng(n_,.4,.7,.07,.14),Coat_Weight=.6,Coat_Roughness=.03);MT['dial']=h.m;MT['rivets']=LIB['steel']()
_c=(1.25,0.00,-5.71);_r=13.71
CAM=dict(hero=((-.35,1,.34),_c,_r*2.3,0,.5),back=((-.55,-1,.40),_c,_r*2.3,0,.5))
STAGE=dict(fstop=9,wall=48,exp=1.0,nearer=1.2)
_up=dict.fromkeys(('slide','sights','dots','reddots','extractor','loaded'),(0,0,40))
APART=dict(_up,barrel=(50,0,40),rod=(0,0,90),spring=(0,0,90),hammer=(-40,0,0),gripl=(0,40,0),gripr=(0,-40,0),magazine=(0,0,-40),base=(0,0,-40),follower=(0,60,-60),screws=(0,0,-90),cbrass=(90,0,0),clead=(90,0,0),bar=(0,-70,0),**{'%s%d'%(k,i):(0,60,-60) for k in('brass','lead') for i in range(1,11)})
if NAME!='body':APART={}
APART.update(xbrass=(0,40,0),xlead=(0,40,0),compscrews=(0,0,40))
