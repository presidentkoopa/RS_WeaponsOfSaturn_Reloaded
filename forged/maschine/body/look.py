# Saturn's Maschine Rifle (make.py writes this beside each piece: change look_all.py, not the copy). Phosphate gone to charcoal, beaten bright on every edge; black nylon; one bright bar; red heat in the tube; the launcher's barrel in old olive paint. No words on it.
NAME,PRE='body',''
def scratches(h,big):return h.mul(h.most(h.rng(h.noise(1.1,2,.5,stretch=(.20,1.2,7.5),dist=.35),.695,.72),h.rng(h.noise(1.7,2,.5,stretch=(.55,1.2,3.4),dist=.8),.72,.745)),h.rng(big,.46,.62))      # all of them lengthwise: one across another made a cross on the tube
def blued(name,wear=1.0,tone=1.0,plum=1.0,near=None,over=20.0,rough=(.15,.30),red=None):
    """Deep blue-black, wet with oil. Thin places have gone plum, then brown. near: burnt grey toward a muzzle there."""
    h=M(name);big,mid,fine=h.noise(.42,5,.6),h.noise(2.6,7,.65),h.noise(50,3,.6)
    c=h.mix(h.rng(mid,.32,.68),(.0036*tone,.0044*tone,.0064*tone),(.0105*tone,.0135*tone,.0200*tone));c=h.mix(h.mul(h.rng(big,.42,.66),.80),c,(.0200*tone,.0265*tone,.0400*tone))
    c=h.mix(h.mul(h.rng(h.noise(1.5,6,.68),.55,.72),.62*plum),c,(.0340,.0165,.0185));fr=h.mul(h.rng(h.noise(7,8,.74),.61,.71),h.rng(big,.62,.42));c=h.mix(h.mul(fr,.6),c,(.105,.048,.024))
    if near is not None:
        t=h.rng(h.add(h.xyz()[0],h.mul(h.math('SUBTRACT',big,.5),6.0)),near-over,near);c=h.mix(h.mul(h.rng(t,.15,.55),.5),c,(.060,.036,.020));c=h.mix(h.mul(h.rng(t,.55,1.0),.72),c,(.050,.047,.044))
    w=h.most(h.mul(worn(h),1.42*wear),h.mul(scratches(h,big),.60*wear));c=h.mix(w,c,(.58,.585,.60));g=grime(h);c=h.mix(h.mul(g,.72),c,(.0070,.0060,.0050))
    me=h.math('SUBTRACT',1.0,h.most(h.mul(g,.5),h.mul(fr,.45)))
    if red is not None:k=red(h,*h.xyz());c=h.mix(k,c,h.mix(h.rng(mid,.3,.7),(.33,.007,.004),(.62,.020,.010)));me=h.mul(me,h.inv(k))
    h.set(Base_Color=c,Metallic=me,Roughness=h.add(h.rng(mid,.3,.7,*rough),h.mul(g,.30)),Normal=h.bump(fr,.35,.006,h.bump(fine,.10,.002)));return h
def bright(name,dirt=1.0,tone=1.0,dings=1.0,red=None):
    """Bare steel, polished by a coat and beaten by everything else: white on the high places, a grey bloom on the flats, black oil in the cuts."""
    h=M(name);big,mid,br=h.noise(.42,5,.6),h.noise(2.8,7,.66),h.noise(48,3,.55,stretch=(1,1,.06))
    c=h.mix(h.rng(mid,.30,.70),(.235*tone,.236*tone,.242*tone),(.400*tone,.402*tone,.410*tone));c=h.mix(h.rng(br,.30,.72,0,.50),c,(.55*tone,.55*tone,.555*tone));c=h.mix(h.rng(big,.46,.72,0,.62),c,(.140*tone,.138*tone,.138*tone))
    fr=h.mul(h.rng(h.noise(6.5,8,.74),.60,.71),h.rng(big,.62,.42));c=h.mix(h.mul(fr,.75),c,(.105,.055,.029));c=h.mix(h.mul(scratches(h,big),.55),c,(.76,.76,.77))
    c=h.mix(h.mul(worn(h),.90),c,(.86,.855,.845));g=grime(h);c=h.mix(h.mul(g,.90*dirt),c,(.011,.0085,.0065));ding=h.rng(h.noise(2.1,3,.5),.67,.75);me=h.math('SUBTRACT',1.0,h.most(h.mul(g,.6),h.mul(fr,.45)))
    if red is not None:k=red(h,*h.xyz());c=h.mix(k,c,h.mix(h.rng(mid,.3,.7),(.38,.008,.005),(.66,.022,.011)));me=h.mul(me,h.inv(k))
    h.set(Base_Color=c,Metallic=me,Roughness=h.add(h.add(h.rng(mid,.3,.7,.20,.36),h.mul(g,.40)),h.mul(h.rng(big,.46,.72),.10)),Normal=h.bump(h.math('SUBTRACT',1.0,ding),.55*dings,.030,h.bump(fr,.35,.006,h.bump(br,.12,.002))));return h
