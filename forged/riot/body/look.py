NAME,PRE,KINDS='body','',{'dial': 'steel', 'rivets': 'steel', 'wrist': 'walnut', 'heel': 'steel', 'spinef': 'blued', 'spinebolts': 'steel', 'strap': 'steel', 'strapbolts': 'steel', 'bars': 'steel', 'receiver': 'blued', 'guard': 'blued', 'trigger': 'steel', 'tube': 'blued', 'bolt': 'steel', 'lifter': 'steel', 'follower': 'steel', 'spring': 'steel', 'sbrass': 'brass', 'shull': 'red_hull', 'hbrass': 'brass', 'hred': 'red_hull', 'mbrass': 'brass', 'mred': 'red_hull', 'screws': 'steel', 'brass1': 'brass', 'brass2': 'brass', 'brass3': 'brass', 'brass4': 'brass', 'brass5': 'brass', 'brass6': 'brass', 'brass7': 'brass', 'brass8': 'brass', 'red1': 'red_hull', 'red2': 'red_hull', 'red3': 'red_hull', 'red4': 'red_hull', 'red5': 'red_hull', 'red6': 'red_hull', 'red7': 'red_hull', 'red8': 'red_hull'}
# Saturn's Riot Gun in sections (make.py writes this beside each piece: change look_all.py, not the copy). Black crinkle enamel, thick as a stove's, beaten back to bare steel on every corner. Nothing on it is gentle.
@material
def red_hull(h):                                                        # waxed paper and plastic, scuffed pale on the ribs
    big,mid=h.noise(.9,5),h.noise(7,5,.6);c=h.mix(h.rng(big,.35,.65),(.36,.010,.008),(.60,.022,.014));_finish(h,c,0.0,h.rng(mid,.3,.7,.28,.44),h.bump(mid,.08,.006),(.76,.30,.24),.5);h.set(Coat_Weight=.3,Coat_Roughness=.18)
def crinkle(name,chips=1.0,grain=1.0,tone=1.0):
    """Wrinkle paint: a hard black skin of little worms, dull in the valleys and glossy on the backs. Where it has been hit it is gone, in flakes with a step at their edge, down to steel."""
    h=M(name);big,mid,spot=h.noise(.42,5,.6),h.noise(3.4,7,.66),h.noise(5.2,7,.74)
    w1=h.noise(13*grain,3,.5,dist=1.6);w2=h.noise(27*grain,2,.5,dist=.9);wr=h.add(h.mul(h.rng(w1,.36,.62),.72),h.mul(h.rng(w2,.38,.62),.28))
    c=h.mix(wr,(.0022*tone,.0023*tone,.0025*tone),(.0105*tone,.0107*tone,.0112*tone));c=h.mix(h.rng(big,.48,.72,0,.45),c,(.019*tone,.019*tone,.0185*tone))
    k=h.add(h.mul(worn(h),.92*chips),h.mul(h.rng(spot,.54,.80),.40*chips))
    sc=h.most(h.rng(h.noise(1.1,2,.5,stretch=(.22,1.2,7.0),dist=.35),.715,.735),h.rng(h.noise(1.3,2,.5,stretch=(1.4,1.2,.20),dist=.5),.725,.745));sc=h.mul(sc,h.rng(big,.46,.60))
    k=h.most(k,h.mul(sc,.66*chips));st=h.rng(k,.545,.585);rim=h.mul(h.rng(k,.47,.545),h.inv(st))
    br=h.noise(9,5,.6,stretch=(.35,1,1));steel=h.mix(h.rng(br,.3,.7),(.30,.30,.305),(.58,.58,.585));steel=h.mix(h.mul(h.rng(h.noise(6,8,.74),.60,.72),.6),steel,(.115,.058,.028))
    c=h.mix(h.mul(rim,.7),c,(.060,.052,.046));c=h.mix(st,c,steel);g=grime(h);c=h.mix(h.mul(g,.82),c,(.008,.0065,.005))
    r=h.mix_(st,h.rng(wr,0,1,.55,.27),h.rng(br,.3,.7,.24,.40));h.set(Base_Color=c,Metallic=h.mul(st,h.inv(h.mul(g,.5))),Roughness=h.add(r,h.mul(g,.25)),Normal=h.bump(h.add(h.mul(wr,h.mul(h.inv(st),.55)),h.mul(h.inv(st),.45)),.85,.020))
    return h
