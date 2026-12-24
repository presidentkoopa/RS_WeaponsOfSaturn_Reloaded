# Surfaces the later guns of this set share ("#< ../tools/look_shared.py" in a gun's look_all.py puts them there). crinkle is the Riot Gun's.

def crinkle(name,chips=1.0,grain=1.0,tone=1.0,also=None,red=None):
    """Wrinkle paint: a hard black skin of little worms, dull in the valleys and glossy on the backs. Where it has been hit it is gone, in flakes with a step at their edge, down to steel."""
    h=M(name);big,mid,spot=h.noise(.42,5,.6),h.noise(3.4,7,.66),h.noise(5.2,7,.74)
    w1=h.noise(13*grain,3,.5,dist=1.6);w2=h.noise(27*grain,2,.5,dist=.9);wr=h.add(h.mul(h.rng(w1,.36,.62),.72),h.mul(h.rng(w2,.38,.62),.28))
    c=h.mix(wr,(.0022*tone,.0023*tone,.0025*tone),(.0105*tone,.0107*tone,.0112*tone));c=h.mix(h.rng(big,.48,.72,0,.45),c,(.019*tone,.019*tone,.0185*tone))
    if also is not None:m_=also[0](h,*h.xyz());c=h.mix(m_,c,h.mix(wr,h.mix(h.rng(big,.4,.66),also[1],tuple(x*.6 for x in also[1])),also[2]))          # another paint somewhere: (where, its valleys, its backs)
    k=h.add(h.mul(worn(h),.92*chips),h.mul(h.rng(spot,.54,.80),.40*chips))
    sc=h.most(h.rng(h.noise(1.1,2,.5,stretch=(.22,1.2,7.0),dist=.35),.715,.735),h.rng(h.noise(1.3,2,.5,stretch=(1.4,1.2,.20),dist=.5),.725,.745));sc=h.mul(sc,h.rng(big,.46,.60))
    k=h.most(k,h.mul(sc,.66*chips));st=h.rng(k,.545,.585);rim=h.mul(h.rng(k,.47,.545),h.inv(st))
    br=h.noise(9,5,.6,stretch=(.35,1,1));steel=h.mix(h.rng(br,.3,.7),(.30,.30,.305),(.58,.58,.585));steel=h.mix(h.mul(h.rng(h.noise(6,8,.74),.60,.72),.6),steel,(.115,.058,.028))
    c=h.mix(h.mul(rim,.7),c,(.060,.052,.046));c=h.mix(st,c,steel);g=grime(h);c=h.mix(h.mul(g,.82),c,(.008,.0065,.005))
    me=h.mul(st,h.inv(h.mul(g,.5)))
    if red is not None:q=red(h,*h.xyz());c=h.mix(q,c,h.mix(h.rng(mid,.3,.7),(.33,.007,.004),(.62,.020,.010)));me=h.mul(me,h.inv(q))
    r=h.mix_(st,h.rng(wr,0,1,.55,.27),h.rng(br,.3,.7,.24,.40));h.set(Base_Color=c,Metallic=me,Roughness=h.add(r,h.mul(g,.25)),Normal=h.bump(h.add(h.mul(wr,h.mul(h.inv(st),.55)),h.mul(h.inv(st),.45)),.85,.020))
    return h
def rubber(name,rub=1.0):
    """Black rubber: chalky, cracked fine, polished where a hand lives."""
    h=M(name);big,peb,mid=h.noise(.7,5),h.noise(26,3,.55),h.noise(3.4,7,.66);c=h.mix(h.rng(big,.35,.65),(.0085,.0085,.0088),(.023,.022,.0215));cr=h.rng(h.noise(3.2,6,.72,dist=1.0),.60,.66);c=h.mix(h.mul(cr,.6),c,(.066,.061,.055))
    c=h.mix(h.mul(worn(h),.6*rub),c,(.115,.108,.100));g=grime(h);c=h.mix(h.mul(g,.7),c,(.030,.023,.016));h.set(Base_Color=c,Metallic=0.0,Roughness=h.add(h.rng(big,.42,.66,.62,.44),h.mul(g,.2)),Specular_IOR_Level=.35,Normal=h.bump(peb,.25,.005,h.bump(h.math('SUBTRACT',1.0,cr),.4,.01)));return h
def wound(name):
    """Copper wire under red lacquer: glossy, dark between the turns, bare where a brush has rubbed."""
    h=M(name);a,b=h.noise(2.2,6,.62),h.noise(18,4,.6,stretch=(.3,1,1));c=h.mix(h.rng(a,.3,.7),(.42,.060,.022),(.78,.205,.085));c=h.mix(h.mul(h.rng(b,.45,.7),.5),c,(.86,.36,.19));g=grime(h);c=h.mix(h.mul(g,.85),c,(.035,.006,.004));c=h.mix(h.mul(worn(h),.6),c,(.92,.48,.30))
    h.set(Base_Color=c,Metallic=h.math('SUBTRACT',.95,h.mul(g,.5)),Roughness=h.rng(a,.3,.7,.20,.36),Coat_Weight=.35,Coat_Roughness=.10);return h
def alloy(name,wear=1.0,tone=1.0):
    """Cast grey metal, brushed by gloves: soft and pale, knurls full of black."""
    h=M(name);big,mid,fine=h.noise(.5,5,.6),h.noise(3.0,7,.66),h.noise(40,3,.6);c=h.mix(h.rng(mid,.3,.7),(.185*tone,.187*tone,.192*tone),(.330*tone,.332*tone,.338*tone));c=h.mix(h.rng(big,.45,.70,0,.5),c,(.120*tone,.120*tone,.122*tone));c=h.mix(h.mul(worn(h),.9*wear),c,(.80,.80,.805));c=h.mix(h.mul(scratches(h,big),.5),c,(.70,.70,.71));g=grime(h);c=h.mix(h.mul(g,.92),c,(.010,.0085,.007))
    h.set(Base_Color=c,Metallic=h.math('SUBTRACT',1.0,h.mul(g,.6)),Roughness=h.add(h.rng(mid,.3,.7,.34,.50),h.mul(g,.35)),Normal=h.bump(fine,.18,.003));return h

if NAME=='nothing':pass
