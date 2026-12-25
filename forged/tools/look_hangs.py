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
