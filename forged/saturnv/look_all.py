# Saturn's Saturn V (make.py writes this beside each piece: change look_all.py, not the copy). Black iron that has been through fire: dull rings, a bell burnt to straw and blue at its lip; copper on its back; near-black rockets with a red band each. No words on it.
NAME,PRE='@N@','@P@'
#< ../mp40/look_all.py
#< ../maschine/look_all.py
#< ../tools/look_shared.py
def burnt(name,near,over=14.0,wear=1.0,tone=1.0,mouth=None):
    """Gun-black toward the breech; toward the mouth heat has drawn it straw, then plum, then blue, then grey scale. mouth: (where x starts, the bore's cone) soot inside."""
    h=M(name);big,mid,fine=h.noise(.38,5,.6),h.noise(2.4,7,.66),h.noise(55,3,.6);x,y,z=h.xyz()
    c=h.mix(h.rng(mid,.3,.7),(.0125*tone,.0128*tone,.0138*tone),(.0320*tone,.0330*tone,.0355*tone));c=h.mix(h.mul(h.rng(big,.46,.68),.7),c,(.0085*tone,.0085*tone,.0090*tone))
    t=h.rng(h.add(x,h.mul(h.math('SUBTRACT',big,.5),5.0)),near-over,near)
    c=h.mix(h.mul(h.rng(t,.05,.30),.75),c,(.150,.085,.030));c=h.mix(h.mul(h.rng(t,.30,.50),.80),c,(.085,.026,.040));c=h.mix(h.mul(h.rng(t,.50,.72),.80),c,(.026,.036,.085));c=h.mix(h.mul(h.rng(t,.74,1.0),.85),c,(.085,.080,.074))
    fr=h.mul(h.rng(h.noise(6,8,.74),.61,.71),h.rng(big,.60,.44));c=h.mix(h.mul(fr,.6),c,(.090,.046,.026));e=h.mul(worn(h),1.25*wear);w=h.most(h.rng(e,.28,.82),h.mul(scratches(h,big),.55*wear));c=h.mix(w,c,(.60,.595,.59));g=grime(h);c=h.mix(h.mul(g,.72),c,(.0060,.0052,.0046))
    me=h.math('SUBTRACT',h.add(.72,h.mul(w,.28)),h.most(h.mul(g,.4),h.mul(fr,.4)));ro=h.add(h.math('SUBTRACT',h.rng(big,.40,.66,.46,.30),h.mul(w,.16)),h.mul(g,.22))
    if mouth is not None:k=mouth(h,x,y,z);c=h.mix(k,c,h.mix(h.rng(mid,.3,.7),(.0040,.0036,.0034),(.0140,.0115,.0095)));me=h.mul(me,h.math('SUBTRACT',1.0,h.mul(k,.7)));ro=h.mix_(k,ro,h.val(.62)) if hasattr(h,'val') else ro
    h.set(Base_Color=c,Metallic=me,Roughness=ro,Normal=h.bump(fr,.35,.006,h.bump(fine,.20,.003)));return h
def leather(name):
    """Red leather, black where it has been sweated on, pale along its creases."""
    h=M(name);big,mid,gr=h.noise(.6,5,.6),h.noise(3.4,7,.66),h.noise(22,4,.6,dist=.8);c=h.mix(h.rng(mid,.3,.7),(.115,.0068,.0045),(.235,.0165,.0090));c=h.mix(h.mul(h.rng(big,.46,.68),.75),c,(.042,.0060,.0045));c=h.mix(h.mul(worn(h),.7),c,(.36,.135,.075));g=grime(h);c=h.mix(h.mul(g,.8),c,(.012,.0045,.0032))
    h.set(Base_Color=c,Metallic=0.0,Roughness=h.add(h.rng(big,.4,.66,.40,.58),h.mul(g,.2)),Specular_IOR_Level=.4,Normal=h.bump(gr,.35,.008));return h
