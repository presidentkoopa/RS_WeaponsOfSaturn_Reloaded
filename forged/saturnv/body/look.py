# Saturn's Saturn V (make.py writes this beside each piece: change look_all.py, not the copy). Black iron that has been through fire: dull rings, a bell burnt to straw and blue at its lip; copper on its back; near-black rockets with a red band each. No words on it.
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
_c=(6.49,-3.25,-4.83);_r=24.68
CAM=dict(hero=((-.35,1,.34),_c,_r*2.3,0,.5),back=((-.55,-1,.40),_c,_r*2.3,0,.5))
STAGE=dict(fstop=12,wall=80,exp=.85)
APART=dict(nose=(60,0,0),rods=(0,0,60),clips=(0,0,120),lid=(0,60,0),hinge=(0,60,60),chain=(0,140,0),chainbolt=(0,160,0),cradle=(0,-160,-60),axle=(0,-220,-60),trigger=(0,60,-60),dial=(0,0,60),drum=(0,-60,-60),bell=(60,0,0),post=(0,0,60),knuckle=(0,0,60),strut=(0,60,0),pad=(0,0,-60),hoop=(0,60,0),wrap=(0,120,0),wood=(0,0,-60),brake=(60,0,0),seeker=(0,-60,0),redglass=(60,-60,0),eyeglass=(-60,-60,0),loop=(-60,0,0),
    **{'%s%d'%(k,i):(60*j,-120-12*i,-120) for j,k in enumerate(('rocket','bright','band','nozzle')) for i in range(1,13)})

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
MT['chaintail']=iron('chaintail').m