q_=crinkle('receiver',1.55)
MT['receiver']=q_.m;MT['sight']=crinkle('sight',1.15,1.15).m;MT['spine']=crinkle('spine',.95).m;MT['guard']=crinkle('guard',1.2,1.15).m
def scorched(name,near=56.0,over=22.0,much=1.0,wear=1.0,base=((.012,.012,.013),(.034,.034,.035))):
    """Blacked steel that is fired too fast: straw, then brown, then a dead grey scale toward the muzzle. Bright on its edges."""
    h=M(name);sp=h.xyz();big,mid,fine=h.noise(.40,4),h.noise(2.6,7,.65),h.noise(55,2,.5,stretch=(.08,1,1))
    c=h.mix(h.rng(mid,.32,.68),*base);t=h.add(h.rng(sp[0],near-over,near,0,1),h.mul(h.math('SUBTRACT',big,.5),.55));t=h.mul(h.math('MULTIPLY',t,1.0,cl=True),much)
    c=h.mix(h.mul(h.rng(t,.12,.45),.42),c,(.062,.042,.024));c=h.mix(h.mul(h.rng(t,.45,.75),.60),c,(.030,.021,.019));c=h.mix(h.mul(h.rng(t,.74,.98),.60),c,(.046,.044,.042))
    fr=h.mul(h.rng(h.noise(7,8,.74),.60,.70),h.rng(big,.60,.40));c=h.mix(h.mul(fr,.6),c,(.120,.056,.025))
    sc=h.mul(h.most(h.rng(h.noise(1.1,2,.5,stretch=(.22,1.2,7.0),dist=.35),.70,.725),h.rng(h.noise(1.3,2,.5,stretch=(1.4,1.2,.20),dist=.5),.715,.74)),h.rng(big,.50,.64))
    w=h.most(h.mul(worn(h),1.25*wear),h.mul(sc,.45*wear));c=h.mix(w,c,(.56,.555,.545));g=grime(h);c=h.mix(h.mul(g,.72),c,(.009,.007,.0055))
    h.set(Base_Color=c,Metallic=h.math('SUBTRACT',1.0,h.most(h.mul(g,.5),h.mul(fr,.45))),Roughness=h.add(h.add(h.rng(mid,.3,.7,.24,.38),h.mul(g,.35)),h.mul(h.rng(t,.5,1.0),.16)),Normal=h.bump(fr,.35,.006,h.bump(fine,.10,.002)));return h
_e=dict(barrel=37.8,barrel_long=48.4,barrel_duck=36.0).get(NAME,37.8)
MT['shield']=scorched('shield',_e).m;MT['barrel']=(scorched('barrel',_e-12,26.0,1.0,.3,((.008,.0075,.007),(.022,.020,.018))) if NAME!='barrel_duck' else scorched('barrel',_e,24.0,1.0,1.1)).m;MT['tube']=scorched('tube',70.0,20.0,.5,.9).m
def hammered(name,near,wear):
    """The ram, the strap: forged black, dished by blows, its high places polished by what it has been through."""
    h=scorched(name,near,6.0,.55,wear,((.020,.019,.019),(.055,.052,.050)));hit=h.noise(2.3,2,.35);n=h.bs.inputs['Normal'].links[0].from_socket
    ding=h.rng(h.noise(3.4,3,.5),.66,.74);h.set(Normal=h.bump(h.math('SUBTRACT',hit,h.mul(ding,.35)),.75,.07,n));return h.m
MT['bulb']=hammered('bulb',_e+5,1.7);MT['strap']=hammered('strap',90.0,1.5);MT['bands']=hammered('bands',_e-2,1.35)
def timberwood(name,light=1.0,cut=0.0):
    """Walnut, brown as the drawing's, soaked with oil and rain. cut: bricked wood: black down in the cuts, its faces rubbed pale."""
    h=M(name);g_=h.noise(.62,7,.62,stretch=(.16,1.5,1.5),dist=1.3);ln=h.noise(5.0,4,.6,stretch=(.05,1.6,1.6));big=h.noise(.28,4)
    c=h.mix(h.rng(g_,.30,.68),tuple(x*light for x in(.046,.018,.0075)),tuple(x*light for x in(.225,.098,.036)));c=h.mix(h.rng(ln,.50,.70,0,.62),c,(.034,.0135,.006))
    c=h.mix(h.rng(big,.50,.72,0,.45),c,tuple(x*light for x in(.33,.155,.060)));c=h.mix(h.mul(worn(h),.55+.25*cut),c,(.46,.27,.13));g=grime(h);c=h.mix(h.mul(g,.80+.15*cut),c,(.010,.0055,.003))
    dent=h.rng(h.noise(1.6,3,.5),.67,.74);h.set(Base_Color=h.mix(h.mul(dent,.6),c,(.036,.015,.007)),Metallic=0.0,Roughness=h.add(h.rng(ln,.4,.7,.34,.54),h.mul(g,.25)),Coat_Weight=.28,Coat_Roughness=.26,Normal=h.bump(h.math('SUBTRACT',1.0,dent),.7,.045,h.bump(ln,.24,.010)));return h.m