if NAME=='body':
    _r=lambda h,y,z:h.math('SQRT',h.add(h.math('POWER',y,2.0),h.math('POWER',z,2.0)))
    MT['breech']=crinkle('breech',1.5,.85).m;MT['nose']=phosphate('nose',1.4,1.0).m;MT['rods']=copper('rods').m;MT['clips']=bright('clips',1.2,.75,.4).m;MT['lid']=bright('lid',1.1,.85).m;MT['hinge']=bright('hinge',1.3,.5).m;MT['chain']=iron('chain').m;MT['chainbolt']=iron('chainbolt').m;MT['cradle']=phosphate('cradle',1.5,1.1).m;MT['axle']=bright('axle',1.1,.8).m
    MT['lower']=nylon('lower',1.2).m;MT['grip']=rubber('grip',1.3).m;MT['guard']=phosphate('guard',1.4,.8).m;MT['trigger']=bright('trigger',1.0,.80).m;MT['screws']=bright('screws',1.3,.5,.4).m;MT['drum']=bright('drum',1.05,1.05,.7).m
    _k=phosphate('rocket',.8,.75).m;_g=bright('brights',.8,1.2,.2).m;_n=copper('nozzle').m;_d=redpaint('bands',.7).m
    for _i in range(1,13):MT['rocket%d'%_i]=_k;MT['bright%d'%_i]=_g;MT['band%d'%_i]=_d;MT['nozzle%d'%_i]=_n
elif NAME.startswith('barrel'):
    _n=dict(barrel=37.0,barrel_long=46.0,barrel_short=17.0)[NAME]
    MT['ribs']=burnt('ribs',_n+4,30.0,1.35,1.0).m;MT['bell']=burnt('bell',_n,13.0,1.35,1.05).m;MT['tube']=burnt('tube',_n,15.0,1.25,1.0).m;MT['brake']=burnt('brake',_n,9.0,1.4,1.05).m;MT['post']=phosphate('post',1.4,.9).m
elif NAME.startswith('front'):
    MT['yoke']=phosphate('yoke',1.4,1.05).m;MT['knuckle']=alloy('knuckle',1.0,1.1).m;MT['strut']=phosphate('strut',1.3,.8).m;MT['bandbolts']=bright('bandbolts',1.3,.6,.4).m;MT['wood']=timberwood('wood',.9).m;MT['hoop']=phosphate('hoop',1.4,.9).m;MT['wrap']=leather('wrap').m
elif NAME.startswith('stock'):
    MT['hook']=crinkle('hook',1.45,.85).m;MT['pad']=leather('pad').m;MT['capbolts']=bright('capbolts',1.3,.6,.4).m;MT['cone']=burnt('cone',40.0,14.0,1.4,1.0).m;MT['cap']=crinkle('cap',1.4,.85).m;MT['eyelet']=phosphate('eyelet',1.4,.8).m;MT['loop']=bright('loop',1.1,.75).m
else:
    MT['base']=phosphate('base',1.4,.95).m;MT['seeker']=nylon('seeker',1.4,.8).m;MT['tscrews']=bright('tscrews',1.3,.55,.4).m;MT['redglass']=glows('redglass',(.62,.010,.007),.5).m
    h=M('eyeglass');h.set(Base_Color=(.010,.020,.030),Metallic=0.0,Roughness=.05,Coat_Weight=1.0,Coat_Roughness=.02);MT['eyeglass']=h.m
q=M('glass');q.set(Base_Color=(.10,.02,.01),Roughness=.04,Coat_Weight=1.0,Coat_Roughness=.02,Alpha=.22);MT['glass']=q.m
q=M('cross');q.set(Base_Color=(.8,.03,.02),Emission_Color=(1.0,.06,.03),Emission_Strength=9.0);MT['cross']=q.m
h=M('dial');n_=h.noise(9,4);h.set(Base_Color=(.0022,.0030,.0026),Metallic=0.0,Roughness=h.rng(n_,.4,.7,.07,.14),Coat_Weight=.6,Coat_Roughness=.03);MT['dial']=h.m
_c=(@C@);_r=@R@
CAM=dict(hero=((-.35,1,.34),_c,_r*2.3,0,.5),back=((-.55,-1,.40),_c,_r*2.3,0,.5))
STAGE=dict(fstop=12,wall=80,exp=.85)
APART=dict(nose=(60,0,0),rods=(0,0,60),clips=(0,0,120),lid=(0,60,0),hinge=(0,60,60),chain=(0,140,0),chainbolt=(0,160,0),cradle=(0,-160,-60),axle=(0,-220,-60),trigger=(0,60,-60),dial=(0,0,60),drum=(0,-60,-60),bell=(60,0,0),post=(0,0,60),knuckle=(0,0,60),strut=(0,60,0),pad=(0,0,-60),hoop=(0,60,0),wrap=(0,120,0),wood=(0,0,-60),brake=(60,0,0),seeker=(0,-60,0),redglass=(60,-60,0),eyeglass=(-60,-60,0),loop=(-60,0,0),
    **{'%s%d'%(k,i):(60*j,-120-12*i,-120) for j,k in enumerate(('rocket','bright','band','nozzle')) for i in range(1,13)})
