# Saturn's Chain Saw (make.py writes this beside each piece: change look_all.py, not the copy). A stove's black crinkle, red heat behind its slots, one silver tube, a black bar worn bright along its rails, a chain that has been in things. No words on it.
NAME,PRE='@N@','@P@'
#< ../mp40/look_all.py
#< ../maschine/look_all.py
#< ../tools/look_shared.py
def leather(name):
    """Red leather, black where it has been sweated on, pale along its creases."""
    h=M(name);big,mid,gr=h.noise(.6,5,.6),h.noise(3.4,7,.66),h.noise(22,4,.6,dist=.8);c=h.mix(h.rng(mid,.3,.7),(.115,.0068,.0045),(.235,.0165,.0090));c=h.mix(h.mul(h.rng(big,.46,.68),.75),c,(.042,.0060,.0045));c=h.mix(h.mul(worn(h),.7),c,(.36,.135,.075));g=grime(h);c=h.mix(h.mul(g,.8),c,(.012,.0045,.0032))
    h.set(Base_Color=c,Metallic=0.0,Roughness=h.add(h.rng(big,.4,.66,.40,.58),h.mul(g,.2)),Specular_IOR_Level=.4,Normal=h.bump(gr,.35,.008));return h
def redhot(name):
    """Red enamel on hot iron: scorched black toward the top, the fins' edges bare. A little light of its own, no more."""
    h=M(name);x,y,z=h.xyz();mid,fr=h.noise(2.6,7,.66),h.noise(5,8,.72);c=h.mix(h.rng(mid,.3,.7),(.30,.010,.005),(.62,.040,.012));c=h.mix(h.mul(h.rng(fr,.50,.66),.65),c,(.060,.012,.007));c=h.mix(h.mul(worn(h),.8),c,(.56,.50,.47));g=grime(h);c=h.mix(h.mul(g,.7),c,(.018,.006,.004))
    h.set(Base_Color=c,Metallic=h.mul(worn(h),.6),Roughness=h.rng(mid,.3,.7,.30,.50),Emission_Color=(1.0,.09,.015),Emission_Strength=h.mul(h.rng(mid,.45,.70),.35));return h
def blooded(name):
    """The chain: oiled steel, blue where it has been hot, and what it has been through dried in every joint."""
    h=M(name);big,mid=h.noise(.8,5,.6),h.noise(5,7,.68);c=h.mix(h.rng(mid,.3,.7),(.20,.20,.205),(.42,.42,.425));c=h.mix(h.mul(h.rng(big,.48,.66),.55),c,(.085,.085,.115));c=h.mix(h.mul(worn(h),.95),c,(.86,.855,.845));g=grime(h);c=h.mix(h.mul(g,.9),c,(.030,.0060,.0040))
    h.set(Base_Color=c,Metallic=h.math('SUBTRACT',1.0,h.mul(g,.65)),Roughness=h.add(h.rng(mid,.3,.7,.20,.36),h.mul(g,.3)));return h
if NAME=='body':
    MT['casing']=crinkle('casing',1.5,.85).m;MT['panel']=alloy('panel',1.1,.80).m;MT['pscrews']=bright('pscrews',1.3,.5,.4).m;MT['engine']=redhot('engine').m;MT['guide']=phosphate('guide',1.0,.7).m;MT['dogs']=bright('dogs',1.1,.9,.6).m;MT['handle']=rubber('handle',1.35).m;MT['trigger']=redpaint('trigger',.9).m
    MT['collar']=bright('collar',1.2,.8).m;MT['button']=redpaint('button',.8).m;MT['starter']=phosphate('starter',1.5,1.0).m;MT['pull']=nylon('pull',1.3,.9).m;h=M('cord');n_=h.noise(9,5,.6);h.set(Base_Color=h.mix(h.mul(grime(h),.8),h.mix(h.rng(n_,.3,.7),(.20,.165,.115),(.34,.29,.21)),(.020,.015,.010)),Metallic=0.0,Roughness=.72);MT['cord']=h.m
    MT['tank']=phosphate('tank',1.5,1.3).m;h=M('fuel');n_=h.noise(1.2,4,.6);h.set(Base_Color=h.mix(h.rng(n_,.3,.7),(.42,.008,.006),(.70,.030,.015)),Metallic=0.0,Roughness=.06,Coat_Weight=1.0,Coat_Roughness=.02,Emission_Color=(.8,.02,.01),Emission_Strength=.12);MT['fuel']=h.m
    MT['cap']=nylon('cap',1.5,1.0).m;MT['spanner']=iron('spanner').m;MT['nuts']=bright('nuts',1.2,.7,.4).m;_l=blooded('links').m
    for _i in range(63):MT['link%d'%_i]=_l
elif NAME.startswith('barrel'):
    MT['bar']=phosphate('bar',1.55,.80).m;MT['rivets']=bright('rivets',1.2,.7,.4).m;MT['tusks']=bright('tusks',1.0,1.0,.8).m;MT['tbolts']=bright('tbolts',1.3,.5,.4).m
elif NAME.startswith('front'):
    MT['shoes']=phosphate('shoes',1.5,.95).m;MT['tube']=bright('tube',.9,1.35,.6).m;MT['joint']=rubber('joint',1.0).m;MT['knurl']=alloy('knurl',1.0,1.05).m;MT['shoebolts']=bright('shoebolts',1.3,.6,.4).m;MT['guard']=phosphate('guard',1.5,1.3).m;MT['wrap']=leather('wrap').m;MT['grips']=rubber('grips',1.3).m
else:
    MT['box']=alloy('box',1.0,.70).m if NAME=='stock' else phosphate('box',1.4,1.0).m;MT['pipes']=bright('pipes',.9,1.25,.5).m;MT['flap']=iron('flap').m;MT['exbolts']=bright('exbolts',1.3,.55,.4).m
_c=(@C@);_r=@R@
CAM=dict(hero=((-.35,1,.34),_c,_r*2.3,0,.5),back=((-.55,-1,.40),_c,_r*2.3,0,.5))
STAGE=dict(fstop=12,wall=80,exp=.85)
APART=dict(panel=(0,0,0),pscrews=(0,0,0),engine=(0,160,0),guide=(0,200,0),dogs=(0,-160,0),handle=(-60,0,0),trigger=(-60,60,0),collar=(0,0,60),button=(0,0,100),starter=(-60,60,60),pull=(-100,60,60),cord=(0,240,0),tank=(0,60,0),fuel=(0,90,0),cap=(0,90,-60),spanner=(0,60,-60),nuts=(0,0,0),
    rivets=(0,0,60),tusks=(0,0,120),tbolts=(0,0,180),shoes=(0,0,-60),joint=(0,-60,-60),knurl=(0,0,60),guard=(60,0,0),wrap=(0,0,60),grips=(0,0,60),pipes=(0,0,60),flap=(0,0,60),**{'link%d'%i:(0,0,-120-(i%2)*60) for i in range(63)})