def iron(name):
    """Fence wire: black scale, rust, and the hammer's bright marks."""
    h=M(name);big,mid=h.noise(1.2,5),h.noise(7,7,.68);c=h.mix(h.rng(mid,.3,.7),(.26,.255,.25),(.50,.495,.48));c=h.mix(h.mul(h.rng(big,.52,.68),.55),c,(.170,.075,.032));c=h.mix(h.mul(h.rng(mid,.60,.72),.7),c,(.055,.026,.014))
    c=h.mix(h.mul(worn(h),.75),c,(.66,.655,.64));g=grime(h);c=h.mix(h.mul(g,.8),c,(.014,.009,.006));h.set(Base_Color=c,Metallic=h.math('SUBTRACT',.95,h.mul(h.rng(big,.46,.60),.5)),Roughness=h.add(h.rng(mid,.3,.7,.34,.58),h.mul(g,.2)),Normal=h.bump(mid,.35,.010));return h
def bakelite(name,rub=1.0,ox=1.0):
    """Pressed resin, black on top; where hands and belts have rubbed it through, the oxblood it is made of shows. Glossy in the palm, dust in the cuts."""
    h=M(name);big,mid,sw=h.noise(.55,5,.6),h.noise(3.6,7,.66),h.noise(1.6,6,.62,dist=2.4)
    c=h.mix(h.rng(mid,.30,.70),(.0040,.0033,.0033),(.0105,.0080,.0076));c=h.mix(h.mul(h.rng(sw,.50,.66),.72*ox),c,(.047,.0085,.0060));c=h.mix(h.mul(h.rng(big,.50,.70),.55*ox),c,(.066,.0125,.0085))
    w=h.most(h.mul(worn(h),h.mul(rub,h.rng(mid,.35,.65,.45,1.0))),h.mul(scratches(h,big),.35));c=h.mix(w,c,(.260,.070,.040));g=grime(h);c=h.mix(h.mul(g,.70),c,(.0060,.0045,.0038))
    h.set(Base_Color=c,Metallic=0.0,Roughness=h.add(h.rng(big,.42,.66,.24,.42),h.mul(g,.35)),Coat_Weight=.10,Coat_Roughness=.12,Specular_IOR_Level=.32,Normal=h.bump(mid,.10,.004));return h
