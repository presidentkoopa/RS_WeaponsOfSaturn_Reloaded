# Saturn's Rotary Cannon (make.py writes this beside each piece: change look_all.py, not the copy). A stove's black crinkle with one brown-red band of paint, two silver drums, red copper behind round holes, one iron tyre. No words on it.
NAME,PRE='@N@','@P@'
#< ../mp40/look_all.py
#< ../maschine/look_all.py
#< ../tools/look_shared.py
if NAME=='body':
    _p=lambda h,x,y,z:h.mul(h.rng(x,-2.70,-2.62),h.rng(x,10.9,10.82));_in=lambda h,x,y,z:h.mul(h.mul(h.rng(h.math('SQRT',h.add(h.math('POWER',y,2.0),h.math('POWER',z,2.0))),5.45,5.35),h.rng(x,26,25.8)),h.rng(x,-10.5,-10.3))
    MT['housing']=crinkle('housing',1.45,.85,also=(_p,(.0165,.0052,.0022),(.0560,.0190,.0078)),red=_in).m;MT['post']=phosphate('post',1.5,.9).m;MT['bead']=whitish('bead').m;MT['nosebolts']=bright('nosebolts',1.3,.55,.4).m;MT['armature']=wound('armature').m;MT['rotor']=bright('rotor',1.0,.95).m
    MT['tyre']=iron('tyre').m;MT['tyrebolt']=bright('tyrebolt',1.3,.6).m;MT['frame']=nylon('frame',1.2).m;MT['grip']=rubber('grip',1.3).m;MT['guard']=phosphate('guard',1.4,.8).m;MT['trigger']=bright('trigger',1.0,.80).m;MT['feeder']=phosphate('feeder',1.35,.85).m;MT['star']=bright('star',1.2,.7).m
    MT['chute']=phosphate('chute',1.4,.75).m;MT['slats']=bright('slats',1.0,1.15).m;MT['cable']=redpaint('cable',.5).m;MT['glands']=bright('glands',1.2,.7).m;MT['screws']=bright('screws',1.3,.5,.4).m;MT['ammobox']=olive('ammobox',1.1).m;MT['latch']=bright('latch',1.2,.6).m
    MT['cbrass']=_b;MT['clead']=_l;_k=phosphate('links',1.4,1.0).m
    for _i in range(1,10):MT['brass%d'%_i]=_b;MT['lead%d'%_i]=_l;MT['link%d'%_i]=_k
    for _i in range(1,21):MT['cap%d'%_i]=_b
elif NAME.startswith('barrel'):
    _n=dict(barrel=42.0,barrel_long=56.0,barrel_three=25.0)[NAME];_p=phosphate('pipes',1.2,1.25,_n,14.0).m
    MT['drum1']=bright('drum1',1.0,1.25,.6).m;MT['drum2']=bright('drum2',1.0,1.15,.6).m;MT['rings']=MT['rings2']=phosphate('rings',1.7,1.0).m;MT['spine']=phosphate('spine',1.0,.6).m;MT['rods']=bright('rods',1.1,.6).m;MT['tipbolts']=bright('tipbolts',1.3,.5).m
    MT['oddbarrel']=bright('oddbarrel',.8,.95,.4).m;MT['cup']=bright('cup',1.0,1.1).m;MT['cage']=bright('cage',1.05,1.0,.8).m
    for _i in range(1,7):MT['barrel%d'%_i]=_p;MT['cone%d'%_i]=phosphate('cones',1.7,1.0,_n,7.0).m if _i==1 else MT['cone1'];MT['plate%d'%_i]=phosphate('plate%d'%_i,1.6,1.1).m
elif NAME.startswith('front'):
    MT['yoke']=crinkle('yoke',1.5,.85).m;MT['carry']=crinkle('carry',1.5,.85).m;MT['bar']=alloy('bar',1.0,1.25).m;MT['bandbolts']=bright('bandbolts',1.3,.6,.4).m;MT['wood']=timberwood('wood',.9).m
elif NAME.startswith('stock'):
    MT['hook']=crinkle('hook',1.4,.85).m;MT['cap']=crinkle('cap',1.4,.85).m;MT['capbolts']=bright('capbolts',1.3,.6,.4).m;MT['arms']=phosphate('arms',1.3,.9).m;MT['pad']=rubber('pad').m;MT['padplate']=phosphate('padplate',1.4,1.0).m
else:
    MT['base']=phosphate('base',1.4,.95).m;MT['tscrews']=bright('tscrews',1.3,.55,.4).m
q=M('glass');q.set(Base_Color=(.10,.02,.01),Roughness=.04,Coat_Weight=1.0,Coat_Roughness=.02,Alpha=.22);MT['glass']=q.m
q=M('cross');q.set(Base_Color=(.8,.03,.02),Emission_Color=(1.0,.06,.03),Emission_Strength=9.0);MT['cross']=q.m
h=M('dial');n_=h.noise(9,4);h.set(Base_Color=(.0022,.0030,.0026),Metallic=0.0,Roughness=h.rng(n_,.4,.7,.07,.14),Coat_Weight=.6,Coat_Roughness=.03);MT['dial']=h.m
_c=(@C@);_r=@R@
CAM=dict(hero=((-.35,1,.34),_c,_r*2.3,0,.5),back=((-.55,-1,.40),_c,_r*2.3,0,.5))
STAGE=dict(fstop=12,wall=80,exp=.85)
APART=dict(armature=(0,160,0),rotor=(0,160,60),trigger=(0,60,-60),star=(0,-160,60),slats=(0,-120,0),chute=(0,-60,0),ammobox=(0,0,-90),latch=(0,60,-90),tyre=(0,0,120),tyrebolt=(0,0,160),cable=(0,120,0),glands=(0,180,-40),cbrass=(90,60,-60),clead=(90,60,-60),nosebolts=(60,0,0),dial=(0,0,60),post=(0,0,60),bead=(0,0,90),
    drum1=(0,0,0),drum2=(60,0,0),rings=(0,0,90),rings2=(0,0,160),spine=(0,160,0),rods=(0,-160,0),tipbolts=(120,0,0),oddbarrel=(0,240,0),bar=(0,0,60),wood=(0,60,0),pad=(-60,0,0),padplate=(-30,0,0),capbolts=(-90,0,0),bandbolts=(0,0,0),cage=(0,0,120),
    **{'brass%d'%i:(0,-200-20*i,0) for i in range(1,10)},**{'lead%d'%i:(60,-200-20*i,0) for i in range(1,10)},**{'link%d'%i:(120,-200-20*i,0) for i in range(1,10)},**{'cap%d'%i:(-60-4*i,0,-90) for i in range(1,21)},**{'barrel%d'%i:(0,0,-60*i) for i in range(1,7)},**{'cone%d'%i:(60,0,-60*i) for i in range(1,7)},**{'plate%d'%i:(0,60*i,60) for i in range(1,4)})
