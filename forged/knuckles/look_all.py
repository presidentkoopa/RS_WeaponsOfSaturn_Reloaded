# Saturn's Knuckles (make.py writes this beside each piece: change look_all.py, not the copy). Steel, turned, polished, and carried for years: bright on its edges, blue-black where it is held; walnut in its back; blood that comes and dries. No words on it.
NAME,PRE='@N@','@P@'
#< ../mp40/look_all.py
#< ../maschine/look_all.py
#< ../tools/look_shared.py
def blood(name,dry):
    h=M(name);a,b=h.noise(3.4,6,.62),h.noise(14,4,.6)
    if dry:c=h.mix(h.rng(a,.3,.7),(.022,.0042,.0030),(.052,.0095,.0055));h.set(Base_Color=c,Metallic=0.0,Roughness=h.rng(b,.3,.7,.62,.86),Specular_IOR_Level=.25,Normal=h.bump(b,.35,.004))
    else:c=h.mix(h.rng(a,.3,.7),(.110,.0028,.0022),(.260,.0060,.0040));h.set(Base_Color=c,Metallic=0.0,Roughness=h.rng(b,.3,.7,.06,.16),Coat_Weight=.8,Coat_Roughness=.04,Normal=h.bump(a,.12,.004))
    return h
def polished(name,dark=1.0,red=None):
    """Good steel: blued once, and the blue rubbed away wherever it meets anything."""
    h=M(name);big,mid,br=h.noise(.9,5,.6),h.noise(4.2,7,.66),h.noise(70,3,.55,stretch=(1,1,.08));c=h.mix(h.rng(mid,.3,.7),(.105*dark,.108*dark,.118*dark),(.215*dark,.218*dark,.230*dark));c=h.mix(h.mul(h.rng(big,.44,.66),.75),c,(.040*dark,.045*dark,.064*dark))
    c=h.mix(h.mul(h.rng(br,.3,.72),.30),c,(.42,.42,.43));fr=h.mul(h.rng(h.noise(11,8,.74),.62,.72),h.rng(big,.60,.44));c=h.mix(h.mul(fr,.7),c,(.095,.048,.027));c=h.mix(h.mul(scratches(h,big),.55),c,(.72,.72,.73));c=h.mix(h.mul(worn(h),1.0),c,(.88,.875,.87));g=grime(h);c=h.mix(h.mul(g,.88),c,(.010,.0075,.006))
    h.set(Base_Color=c,Metallic=h.math('SUBTRACT',1.0,h.most(h.mul(g,.6),h.mul(fr,.45))),Roughness=h.add(h.rng(mid,.3,.7,.16,.30),h.mul(g,.4)),Normal=h.bump(fr,.35,.004,h.bump(br,.08,.001)));return h
if NAME=='body':
    MT['iron']=polished('iron',.80).m;MT['walnut']=timberwood('walnut',.85).m;MT['pins']=_b;MT['staples']=iron('staples').m
    for _i in(1,2,3):MT['blood%d'%_i]=blood('blood%d'%_i,False).m;MT['dry%d'%_i]=blood('dry%d'%_i,True).m
    MT['hot']=glows('hot',(.95,.10,.012),1.0).m
else:
    MT['face']=polished('face',1.0 if NAME!='front_bull' else .70).m;MT['fscrews']=bright('fscrews',1.3,.6,.4).m;MT['ring']=_b
_c=(@C@);_r=@R@
CAM=dict(hero=((.75,-1,.5),_c,_r*2.3,0,.5),back=((-.55,-1,.40),_c,_r*2.3,0,.5))
STAGE=dict(fstop=12,wall=40,exp=.85)
APART=dict(walnut=(0,-20,0),pins=(0,-30,0),staples=(0,20,0),ring=(20,0,0),fscrews=(10,0,0),**{'blood%d'%i:(0,0,20*i) for i in(1,2,3)},**{'dry%d'%i:(0,0,-20*i) for i in(1,2,3)},hot=(30,0,0))