def brassy(name):h=M(name);a,b=h.noise(1.6,5,.6),h.noise(14,4,.6);c=h.mix(h.rng(a,.3,.7),(.46,.27,.075),(.70,.45,.150));c=h.mix(h.mul(grime(h),.6),c,(.05,.026,.010));h.set(Base_Color=c,Metallic=1.0,Roughness=h.rng(b,.3,.7,.18,.32));return h
def copper(name):h=M(name);a=h.noise(3,5,.6);h.set(Base_Color=h.mix(h.rng(a,.3,.7),(.42,.155,.070),(.62,.26,.130)),Metallic=1.0,Roughness=h.rng(a,.3,.7,.24,.40));return h
def phosphate(name,wear=1.0,tone=1.0,near=None,over=16.0,red=None):
    """Dry grey-black, thick as slate; oil has gone into it in clouds; every edge is white steel with a brown halo."""
    h=M(name);big,mid,fine=h.noise(.38,5,.6),h.noise(2.4,7,.66),h.noise(60,3,.6)
    c=h.mix(h.rng(mid,.30,.70),(.0125*tone,.0130*tone,.0142*tone),(.0300*tone,.0312*tone,.0335*tone));c=h.mix(h.mul(h.rng(big,.46,.68),.75),c,(.0085*tone,.0085*tone,.0090*tone));c=h.mix(h.mul(h.rng(h.noise(1.3,6,.68),.58,.74),.55),c,(.052*tone,.052*tone,.054*tone))
    fr=h.mul(h.rng(h.noise(6,8,.74),.62,.72),h.rng(big,.60,.44));c=h.mix(h.mul(fr,.65),c,(.090,.046,.026))
    if near is not None:
        t=h.rng(h.add(h.xyz()[0],h.mul(h.math('SUBTRACT',big,.5),6.0)),near-over,near);c=h.mix(h.mul(h.rng(t,.15,.55),.5),c,(.058,.036,.021));c=h.mix(h.mul(h.rng(t,.55,1.0),.70),c,(.046,.044,.042))
    e=h.mul(worn(h),1.30*wear);halo=h.rng(e,.10,.45);c=h.mix(h.mul(halo,.45),c,(.085,.070,.060));w=h.most(h.rng(e,.28,.80),h.mul(scratches(h,big),.62*wear));c=h.mix(w,c,(.60,.60,.605));g=grime(h);c=h.mix(h.mul(g,.72),c,(.0062,.0054,.0046))
    me=h.math('SUBTRACT',h.add(.62,h.mul(w,.38)),h.most(h.mul(g,.4),h.mul(fr,.4)));ro=h.add(h.math('SUBTRACT',h.rng(big,.40,.66,.52,.33),h.mul(w,.22)),h.mul(g,.22))
    if red is not None:k=red(h,*h.xyz());c=h.mix(k,c,h.mix(h.rng(mid,.3,.7),(.33,.007,.004),(.62,.020,.010)));me=h.mul(me,h.inv(k))
    h.set(Base_Color=c,Metallic=me,Roughness=ro,Normal=h.bump(fr,.35,.006,h.bump(fine,.22,.003)));return h
def nylon(name,rub=1.0,tone=1.0):
    """Black moulded nylon: dull and pebbled where nobody goes, slick where hands do, grey where it has been dragged."""
    h=M(name);big,mid,peb=h.noise(.5,5,.6),h.noise(3.2,7,.66),h.noise(34,2,.5)
    c=h.mix(h.rng(mid,.3,.7),(.0062*tone,.0062*tone,.0066*tone),(.0150*tone,.0150*tone,.0158*tone));c=h.mix(h.mul(h.rng(big,.48,.70),.6),c,(.0215*tone,.0205*tone,.0200*tone))
    w=h.most(h.mul(worn(h),.85*rub),h.mul(scratches(h,big),.5*rub));c=h.mix(w,c,(.155,.150,.146));g=grime(h);c=h.mix(h.mul(g,.65),c,(.022,.017,.012))
    h.set(Base_Color=c,Metallic=0.0,Roughness=h.add(h.rng(big,.40,.68,.52,.30),h.mul(g,.25)),Specular_IOR_Level=.42,Normal=h.bump(peb,.16,.004));return h
