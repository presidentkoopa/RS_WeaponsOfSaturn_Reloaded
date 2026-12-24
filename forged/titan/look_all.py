# Saturn's Titan (make.py writes this beside each piece: change look_all.py, not the copy). White enamel on black slab, chipped to iron; grey plates; one cheek of stair tread; bronze and brass; green cold fire. The white plate is bare: no words on it.
NAME,PRE='@N@','@P@'
#< ../mp40/look_all.py
#< ../maschine/look_all.py
#< ../tools/look_shared.py
#< ../nova/look_all.py
def enamel(name,chips=1.0):
    """White, baked on thick, gone the colour of teeth; it comes off in shells: a grey primer, then rust, then iron."""
    h=M(name);big,mid,spot=h.noise(.42,5,.6),h.noise(2.6,7,.66),h.noise(3.6,8,.74);c=h.mix(h.rng(mid,.3,.7),(.43,.425,.395),(.60,.595,.565));c=h.mix(h.mul(h.rng(big,.46,.68),.65),c,(.335,.318,.270));st=h.noise(1.3,5,.6,stretch=(1.6,1.6,.16));c=h.mix(h.mul(h.rng(st,.56,.72),.45),c,(.215,.165,.110))
    k=h.add(h.mul(h.mul(h.rng(h.bend,.025,.15),h.rng(h.noise(6.5,6,.68),.40,.60,.15,1.0)),.50*chips),h.mul(h.mul(h.rng(spot,.535,.625),h.rng(big,.40,.58,.20,1.0)),.40*chips));sc=h.mul(scratches(h,big),.68*chips);k=h.most(k,sc);pr=h.rng(k,.285,.315);ir=h.rng(k,.375,.410);iron_=h.mix(h.rng(h.noise(6,8,.74),.45,.68),(.33,.325,.32),(.115,.052,.024))
    c=h.mix(pr,c,(.105,.104,.100));c=h.mix(ir,c,iron_);g=grime(h);c=h.mix(h.mul(g,.86),c,(.022,.017,.012));h.set(Base_Color=c,Metallic=h.mul(ir,.85),Roughness=h.add(h.mix_(pr,h.rng(big,.4,.66,.22,.36),.48),h.mul(g,.3)),Coat_Weight=.12,Coat_Roughness=.12,Normal=h.bump(h.math('SUBTRACT',1.0,h.most(h.mul(pr,.5),ir)),.6,.012));return h
def greyplate(name):return phosphate(name,1.45,4.2)
_green=((.006,.30,.016),(.060,.90,.090))
_fire=coldfire('gfire',1.0,*_green).m
if NAME=='body':
    MT['hull']=slab('hull',1.4,1.0).m;MT['canopy']=enamel('canopy',1.55).m;MT['post']=slab('post',1.4,.9).m;MT['spine']=slab('spine',1.35,1.05).m;MT['block']=bronze('block').m;MT['slit']=glows('slit',(.80,.012,.008),1.2).m;MT['keystone']=enamel('keystone',1.6).m
    MT['cheek']=greyplate('cheek').m;MT['tread']=iron('tread').m;MT['bolts']=bright('bolts',1.3,.6,.4).m;MT['stitches']=brassy('stitches').m;MT['lampblock']=slab('lampblock',1.3,.8).m;MT['lamps']=glows('lamps',(.80,.012,.008),1.2).m;MT['pads']=timberwood('pads',.8).m;MT['grip']=rubber('grip',1.2).m
    MT['guard']=slab('guard',1.4,.9).m;MT['trigger']=bright('trigger',1.0,.8).m;MT['core']=_fire;MT['hoops']=iron('hoops').m;MT['wheel']=slab('wheel',1.5,.85).m;MT['screenbars']=glows('screenbars',(.030,.30,.045),.35).m
    _w=coldfire('windows',1.1,*_green).m
    for _i in range(1,9):MT['window%d'%_i]=_w
elif NAME.startswith('barrel'):
    _n=dict(barrel=32.0,barrel_long=46.0,barrel_short=19.0)[NAME]
    MT['ribs']=bright('ribs',1.05,1.05,.6).m if NAME!='barrel_short' else phosphate('ribs',1.5,1.3,19.0,8.0).m;MT['over']=bright('over',1.0,1.25,.6).m;MT['under']=phosphate('under',1.4,.7).m;MT['mouth']=slab('mouth',1.5,.9).m;MT['lens']=_fire
elif NAME.startswith('front'):
    MT['towers']=slab('towers',1.4,1.0).m;MT['plates']=greyplate('plates').m;MT['pscrews']=bright('pscrews',1.3,.6,.4).m;MT['brassedge']=brassy('brassedge').m;MT['electrodes']=copper('electrodes').m;MT['tips']=coldfire('tips',1.2,*_green).m;MT['tubes']=_fire;MT['ringbolts']=bright('ringbolts',1.3,.6,.4).m
    MT['yoke']=slab('yoke',1.45,1.0).m;MT['grips']=rubber('grips',1.3).m;MT['wrap']=copper('wrap').m
elif NAME.startswith('stock'):
    MT['loop']=slab('loop',1.45,1.05).m;MT['ribsback']=rubber('ribsback',1.0).m;MT['capbolts']=bright('capbolts',1.3,.6,.4).m;MT['shoulder']=enamel('shoulder',1.55).m;MT['pad']=rubber('pad',.9).m;MT['end']=slab('end',1.4,1.0).m
else:
    MT['base']=slab('base',1.4,.95).m;MT['tscrews']=bright('tscrews',1.3,.55,.4).m
q=M('glass');q.set(Base_Color=(.02,.10,.03),Roughness=.04,Coat_Weight=1.0,Coat_Roughness=.02,Alpha=.22);MT['glass']=q.m
q=M('cross');q.set(Base_Color=(.8,.03,.02),Emission_Color=(1.0,.06,.03),Emission_Strength=9.0);MT['cross']=q.m
h=M('dial');n_=h.noise(9,4);h.set(Base_Color=(.0018,.0065,.0026),Metallic=0.0,Roughness=h.rng(n_,.4,.7,.07,.14),Coat_Weight=.6,Coat_Roughness=.03);MT['dial']=h.m
_c=(@C@);_r=@R@
CAM=dict(hero=((-.35,1,.34),_c,_r*2.3,0,.5),back=((-.55,-1,.40),_c,_r*2.3,0,.5))
STAGE=dict(fstop=12,wall=80,exp=.85)
APART=dict(canopy=(0,0,60),post=(0,0,120),dial=(0,0,160),screenbars=(0,0,200),block=(0,0,60),slit=(0,0,100),keystone=(0,0,60),cheek=(0,60,0),tread=(0,-60,0),bolts=(0,0,0),stitches=(0,0,0),lampblock=(-60,0,0),lamps=(-90,0,0),pads=(0,0,-60),trigger=(0,60,-60),core=(0,160,0),hoops=(0,220,0),wheel=(0,120,0),
    over=(0,0,60),under=(0,0,-60),mouth=(60,0,0),lens=(120,0,0),plates=(0,0,0),pscrews=(0,0,0),brassedge=(0,0,60),electrodes=(60,0,0),tips=(90,0,0),tubes=(0,0,120),grips=(0,0,60),wrap=(0,0,60),ringbolts=(60,0,0),ribsback=(-60,0,0),pad=(-60,0,0),**{'window%d'%i:(0,170+10*i,0) for i in range(1,9)})