MT['stock']=MT['wrist']=timberwood('stock');MT['pump']=timberwood('pump',.92,1.0)
def rubber(name):
    h=M(name);big,peb=h.noise(.7,5),h.noise(26,3,.55);c=h.mix(h.rng(big,.35,.65),(.010,.010,.0105),(.028,.027,.026));cr=h.rng(h.noise(3.2,6,.72,dist=1.0),.60,.66);c=h.mix(h.mul(cr,.6),c,(.080,.074,.067))
    _finish(h,c,0.0,h.rng(big,.42,.66,.66,.50),h.bump(peb,.30,.006,h.bump(h.math('SUBTRACT',1.0,cr),.4,.01)),(.12,.112,.105),.8,(.034,.026,.018));return h.m
MT['pad']=MT['bell']=MT['ringed']=rubber('rubber')
MT['bolt']=LIB['bright_steel']();MT['bars']=LIB['steel']();MT['sightbars']=LIB['ground']()
MT['spinef']=MT['spine'];MT['heel']=MT['endplate']=hammered('heel',90.0,1.3);MT['tenon']=MT['bolt'];MT['nut']=MT['bars'];MT['yokebolts']=MT['spinebolts']=LIB['steel']();MT['cap']=crinkle('cap',1.5).m;MT['eye']=MT['loop']=MT['capscrews']=MT['bars']
if NAME=='stock_cuff':
    h=M('hide');big,mid,peb=h.noise(.7,5),h.noise(4.5,7,.68),h.noise(24,3,.55);c=h.mix(h.rng(mid,.30,.70),(.030,.0092,.0040),(.105,.0330,.0125));c=h.mix(h.mul(h.rng(big,.48,.68),.6),c,(.170,.060,.021));c=h.mix(h.mul(worn(h),.75),c,(.240,.125,.062));g=grime(h);c=h.mix(h.mul(g,.85),c,(.0065,.0035,.0022));cr=h.rng(h.noise(3.0,6,.72,dist=1.2),.60,.66)
    h.set(Base_Color=c,Metallic=0.0,Roughness=h.add(h.rng(big,.42,.66,.58,.38),h.mul(g,.25)),Normal=h.bump(peb,.30,.006,h.bump(h.math('SUBTRACT',1.0,cr),.4,.012)));MT['cuff']=h.m
    h=M('cord');n=h.noise(6,5);h.set(Base_Color=h.mix(h.rng(n,.3,.7),(.030,.017,.010),(.115,.070,.040)),Metallic=0.0,Roughness=.7);MT['lace']=h.m
_L={}
for _k,_v in KINDS.items():
    if _k not in MT:MT[_k]=_L.setdefault(_v,LIB[_v]())
h=M('dial');n_=h.noise(9,4);h.set(Base_Color=(.0022,.0030,.0026),Metallic=0.0,Roughness=h.rng(n_,.4,.7,.07,.14),Coat_Weight=.6,Coat_Roughness=.03);MT['dial']=h.m;MT['rivets']=LIB['steel']()
_c=(22.45,0.22,-10.96);_r=37.31
CAM=dict(hero=((-.35,1,.34),_c,_r*2.3,0,.5),back=((-.55,-1,.40),_c,_r*2.3,0,.5))
STAGE=dict(fstop=9,wall=95,exp=.95)
APART=dict(bolt=(0,-30,0),sbrass=(0,-60,0),shull=(0,-60,0),hbrass=(0,0,60),hred=(0,0,60),follower=(0,0,-90),strap=(0,45,0),strapbolts=(0,45,0),bars=(0,0,-34),tenon=(60,0,0),endplate=(30,0,0),pad=(-60,0,0),cbrass=(0,60,0),cred=(0,60,0),cuff=(0,30,0) if NAME=='stock_cuff' else (0,0,0),lace=(0,-40,0),nut=(60,0,0),bell=(-60,0,0),loop=(-60,0,0),shield=(0,0,60),bulb=(90,0,0),bead=(0,60,60))
APART.update({'%s%d'%(k,i):(0,0,-90) for k in('brass','red') for i in range(1,9)});APART.update(mbrass=(0,0,90),mred=(0,0,90),spring=(0,0,-140))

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
MT['slingeye']=hg_iron('slingeye').m;MT['sling1']=hg_leather('sling1').m;MT['sling1st']=hg_thread('sling1st').m;MT['slingbuckle']=hg_iron('slingbuckle').m;MT['sling2']=hg_leather('sling2').m;MT['sling2st']=hg_thread('sling2st').m