def olive(name,chips=1.0):
    """Army paint, three coats, all of them leaving."""
    h=M(name);big,mid=h.noise(.5,5,.6),h.noise(3.0,7,.68);c=h.mix(h.rng(mid,.3,.7),(.0330,.0370,.0150),(.0580,.0620,.0270));c=h.mix(h.mul(h.rng(big,.48,.68),.6),c,(.0240,.0250,.0130))
    ch=h.most(h.most(h.rng(h.noise(4.2,8,.72),.625,.645),h.rng(h.mul(worn(h),h.rng(h.noise(9,6,.7),.25,.6,.5,1.35)),.30,.42)),h.rng(h.mul(scratches(h,big),chips),.35,.55));halo=h.rng(h.noise(4.2,8,.72),.600,.625);c=h.mix(h.mul(halo,.7),c,(.020,.018,.014));st=h.mix(h.rng(mid,.35,.65),(.30,.295,.29),(.52,.515,.51));c=h.mix(ch,c,st);g=grime(h);c=h.mix(h.mul(g,.75),c,(.010,.0085,.006))
    h.set(Base_Color=c,Metallic=h.mul(ch,.95),Roughness=h.add(h.math('SUBTRACT',h.rng(big,.4,.66,.50,.38),h.mul(ch,.14)),h.mul(g,.2)),Normal=h.bump(h.inv(ch),.40,.006));return h
def redpaint(name,much=.6):h=M(name);h.set(Base_Color=h.mix(h.mul(worn(h),much),h.mix(h.rng(h.noise(3,6),.3,.7),(.36,.008,.005),(.60,.018,.010)),(.55,.53,.52)),Metallic=0.0,Roughness=.34,Coat_Weight=.15);return h
def glows(name,col,e):h=M(name);h.set(Base_Color=col,Roughness=.18,Emission_Color=col,Emission_Strength=e,Coat_Weight=.5);return h
def timberwood(name,light=1.0,cut=0.0):
    """Walnut, brown as the drawing's, soaked with oil and rain. cut: bricked wood: black down in the cuts, its faces rubbed pale."""
    h=M(name);g_=h.noise(.62,7,.62,stretch=(.16,1.5,1.5),dist=1.3);ln=h.noise(5.0,4,.6,stretch=(.05,1.6,1.6));big=h.noise(.28,4)
    c=h.mix(h.rng(g_,.30,.68),tuple(x*light for x in(.046,.018,.0075)),tuple(x*light for x in(.225,.098,.036)));c=h.mix(h.rng(ln,.50,.70,0,.62),c,(.034,.0135,.006))
    c=h.mix(h.rng(big,.50,.72,0,.45),c,tuple(x*light for x in(.33,.155,.060)));c=h.mix(h.mul(worn(h),.55+.25*cut),c,(.46,.27,.13));g=grime(h);c=h.mix(h.mul(g,.80+.15*cut),c,(.010,.0055,.003))
    dent=h.rng(h.noise(1.6,3,.5),.67,.74);h.set(Base_Color=h.mix(h.mul(dent,.6),c,(.036,.015,.007)),Metallic=0.0,Roughness=h.add(h.rng(ln,.4,.7,.34,.54),h.mul(g,.25)),Coat_Weight=.28,Coat_Roughness=.26,Normal=h.bump(h.math('SUBTRACT',1.0,dent),.7,.045,h.bump(ln,.24,.010)));return h
def whitish(name):h=M(name);h.set(Base_Color=(.80,.79,.74),Metallic=0.0,Roughness=.38);return h
_b=brassy('brass').m;_l=copper('lead').m
if NAME=='body':
    _in=lambda h,x,y,z:h.mul(h.rng(h.math('SQRT',h.add(h.math('POWER',y,2.0),h.math('POWER',z,2.0))),1.72,1.67),h.rng(x,19.0,18.8))
    MT['receiver']=phosphate('receiver',1.25,1.15,red=_in).m;MT['bar']=bright('bar',1.0,1.15,.5).m;MT['barbolts']=phosphate('barbolts',1.4,.8).m;MT['lower']=nylon('lower',1.1).m;MT['patch']=iron('patch').m;MT['well']=phosphate('well',1.35,1.0).m;MT['catch']=phosphate('catch',1.5,.8).m;MT['grip']=nylon('grip',1.3,.9).m
    MT['guard']=phosphate('guard',1.3,.8).m;MT['trigger']=bright('trigger',1.0,.80).m;MT['lever']=bright('lever',1.2,.62).m;MT['bolt']=bright('bolt',.8,1.05,.3).m;MT['handle']=bright('handle',1.0,.85).m;MT['telescope']=redpaint('telescope').m;MT['follower']=redpaint('follower',.2).m;MT['screws']=bright('screws',1.3,.50,.4).m
    MT['magazine']=phosphate('magazine',1.2,.72).m;MT['foot']=nylon('foot',1.4,.9).m;MT['cbrass']=_b;MT['clead']=_l
    for _k in range(1,31):MT['brass%d'%_k]=_b;MT['lead%d'%_k]=_l
elif NAME.startswith('barrel'):
    _n=dict(barrel=37.0,barrel_short=28.0,barrel_long=50.0)[NAME]
    MT['steel']=phosphate('steel',1.1,.85,_n).m;MT['brake']=phosphate('brake',1.7,1.0,_n,9.0).m;MT['cone']=phosphate('cone',1.7,1.0,_n,9.0).m;MT['wedge']=phosphate('wedge',1.5,1.55).m;MT['collar']=phosphate('collar',1.4,.8).m;MT['legs']=phosphate('legs',1.4,.8).m;MT['post']=whitish('post').m;MT['pins']=bright('pins',1.2,.6).m
elif NAME.startswith('front'):
    MT['shell']=nylon('shell',1.2).m;MT['ring']=phosphate('ring',1.5,1.1).m;MT['cap']=phosphate('cap',1.5,1.0).m;MT['gas']=bright('gas',1.1,.62).m;MT['hot']=redpaint('hot',0.0).m;MT['fscrews']=bright('fscrews',1.3,.55,.4).m;MT['stop']=nylon('stop',1.4,.9).m
    MT['breech']=phosphate('breech',1.4,.95).m;MT['glbarrel']=olive('glbarrel').m;MT['hanger']=phosphate('hanger',1.4,.85).m;MT['glguard']=phosphate('glguard',1.4,.8).m;MT['gltrigger']=bright('gltrigger',1.0,.75).m;MT['glbrass']=_b;MT['cglbrass']=_b;MT['glnose']=redpaint('glnose',.8).m
    MT['sleeve']=phosphate('sleeve',1.35,1.0).m;MT['saddle']=phosphate('saddle',1.4,.8).m;MT['straps']=phosphate('straps',1.5,.8).m;MT['wood']=timberwood('wood',.9).m
elif NAME.startswith('stock'):
    MT['stock']=nylon('stock',1.2,1.1).m;MT['mesh']=phosphate('mesh',1.5,1.5).m;MT['bars']=bright('bars',1.0,1.10).m;MT['plate']=phosphate('plate',1.4,.9).m;MT['eye']=bright('eye',1.0,.8).m;MT['sscrews']=bright('sscrews',1.3,.55,.4).m
    MT['frame']=phosphate('frame',1.4,1.0).m;MT['cheek']=timberwood('cheek',.9).m;MT['dome']=phosphate('dome',1.4,1.1).m;MT['eyelet']=phosphate('eyelet',1.4,.8).m;MT['loop']=bright('loop',1.1,.75).m
else:
    MT['arch']=phosphate('arch',1.35,1.75).m;MT['hood']=nylon('hood',1.4,.7).m;MT['lamps']=glows('lamps',(.85,.012,.008),1.2).m;MT['red']=redpaint('red',.8).m;MT['base']=phosphate('base',1.4,.95).m;MT['tubes']=phosphate('tubes',1.2,.75).m;MT['knobs']=bright('knobs',1.2,.5,.4).m;MT['tscrews']=bright('tscrews',1.3,.55,.4).m
    h=M('lens');h.set(Base_Color=(.010,.022,.040),Metallic=0.0,Roughness=.04,Coat_Weight=1.0,Coat_Roughness=.02);MT['lens']=h.m
q=M('glass');q.set(Base_Color=(.10,.02,.01),Roughness=.04,Coat_Weight=1.0,Coat_Roughness=.02,Alpha=.22);MT['glass']=q.m
q=M('cross');q.set(Base_Color=(.8,.03,.02),Emission_Color=(1.0,.06,.03),Emission_Strength=9.0);MT['cross']=q.m
h=M('dial');n_=h.noise(9,4);h.set(Base_Color=(.0022,.0030,.0026),Metallic=0.0,Roughness=h.rng(n_,.4,.7,.07,.14),Coat_Weight=.6,Coat_Roughness=.03);MT['dial']=h.m
_c=(9.37,0.85,-10.40);_r=27.51
CAM=dict(hero=((-.35,1,.34),_c,_r*2.3,0,.5),back=((-.55,-1,.40),_c,_r*2.3,0,.5))
STAGE=dict(fstop=12,wall=80,exp=.85)
APART=dict(trigger=(0,60,-60),bolt=(0,-60,0),handle=(0,60,0),telescope=(0,-120,0),catch=(0,90,0),lever=(0,0,60),magazine=(0,0,-60),foot=(0,0,-60),follower=(0,120,-60),cbrass=(90,-60,0),clead=(90,-60,0),patch=(0,0,-160),bar=(0,0,60),barbolts=(0,0,120),dial=(0,0,160),brake=(60,0,0),cone=(60,0,0),legs=(0,0,-60),collar=(0,0,-120),post=(0,0,60),hot=(0,0,120),gas=(0,0,60),glbarrel=(0,0,-60),glbrass=(0,60,-60),glnose=(60,60,-60),cglbrass=(0,120,-60),hanger=(0,0,-120),gltrigger=(0,90,-90),glguard=(0,-90,-90),straps=(0,0,120),mesh=(0,0,60),bars=(0,0,120),eye=(0,90,0),lamps=(-60,0,0),red=(0,90,60),hood=(-60,0,60),lens=(0,90,60),loop=(-60,0,0),wood=(0,0,-60),cheek=(0,0,60),**{'%s%d'%(k,i):(0,160,-60) for k in('brass','lead') for i in range(1,31)})

# The surfaces of what hangs on this set's guns (tools/hangs.py). sections.look puts this behind the body's own.
def _hw(h):return h.rng(h.bend,.10,.45)
def _hg(h):return h.rng(h.bend,-.10,-.45)
def hg_leather(name):
    """Saddle leather: dark where it is sweated, pale where it bends."""
    h=M(name);big,mid,gr=h.noise(.9,5,.6),h.noise(4.0,7,.66),h.noise(26,4,.6,dist=.8);c=h.mix(h.rng(mid,.3,.7),(.040,.0125,.0055),(.130,.0430,.0165));c=h.mix(h.mul(h.rng(big,.46,.68),.7),c,(.014,.0060,.0040));c=h.mix(h.mul(_hw(h),.7),c,(.250,.130,.066))
    h.set(Base_Color=c,Metallic=0.0,Roughness=h.rng(big,.4,.66,.42,.64),Specular_IOR_Level=.4,Normal=h.bump(gr,.35,.008));return h
def hg_thread(name):
    h=M(name);n=h.noise(12,5);h.set(Base_Color=h.mix(h.rng(n,.3,.7),(.16,.11,.055),(.34,.27,.17)),Metallic=0.0,Roughness=.75);return h
def hg_iron(name):
    """Chain and eyes: black in its corners, a little rust, bright where the links rub."""
    h=M(name);big,mid=h.noise(1.6,5),h.noise(8,7,.68);c=h.mix(h.rng(mid,.3,.7),(.17,.166,.16),(.40,.394,.385));c=h.mix(h.mul(h.rng(big,.50,.66),.6),c,(.130,.055,.024));c=h.mix(h.mul(_hw(h),.7),c,(.64,.635,.62));c=h.mix(h.mul(_hg(h),.8),c,(.014,.009,.006))
    h.set(Base_Color=c,Metallic=h.math('SUBTRACT',.95,h.mul(h.rng(big,.48,.62),.45)),Roughness=h.rng(mid,.3,.7,.30,.55),Normal=h.bump(mid,.30,.008));return h
def hg_tag(name):
    """Pressed steel, bare of any word: dull, scratched by the other one."""
    h=M(name);mid,s=h.noise(5,7,.68),h.noise(3,6,.7,dist=3.0);c=h.mix(h.rng(mid,.3,.7),(.40,.395,.385),(.62,.615,.60));c=h.mix(h.mul(h.rng(s,.50,.54),.45),c,(.86,.85,.83));c=h.mix(h.mul(_hg(h),.85),c,(.020,.014,.010));c=h.mix(h.mul(h.rng(mid,.62,.74),.6),c,(.12,.075,.045))
    h.set(Base_Color=c,Metallic=.95,Roughness=h.rng(mid,.3,.7,.24,.46),Normal=h.bump(s,.15,.006));return h
def hg_brass(name):
    h=M(name);mid,big=h.noise(4,7,.68),h.noise(1.1,5);c=h.mix(h.rng(mid,.3,.7),(.50,.265,.070),(.78,.480,.160));c=h.mix(h.mul(h.rng(big,.48,.66),.6),c,(.16,.075,.026));c=h.mix(h.mul(_hw(h),.7),c,(.92,.68,.32));c=h.mix(h.mul(_hg(h),.8),c,(.020,.011,.006))
    h.set(Base_Color=c,Metallic=.96,Roughness=h.rng(mid,.3,.7,.22,.44));return h
def hg_rubber(name,dry=(.0052,.0050,.0048),new=(.0140,.0135,.0130)):
    h=M(name);mid,big=h.noise(5,7,.66),h.noise(.9,5);c=h.mix(h.rng(mid,.3,.7),dry,new);c=h.mix(h.mul(h.rng(big,.50,.70),.45),c,(.060,.052,.044));c=h.mix(h.mul(_hw(h),.5),c,(.075,.070,.066))
    h.set(Base_Color=c,Metallic=0.0,Roughness=h.rng(mid,.3,.7,.44,.66),Normal=h.bump(h.noise(30,3),.18,.005));return h
def hg_fuel(name):
    """A fuel line: red rubber gone dull, oil on it."""
    h=M(name);mid,big=h.noise(4,7,.66),h.noise(1.1,5);c=h.mix(h.rng(mid,.3,.7),(.200,.0085,.0055),(.400,.0210,.0120));c=h.mix(h.mul(h.rng(big,.48,.66),.7),c,(.030,.006,.004));c=h.mix(h.mul(_hg(h),.8),c,(.010,.004,.003))
    h.set(Base_Color=c,Metallic=0.0,Roughness=h.rng(big,.4,.66,.46,.20),Coat_Weight=.25,Coat_Roughness=.25);return h
def hg_rag(name):
    """A shop rag: red once, washed pale, and wiped full of oil."""
    h=M(name);big,mid,oil=h.noise(.8,5,.6),h.noise(5,6,.6),h.noise(.55,6,.68,dist=1.0);c=h.mix(h.rng(mid,.3,.7),(.120,.0085,.0065),(.235,.0230,.0165));c=h.mix(h.mul(h.rng(big,.54,.72),.4),c,(.270,.085,.062));c=h.mix(h.mul(h.rng(oil,.44,.56),.92),c,(.022,.0085,.0060));c=h.mix(h.mul(_hw(h),.35),c,(.34,.15,.12))
    h.set(Base_Color=c,Metallic=0.0,Roughness=h.rng(oil,.46,.62,.92,.50),Specular_IOR_Level=.25,Sheen_Weight=.3,Normal=h.bump(h.noise(55,2),.45,.006));return h
def hg_web(name):
    """Nylon webbing, sun-bleached."""
    h=M(name);mid,big=h.noise(6,6),h.noise(.9,5);c=h.mix(h.rng(mid,.3,.7),(.0090,.0095,.0105),(.0260,.0270,.0290));c=h.mix(h.mul(h.rng(big,.48,.68),.5),c,(.070,.068,.064));c=h.mix(h.mul(_hw(h),.6),c,(.12,.118,.112))
    h.set(Base_Color=c,Metallic=0.0,Roughness=.82,Normal=h.bump(h.noise(45,2,stretch=(1,1,3)),.5,.007));return h
MT['tageye']=hg_iron('tageye').m;MT['tagchain']=hg_iron('tagchain').m;MT['tag1']=hg_tag('tag1').m;MT['tag2']=hg_tag('tag2').m
