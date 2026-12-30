// ONE GUN, WHATEVER IT IS. Every gun of a set is a class of its own made by forge2/gun.py; all it says is its numbers (Fit) and its
// sprites. Everything a hand can do with it is here.
//
// THE PARTS MOVE THEMSELVES. Each part is its own layer, and the engine asks where every layer is each FRAME (ModifyBobLayer3D), so the
// bolt, the slide, the magazine and the kick are smooth at any frame rate.
//
// THE RELOAD is the RSQ sets' (distances: rsr/vreload.zs). Magazine: pull it (or press reload), take a new one from your belt with the
// free hand's trigger, push it up the well, rack if the gun ran dry. Shells: take a few from your belt and touch each to the port.
class WOSF_Gun : Weapon abstract
{
	const L_HAND = 2310; const L_MAG = 2311; const L_BOLT = 2312; const L_RACK = 2313; const L_TRIG = 2314; const L_SEL = 2315;
	const WET = 1050;                                           // tics before what is on the knuckles has dried
	const L_OFF = 2316; const L_GLASS = 2317; const L_FLASH = 2318; const L_HEAT = 2319; const L_SPIN = 2320; const L_TUBE = 2322; const L_HULL = 2323; const L_LEVER = 2324;
	const IDLE = 0; const DROP = 1; const EMPTY = 2; const CARRY = 3; const INSERT = 4; const OUTHAND = 5; const BYSELF = 6;
	const POUCH_MIN = 20.0; const LEAVE_BELOW = 9.0;
	// how forgiving a reload is: BD22 VR's own numbers (rsr_assist.zs), which he plays with. Reload Assist scales them all, as there
	const CAPTURE = 8.0; const TILT = 180.0; const SEATFRAC = 0.60; const PULLFRAC = 0.70; const LEAVE_MUL = 1.5; const MOUTH = 6.0; const REACH = 11.0;
	const SEAT = 0.6; const GRAB = 10.0; const GRAB_PUMP = 11.0; const LEAVE_HANDLE = 12.0; const RACKED = 0.85; const SPRING = 4.0; const DROP_CM = 24.0; const PULL_CM = 5.5; const SNAP_CM = 3.2; const TOSS_CM = 4.0; const TOSS_DEG = 52.0; const AIR = 9.0;
	const TOSS_UP = 1; const TOSS_HELD = 2; const TOSS_BACK = 3;
	const PORT_NEAR = CAPTURE; const PORT_AWAY = CAPTURE * 1.2;
	const MAGAZINE = 0; const SHELLS = 1; const BELT = 2;    // loading
	const HANDLE = 0; const SLIDE = 1; const PUMP = 2; const BREAKS = 3; // works
	const SINGLE = 1; const FULLAUTO = 2; const SELECTOR = 3;// modes

	// ---- what the design says (Fit)
	int boom, echoed; String loud;            // what its shot looks like (fx.zs), and which of its sounds has a bigger one for Ballistics
	String code, snd, feeds, doom2s, grip;   // its sprites' first three letters; its sounds' path; the ammo it may use, first found wins; its name in the hands' grips
	int loading, works, modes, clipSize, shotDamage, pellets, grabs;
	double spreadOne, spreadTwo, zeroCm, kickCm, kickDeg, rackCm, boltCm;
	Vector3 muzzleAt, portAt, wellAt, magTopAt, magGrabAt, magWay, knobAt, sightAt, heldTopAt, heldAxis;
	bool hasMag, hasBolt, hasRack, hasTrig, hasSel, hasGlass, hasOff, hasHeat, hasSpin, hasPull, dice;
	int restTics;                    // a shot's tics but the first
	int refillBy, refillEach;        // it fills itself while it is in the hand and quiet: so many, every so many tics
	Name weakKind, weakFull; bool thin;      // what it shoots with nothing left (gathered to the full: the second), and whether this shot is one
	bool buildSays;                  // it has a sound of its own for building up, and the shot's is heard when it goes (sounds=dict(build=))
	int perShot, chargeTics;         // what a shot costs, and how long it builds up first
	double wideDeg, highDeg;         // Doom's own scatter: degrees either way, sideways and up
	Vector3 hingeAt;                 // where a gun breaks open; rackCm is then degrees
	bool swings;                     // it opens to the left, round a line along the gun through hingeAt: a revolver's cylinder on its crane (Gun.swings)
	double swingOut;                 // and slides out so many cm more on it, till a loader has room beside the frame (Gun.swing_out)
	double spinRate; Vector3 spinAt; // barrels: degrees a tic, and a point on their axle
	bool drumFed; int chambers; double turnGoal;   // a revolver: the part that spins is its cylinder, and goes round by one with each shot
	Name casingKind, magKind, puffKind, missileKind;
	Color flashColor;

	// ---- how it is now
	int rounds, empties; bool chamber, magIn, full, loaded, spent, locked;
	int handful;                     // a gun fed one by one: how many the hand takes, and puts in at a touch (0: the setting Shells Per Insert)
	bool drumSwaps, drumOut; Name drumKind; Vector3 bayAt, drumHeld; double drumBy, drumWas;      // its whole cylinder comes out and another goes in: DrumWork
	int phase, clock;                // clock: the rounds in the magazine (or the shells) in the hand, or tics
	double magOut, magWas, rack, rackWas, bolt, boltWas, kick, kickWas, grabAt;
	int sinceShot, counts; double slideIn, slideWas;               // counts: how many rounds its model can show, one by one
	Weapon mate; bool going, spentPull;                      // the gun that was in the other hand, whether this one is on its way down, and a trigger that is no shot
	int cupStill; bool cupped, shouldered, upright;                        // how it is held, with no button (HowHeld)
	bool racking, pulled, wasOff, wasRel, away, braced, exact, classic, heldOver, opened, wasOn;
	int snap;          // a pump worked with one hand
	int tossing, tossClock; double toss, tossWas;   // thrown up and caught by the pump: 0 in the grip, 1 hanging by it
	double shake, turn, turnWas, turnBy, heat, heatWas, recoil, assist;
	double low, lowWas; bool begun;      // 1 away, 0 up: how far down it is as it comes up or goes
	int marks, gore, goreAge;            // what stays on it after a blow (melee.zs): how many pictures of it there are, how much, how old
	bool hasSuited;                      // knuckles: there is a second picture of them, on the avatar's gauntlet
	bool hasLever, hasSafe; int safeOff, letGo; // a pistol's small parts, and tics until the thumb takes its safety off
	int stack;                           // rounds seen in its magazine
	int tubeBy;                          // 1: what is seen in its window is a share of what is in it, not one for one
	int cycle, building; bool bareFist;
	int flash, flashTurn;
	class<Ammo> feed;

	// A SECOND KIND OF SHOT (forge2/gun.py, Shot; his 2026-12-24 14:18, after Project Brutality's guns, docs/PB_GUNS.md): a slug, a sniper's round, a burst, two rockets at once, with its own damage, pellets,
	// spread, price and pace. It is on alt fire, or it is one more stop of the switch; and it may want an attachment on the gun (kNeeds). A gun without any has kindN 0 and is as it was.
	const SHOTKINDS = 4;
	int kindN, sel, altAsk, shotOf, burstLeft, burstWait; bool altLock, kept;      // sel: where the switch stands: 0 its own way, 1 single shots, 2 and up the kinds. shotOf: whose shot it was: 0 its own, then the kinds from 1
	String kName[SHOTKINDS]; Name kMissile[SHOTKINDS], kNeeds[SHOTKINDS];
	bool kAlt[SHOTKINDS], kAuto[SHOTKINDS], kSound[SHOTKINDS];
	int kDamage[SHOTKINDS], kPellets[SHOTKINDS], kTics[SHOTKINDS], kUse[SHOTKINDS], kBurst[SHOTKINDS], kGap[SHOTKINDS], kBoom[SHOTKINDS];
	double kOne[SHOTKINDS], kTwo[SHOTKINDS], kFan[SHOTKINDS], kKick[SHOTKINDS];
	bool KindHere(int k)
	{
		if (k < 0 || k >= kindN) return false;
		if (kNeeds[k] == 'None') return true;
		for (int i = 0; i < PLACES; i++) if (fitted[i] == kNeeds[k]) return true;
		return false;
	}
	int AltKind() { for (int k = 0; k < kindN; k++) if (kAlt[k] && KindHere(k)) return k + 1; return 0; }
	bool SelGood(int s) { return s == 0 || (s == 1 && modes == SELECTOR && !mixed) || (s >= 2 && KindHere(s - 2) && !kAlt[s - 2]); }
	void SetSel(int s)
	{
		sel = s;
		if (s >= 2 && !kShell[s - 2]) full = kAuto[s - 2];
		else full = modes == SELECTOR ? s == 0 : modes != SINGLE;
	}
	// is there enough in it for that kind? (Its own shot has been asked about already: CanShoot)
	bool Enough(int kind)
	{
		int n = kind > 0 ? kUse[kind - 1] : 1;
		if (n <= 1) return true;
		if (Direct()) return Endless() || Spare() >= n * Costs();
		return works == BREAKS ? rounds >= n * Costs() : rounds >= n - 1;
	}

	Default
	{
		Weapon.AmmoUse 0;
		Weapon.Kickback 60;
		Weapon.BobStyle "InverseSmooth";
		+WEAPON.AMMO_OPTIONAL
		+WEAPON.NOAUTOFIRE
	}

	virtual void Fit() { }
	virtual bool Swing(PlayerPawn p) { return false; }          // true: it does not shoot, and has done what it does
	virtual void Extra(PlayerPawn p) { }
	virtual bool Hidden() { return false; }
	virtual Name Helper() { return 'None'; }                    // what the free hand holds meanwhile, by its name: a lighter, the ring of a wire (things.py, during=)
	Vector3 wireAt;                                             // and where on this the wire comes out
	virtual void Caught(PlayerPawn p) { }                      // what was thrown is back
	virtual clearscope int SpinFrame() { return -1; }
	override void BeginPlay() { Super.BeginPlay(); Fit(); }
	// Dropped, or taken by a script, in the middle of a reload: it went with the reload in it, and picked up again it came up with a magazine in a hand that had none (Brutal Wolfenstein's lane, read in
	// the code). What the hand held goes back into the pocket, while he is still its owner. A gun that is not in a hand was put away whole already
	override void DetachFromOwner()
	{
		let p = PlayerPawn(owner);
		// THE MAIN HAND IS EMPTY BY NOW: the engine takes the gun out of ReadyWeapon first and asks this after (player_inventory.zs, RemoveInventory). It asked "is it still in his hand", so for a main gun it never
		// ran: dropped with a new magazine in the other hand, those rounds were gone from the pocket, and fell to the floor when he took the gun up again (Brutal Wolfenstein's launch, 2026-12-26: 120 before, 112 after)
		let now = p && p.player ? (side ? p.player.OffhandWeapon : p.player.ReadyWeapon) : null;
		if (p && p.player) { if (begun && (!now || now == self)) PutAway(p); else HandBack(); }
		begun = false;
		Super.DetachFromOwner();
	}
	int hadOf;                                                  // rounds of its kind he carried before he picked it up
	override void AttachToOwner(Actor o)
	{
		let kin = AmmoType2 ? AmmoType2 : AmmoType1; hadOf = !loaded && o && kin ? o.CountInv(kin) : 0;
		Super.AttachToOwner(o);
		if (!loaded)
		{
			loaded = true; Bare(); magIn = true; full = modes != SINGLE; recoil = 1; assist = 1;
			Array<String> kinds;
			feeds.Split(kinds, ",");
			for (int i = 0; i < kinds.Size() && !feed; i++) { Name n = kinds[i]; class<Ammo> c = n; feed = c; }
			if (loading != BELT)
			{
				int there = LoadedThere(o);
				if (there > 0) { chamber = works != BREAKS; rounds = clamp(there - chamber, 0, clipSize); }      // the parent has it loaded already (own.zs)
				else if (AmmoType1) Fill(max(Spare() - hadOf / Unit(), Spare() / 2));                       // a set for Doom: what it holds comes out of what the pickup gave
				else { chamber = true; rounds = clipSize; }
			}
		}
	}
	void Fill(int most = 99999) { int n = Take(min(clipSize, most)); magIn = true; chamber = works != BREAKS && n > 0; rounds = works == BREAKS ? n : max(0, n - 1); }
	void TopUp() { if (phase == IDLE && magIn) { rounds = works == BREAKS ? clipSize : clipSize - 1; chamber = works != BREAKS; } }
	bool WantsAmmo() { return works == BREAKS ? rounds < clipSize : rounds < clipSize - 1 || !chamber; }
	// A DOUBLE BARREL: the trigger empties both, alt fire one. With one left either of them fires that one
	bool oneOnly, oneGone; int loadWait;                         // alt fire asked for it; one of them is empty and nothing reloads it; tics the reload button is remembered
	double pitWent[5]; int pitN; bool pitArmed, byButton, pulling; double pullFrom;
	clearscope bool Twin2() { return works == BREAKS && chambers == 0 && perShot == 2; }
	int Costs() { return Twin2() ? (oneOnly || oneGone ? 1 : min(2, Direct() ? (Endless() ? 2 : max(1, Spare())) : max(1, rounds))) : Unit() > 1 ? 1 : max(1, perShot); }
	bool CanShoot() { return tossing || !Whole() || (hotShots > 0 && tooHot) ? false : Direct() ? (Any() || weakKind != 'None') && (classic || (!spent && cycle == 0 && rack == 0)) : works == BREAKS ? rounds >= Costs() && rack == 0 : chamber && (strung || rack < (works == PUMP ? rackCm * 0.3 : 0.5)) && lift < LAID; }      // (a pump may fire the moment it has fed, not only when the hand has it pushed fully home)
	// no loading at all: it shoots from what you carry, as Doom does
	bool Direct() { return loading == BELT || classic; }
	void SetDirect(bool on)
	{
		if (on == classic || loading == BELT) return;
		if (on)
		{
			GiveBack(rounds + (chamber ? 1 : 0) + (phase == CARRY ? clock : 0));
			rounds = 0; empties = 0; chamber = false; spent = false; locked = false; racking = false; pulled = false;
			magIn = true; magOut = 0; rack = 0; phase = IDLE; clock = 0; cycle = 0; opened = false;
		}
		else { spent = false; empties = 0; cycle = 0; rack = 0; opened = false; Fill(); }
		classic = on;
	}
	bool Endless() { return sv_infiniteammo || (owner && owner.FindInventory("PowerInfiniteAmmo", true)); }
	// what one of its rounds is worth in ammo: 1, but for a gun that eats many a shot and is loaded all the same (a BFG's cell is 40)
	clearscope int Unit() { return works != BREAKS && loading != BELT ? max(1, perShot) : 1; }
	int Spare() { return feed && owner ? owner.CountInv(feed) / Unit() : 0; }
	bool Any() { return Endless() || Spare() >= (Twin2() || Unit() > 1 ? 1 : max(1, perShot)); }
	int Take(int n)
	{
		if (!owner || !feed) return 0;
		if (Endless()) return n;
		n = min(n, Spare());
		owner.TakeInventory(feed, n * Unit());
		return n;
	}
	// the rounds were his already, so they go back one for one: GiveInventory would double them on the easiest skill and on Nightmare
	void GiveBack(int n)
	{
		if (n <= 0 || !owner || !feed || Endless()) return;
		n *= Unit();
		let have = Ammo(owner.FindInventory(feed));
		if (have) { have.Amount += n; return; }                 // (over the most he can pick up, too: a round out of the gun is never lost)
		let a = Ammo(Actor.Spawn(feed, owner.pos, NO_REPLACE));
		if (!a) return;
		a.ClearCounters(); a.bIgnoreSkill = true; a.Amount = n;
		if (!a.CallTryPickup(owner)) a.Destroy();
	}
	void Say(PlayerPawn p, String what, double vol = 1) { Sound s = Heard(what); p.A_StartSound(s, CHAN_AUTO, 0, vol); }
	// the first Doom has no super shotgun and none of its sounds: there the set's own are heard
	static clearscope bool Doom1() { return Wads.CheckNumForName("DSDBOPN", Wads.ns_sounds) < 0; }
	clearscope bool Louder(String what) { return loud.IndexOf("," .. what .. ",") >= 0 && owner && (what != "fire" || WOSF_At.Opt(PlayerPawn(owner), "ballistics", 2) > 0); }
	clearscope String Heard(String what) { return Louder(what) ? snd .. "x/" .. what : snd .. what .. (doom2s.IndexOf("," .. what .. ",") >= 0 && Doom1() ? "_1" : ""); }

	// ---- every tic in the hand
	// WHICH HAND. 0 the main hand's, 1 the other's (a second pistol: twin.zs). The engine draws what the off hand holds as a mirror image.
	bool rides;                                                 // his other hand has the barrels, or a revolver's cylinder, and goes with them till he lets go
	bool hasOver; int offLook;                                  // a grip for the hand that works the slide; what the hand on the gun is doing
	int side; Name twinKind, mainKind; bool pair, hasHull; int tubes;      // pair: a small gun. tubes: shells seen in it
	Name cellKind; int cellFrame; Vector3 cellAt;               // the spent one falls out here when the last of its shots is gone (his tooltip, 2026-12-23)
	String holds, holdCode;                                     // what a hand brings to it is another gun's magazine (a BFG takes the plasma rifle's cell): that gun's name and letters
	clearscope String InHand() { return holds != "" ? holds : grip; }
	String ownMag;                                                // held as another gun is (grip: that gun's hands and its rows of the menu), but with a magazine of its own: this one's name
	clearscope String Held() { return ownMag != "" ? ownMag : InHand(); }
	bool loadSkin;                                              // what is loaded was forged as a piece of its own, with its own picture beside the gun's (Gun.loads)
	clearscope String HeldSkin() { return Held() .. (loadSkin && ownMag == "" ? "_load" : "") .. ".jpg"; }
	clearscope String HandCode() { return holdCode != "" ? holdCode : code; }
	clearscope int Fires() { return side ? BT_OFFHANDATTACK : BT_ATTACK; }
	clearscope int Alts() { return side ? BT_OFFHANDALTATTACK : BT_ALTATTACK; }
	clearscope int Psp() { return side ? PSP_OFFHANDWEAPON : PSP_WEAPON; }
	// THE RELOAD, ASKED FOR. The stock button (any of the engine's three), pointed down with the trigger, or flicked down: each hand's gun hears it for itself, and all three are
	// always there, one gun or two. A gun that is busy does it as soon as it can: the press is remembered three seconds, as BD22 VR's is (rsq/flick.zs)
	const ASKFOR = 105; const DROP_DEG = 32.0; const DOWN_DEG = -28.0; const REARM_DEG = -15.0;
	// WHAT IT COMES WITH: two spare magazines the first time it is his (one of a very big one), never less. The 1911 came with 4 rounds of a kind nothing else uses, and then no reload worked and nothing said why
	// ("we need to start with reasonable amounts of ammo why didn't we learn that from parent mod", 2026-12-25: that mod gives two magazines of .45, 60 bullets, 8 shells)
	// Only if he asks for it: out of the box a gun is as the original has it, and what goes beyond is a switch ("Yes to original balance, our stronger settings as toggles", 2026-12-26). The 1911 keeps its spares (Gun(spares=))
	bool stocked, ownSpares;
	void Stock(PlayerPawn p)
	{
		if (stocked) return;
		stocked = true;
		if (side || !feed || bareFist || !(ownSpares || WOSF_At.Opt(p, "spares", 0))) return;
		int want = clipSize * (clipSize >= 100 ? 1 : 2) * Unit(), have = p.CountInv(feed);
		if (have < want) p.GiveInventory(feed, want - have);
	}
	// A SQUEEZE GOES ON ASKING until it is let go, for what it began at: the slide, the magazine, the barrels, new ammunition at the belt. Each of them looked for one tic only, the one in which the finger closed: a hand
	// that was a centimetre short of the place in that tic had it under the hand in the next, still closed, and nothing (tests/slide, tests/squeeze, 2026-12-25 and 26; Golden Souls' cannon: 2.1 cm past where 3 are wanted).
	// It has to BEGIN near the thing: a closed hand that only passes a loaded gun takes nothing
	int beganAt;                                                 // the tic the finger closed: what is taken in that tic is under the hand, what is taken later was come to
	int wantFor; const SLIDE_MORE = 5.0; const WANT_SLIDE = 1; const WANT_MAG = 2; const WANT_BARRELS = 4; const WANT_BELT = 8;
	bool WaitsFor() { return loading == MAGAZINE ? phase == EMPTY : works == BREAKS ? opened && rounds < clipSize : loading == SHELLS && phase == IDLE && rounds < Cap() && !(Celled() && chamber); }
	void WantNear(bool began, bool held, Vector3 hand)
	{
		if (!held) wantFor = 0;
		if (!began) return;
		wantFor = 0; beganAt = level.maptime;
		if (Direct()) return;
		if (hasRack && works != BREAKS && acts != ACT_LEVER && (acts != ACT_CRANK || CrankDue()) && (hand - KnobNow()).Length() < (works == PUMP ? GRAB_PUMP : GRAB) * assist + SLIDE_MORE) wantFor |= WANT_SLIDE;      // (a lever is flicked, no hand takes it)
		if (works == BREAKS && (hand - (opened ? Swung(knobAt) : knobAt)).Length() < GRAB_PUMP * assist + SLIDE_MORE) wantFor |= WANT_BARRELS;
		if (WaitsFor() && (hand - wellAt).Length() > POUCH_MIN - SLIDE_MORE) wantFor |= WANT_BELT;
	}
	// is what it asked for under the hand now?
	bool StillWants(PlayerPawn p, Vector3 hand)
	{
		if (wantFor == 0 || racking) return false;      // (not "or has": two guns out, the other hand has the slide from 20 cm on, and still has to get to it)
		if ((wantFor & WANT_SLIDE) && works != PUMP && !chamber && rounds > 0 && (phase == IDLE || phase == EMPTY) && (hand - KnobNow()).Length() < GRAB) return true;      // (only a gun that needs its slide worked)
		// a pump or a bolt, loaded or not: it could always be worked at any time. Not where the magazine is under the hand: that is another thing
		if ((wantFor & WANT_SLIDE) && works == PUMP && !strung && (phase == IDLE || phase == EMPTY) && !(loading == MAGAZINE && magIn && AtMag(hand)) && (hand - KnobNow()).Length() < GRAB_PUMP * assist) return true;
		if ((wantFor & WANT_MAG) && magIn && phase == IDLE && AtMag(hand)) return true;
		if ((wantFor & WANT_BARRELS) && works == BREAKS && !pulling && (!opened || rounds > 0) && (hand - (opened ? Swung(knobAt) : knobAt)).Length() < GRAB_PUMP * assist) return true;
		return (wantFor & WANT_BELT) && WaitsFor() && Any() && AtPouch(p, hand);
	}
	int shutAt;                                                  // the tic a press let the slide home: that press does nothing else
	bool SlideOnly() { return loading == MAGAZINE && !Direct() && magIn && rounds > 0 && !chamber && phase == IDLE && !racking && rack == 0 && kick == 0; }
	bool AskedFor(PlayerPawn p, bool button)
	{
		// ONE GUN AND A FREE HAND: the button only lets the magazine go (or opens a gun that breaks), and the rest is by hand, as in BD22 VR. Pressed again it does nothing.
		// (his word, 2026-12-23 09:27, of the second press that loaded it: "this seems like a bug")
		if (button) { loadWait = ASKFOR; byButton = true; }
		else if (DippedDown(p)) { loadWait = ASKFOR; byButton = false; Spin(p); }
		if (loadWait == ASKFOR) UnderQuick(p);                  // the launcher under it hears every one of these ways too (under.zs)
		if (loadWait <= 0) return false;
		if (WindSelf()) { loadWait = 0; return false; }
		if (acts == ACT_CRANK && CrankDue() && (phase == BYSELF || racking)) { loadWait = 0; return false; }      // it is being turned
		if (SlideOnly())                                         // a full magazine is in and the slide stands open: it goes home. It threw that magazine out again, at every press (2026-12-25: "over and over they drop mag each time")
		{
			loadWait = 0; locked = false; Feed1(); shutAt = level.maptime;
			Say(p, "close", 0.9); WOSF_At.Buzz(p, side, 0.5, 2);
			return false;
		}
		if (loadWait == ASKFOR && !Direct() && WantsAmmo() && !Any()) { loadWait = 0; Say(p, "dry"); WOSF_At.Buzz(p, side, 0.6, 3); return false; }      // nothing left to load: it says so
		loadWait--;
		if (Direct() || (!WantsAmmo() && magIn))
		{
			if (button && works == BREAKS && !Direct()) opened = false;      // full, and standing open: it shuts
			loadWait = 0;
			return false;
		}
		if ((phase == BYSELF && clock < 32) || phase == CARRY || phase == INSERT) { loadWait = 0; return false; }      // under way (a pump working itself is not: that is waited for)
		if ((phase != IDLE && phase != EMPTY) || racking || tossing || twirl != 0 || building > 0 || kick > 0.3 || low > 0 || !Any()) return false;
		loadWait = 0;
		return true;
	}
	// WITH A GUN IN EACH HAND THE GESTURES ARE ALWAYS THERE, whatever the row Reload Gesture says: it is for one gun and a free hand (his word, 2026-12-25: "if i am dual weilding, how am i supposed to reload? they need to be on
	// for when we have a weapon in each hand")
	bool ByGesture(PlayerPawn p) { return WOSF_At.Opt(p, "gesture", 1) != 0 || Other(p) != null; }
	// the barrel dropped 32 degrees in five tics and ends below level. (BD22 VR's own numbers were 45 and -40: about half of real flicks got through, and with the hands smoothed fewer. "Why is flick down to reload when two guns out not working")
	bool DippedDown(PlayerPawn p)
	{
		if (!ByGesture(p) || !WOSF_At.Good(p, side) || turned > 0 || braced || lend > 0 || has) { pitN = 0; return false; }
		double e = WOSF_At.Pitch(p, side), was = pitWent[0];
		for (int i = 0; i < 4; i++) pitWent[i] = pitWent[i + 1];
		pitWent[4] = e; pitN = min(pitN + 1, 6);
		if (e > REARM_DEG) pitArmed = true;
		if (cantLeft > 0 || pitN < 6 || !pitArmed || e > DOWN_DEG || was - e < DROP_DEG) return false;
		pitArmed = false;
		if (works == PUMP && rounds > 0 && (pulled || spent || !chamber)) return false;      // a pump that is due is pumped by it (Tend)
		return WantsAmmo() || UnderWants(p);
	}
	Vector3 InMe(PlayerPawn p, Vector3 m) { return WOSF_At.InGun(p, m, side); }

	// THE HANDS' OWN PART (forge2/moves.py). The numbers of a gun hand's clip:
	const F_HELD = 0; const F_BACK = 1; const F_STRAIGHT = 2; const F_PRESS = 3; const F_LOOSE = 4;
	int autoLong, autoShort, autoFrom, autoTo; Vector3 autoAt; bool canNear;      // the reload that runs by itself with the other hand seen doing it: its length, its short way out, the frames it carries something in
	int ghost, ghostEnd; bool ghosting, gDone; Vector3 ghostOff;                  // ghost: the frame it is in, 1 more (0: nobody); ghostOff: from where the real hand was
	int palmLeft, letLeft, quiet;
	virtual Vector3 AutoWrist(int k) { return (0, 0, 0); }
	bool CanGhost(PlayerPawn p) { return false; }      // no pretend hand acts a reload out (the owner, 2026-12-29)
	void StartGhost(PlayerPawn p)
	{
		ghosting = CanGhost(p); gDone = false; ghost = 0;
		if (!ghosting) return;
		ghost = 1; ghostEnd = autoLong;
		ghostOff = InMe(p, WOSF_At.At(p, 1, (-1.5, 0, -4.2))) - autoAt;
		if (ghostOff.Length() > 60) ghostOff = (0, 0, 0);
	}
	// where it is in its movement, from where the reload is; and on to the end of it when the gun is ready already
	void Haunt()
	{
		if (ghost <= 0) return;
		if (phase == BYSELF && ghosting)
		{
			if (loading == SHELLS && works != BREAKS) ghost = 1 + (gDone ? autoShort + clamp(clock - 20, 0, 60) : clock % 12);
			else ghost = 1 + clock;
			if (ghost > ghostEnd) ghost = ghostEnd;
			return;
		}
		if (phase != IDLE) { ghost = 0; return; }
		if (loading == MAGAZINE && hasRack && ghost < 42) ghost = autoShort;      // a round was in the chamber: nothing to rack
		ghost++;
		if (ghost > (loading == MAGAZINE && ghost <= autoShort ? autoShort - 1 : ghostEnd)) { ghost = 0; ghosting = false; }
	}
	// how far below its place a magazine is, tic by tic (moves.py out_at)
	static double AutoOut(int c)
	{
		if (c < 12) return 26;
		if (c < 24) { double x = (c - 12) / 12.0; return 26 - 22.4 * x * x * (3 - 2 * x); }
		return c < 27 ? 3.6 : 3.6 * max(0, 1 - (c - 27) / 2.0);
	}
	clearscope double GhostNear() { double k = clamp(1 - (ghost - 1) / 9.0, 0, 1); return k * k; }

	// A GUN IN EACH HAND, AND ONE OF THEM LOADED BY HAND. The hand that holds the other gun does the work with its gun still on its trigger finger: takes the magazine out, brings the new
	// one, racks the slide. Its trigger takes hold only where there is something to take hold of (docs/reports/TWO_GUN_RELOAD.md); anywhere else it shoots.
	bool has; int lend, leftOpen; double hang, hangWas; Vector3 fistAt;
	// THE GRIP AT THE AMMO POUCH, WITH A GUN IN EACH HAND (his word, 2026-12-28: "bring a hand to the ammopouch and grip to get ammo for the other hands weapon"). The trigger goes on taking things as it did; the grip
	// does the same without shooting, and at the belt only in the pouch itself. What a hand's grip does and whether that hand is in the pouch a pack for RS Engine says (RS_HandsService); without it (QuestZDoom)
	// nobody answers, and all is as before
	transient Service handSay; transient bool handAsked;
	bool gripWas, gripAsks, gripHas, inPouch;                // squeezed the tic before; it is the grip that asks and not the trigger; what that hand has it took by the grip; it is in the pouch
	int HandDoes(PlayerPawn p, int h)                        // 1: it grips, 2: it is in the pouch
	{
		if (!handAsked) { handAsked = true; let it = ServiceIterator.Find("RS_HandsService"); handSay = it.Next(); }
		return handSay ? handSay.GetInt("hand", "", p.PlayerNumber(), h) : 0;
	}
	// a squeeze in the pouch: the old magazine (or cell) goes first, so that there is room for a new one. Full, or nothing to put in: it stays
	void MakeRoom(PlayerPawn p, Vector3 hand)
	{
		if (Direct() || has || racking || tossing || twirl != 0 || lend > 0) return;
		if (phase != IDLE || (loading == MAGAZINE && !magIn)) return;
		if (loading == MAGAZINE ? rounds >= clipSize : works == BREAKS ? rounds >= clipSize : loading == SHELLS ? rounds >= Cap() : true) { WOSF_At.Buzz(p, 1 - side, 0.2, 1); return; }
		if (!Any()) { Say(p, "dry"); WOSF_At.Buzz(p, 1 - side, 0.5, 3); return; }
		if (loading == MAGAZINE)
		{
			if (Spare() < clipSize) { GiveBack(rounds); rounds = 0; }      // not enough for a full one: what is left in the old one goes into the new one
			if (bound) { GiveBack(half); half = 0; }
			Say(p, "magout"); Spill(p, 0, rounds); MagGone(p);
		}
		else if (Celled() && works != BREAKS) CellOut(p, true);
	}
	const HANG_DEG = -72.0;
	bool Dry() { return rounds <= 0 && !chamber; }
	WOSF_Gun Other(PlayerPawn p)
	{
		if (!p || !p.player) return null;
		let o = WOSF_Gun(side ? p.player.ReadyWeapon : p.player.OffhandWeapon);
		return o && o != self && o.side != side && !o.bareFist && !bareFist && !(o is "WOSF_SawKind") ? o : null;
	}
	Vector3 TheirHand(PlayerPawn p) { return InMe(p, WOSF_At.At(p, 1 - side, (-1.5, 0, -4.2))); }
	// is there something of mine here for that hand to take hold of?
	bool CanTake(PlayerPawn p, Vector3 hand)
	{
		if (Direct() || WOSF_At.Opt(p, "reload", 0) != 0 || !WOSF_At.Opt(p, "rl_" .. grip, 1)) return false;
		if (has || racking) return true;
		if (tossing || twirl != 0) return false;
		if (gripAsks && inPouch) return WaitsFor() && Any();      // in the pouch the pouch wins: it hangs right under the gun of that side, and the hand had that gun's old magazine
		Vector3 d = hand - magGrabAt;
		if (works == BREAKS) { if ((spent || opened) && (hand - (opened ? Swung(knobAt) : knobAt)).Length() < GRAB_PUMP * assist) return true; }
		else if (hasRack && works != PUMP && (phase == IDLE || phase == EMPTY) && rounds > 0 && !chamber && (hand - KnobNow()).Length() < GRAB * assist + SLIDE_MORE) return true;      // (KnobNow: a crank's rack is degrees, and half turned it was looked for 1.4 m behind the gun by a hand with a gun in it. Golden Souls' launch, 2026-12-26)
		if (gripAsks) return false;
		bool waits = loading == MAGAZINE ? phase == EMPTY : works == BREAKS ? opened && rounds < clipSize : loading == SHELLS && phase == IDLE && rounds < Cap() && !(Celled() && chamber);
		return waits && Any() && (side ? p.AttackPos.z : p.OffhandPos.z) < Brow(p) - 0.42 * WOSF_At.HisOwn(p, 'vr_vunits_per_meter', 34) / WOSF_At.PS();      // at the belt
	}
	// 0 nothing, 1 it has a magazine or shells of mine, 2 it is on the magazine in my well, 3 it has my slide, pump or barrels
	int Lent() { return phase == CARRY && has ? 1 : has && (phase == OUTHAND || phase == INSERT) ? 2 : racking || pulling || has ? 3 : 0; }
	bool Takes(PlayerPawn p) { return Lent() > 0 || (WOSF_At.Good(p, side) && WOSF_At.Good(p, 1 - side) && CanTake(p, TheirHand(p))); }
	// what that hand is to this gun this tic: whether it has hold, and whether it has just taken hold
	bool, bool Helped(PlayerPawn p, bool pull, bool pressed, bool ask, Vector3 hand)
	{
		// NOTHING HERE ASKS HOW FAR APART THE CONTROLLERS ARE (his word, 2026-12-28: "some kind of 'when controllers are this close, do this' reload code that i do not care for"). A hand closes on a thing and has it, or nothing happens.
		// The button loads both guns, together or apart
		if ((pressed || StillWants(p, hand)) && CanTake(p, hand)) { if (!has) gripHas = gripAsks; has = true; return true, true; }
		if (!pull) has = false;
		return has, false;
	}
	// HOW IT IS HELD, WITH NO BUTTON (forge2/avatar/hold.py says where it is from). Never the engine's own steadying: it aims from the gun hand alone
	const CUP_TAKE = 13.0; const CUP_LEAVE = 18.0;           // cm between the two controllers: BD22 Reloaded's own two numbers
	bool Short() { return hasOff && !bareFist && muzzleAt.x < 30; }
	void HowHeld(PlayerPawn p, bool both, bool trig, Vector3 hand)
	{
		bool cup = cupped, stock = shouldered;
		cupped = false; shouldered = false; upright = false;
		cupStill = (freeGo - mainGo).Length() < 2.5 ? cupStill + 1 : 0;
		if (bareFist || !WOSF_At.Good(p, side)) return;
		// a pistol: the free hand round the grip. From below or the side: above it is the slide. Not when there is something to load or to rack
		if (both && Short() && !modding && !braced && !trig && !racking && !opened && ghost == 0 && partIn == 'None' && phase == IDLE && cantLeft == 0 && twirl == 0
			&& (Direct() || works == BREAKS || (magIn && (chamber || rounds == 0))) && WOSF_At.Opt(p, "cup", 1))
			cupped = (Rel(p, 1 - side) - Rel(p, side)).Length() < (cup ? CUP_LEAVE : CUP_TAKE) && (cup || (hand.z < 1.5 && cupStill > 4));      // (a hand passing by, or rubbing the arm, does not take it)
		if (cupped && !cup) { WOSF_At.Buzz(p, 1 - side, 0.4, 3); WOSF_At.Buzz(p, side, 0.2, 2); }
		// where the gun hand is from the eyes: forward, out to its own side, up. cm
		Vector3 h = Rel(p, side), at, fw, lf, up;
		h.z -= (Brow(p) - p.player.viewz) * WOSF_At.PS() / max(0.01, WOSF_At.CmToMap(p));      // (Rel is from the game's view height)
		[at, fw, lf, up] = WOSF_At.Axes(p, side);
		Vector2 f = (cos(p.angle), sin(p.angle));
		double own = (side == 0) != WOSF_At.LeftHanded(p) ? -1 : 1, ahead = h.xy dot f, aside = (h.xy dot (-f.y, f.x)) * own, more = stock ? 4 : 0;
		shouldered = !Short() && hasOff && low <= 0 && WOSF_At.Opt(p, "shoulder", 1) && ahead > -2 - more && ahead < 34 + more && aside > -4 - more && aside < 28 + more
			&& h.z < -4 + more && h.z > -34 - more && (fw.xy dot f) > 0.75 && !Canted(p);
		if (shouldered && !stock) { WOSF_At.Buzz(p, side, 0.5, 4); if (braced) WOSF_At.Buzz(p, 1 - side, 0.3, 3); }
		upright = fw.z > 0.8 && h.Length() < 48 && WOSF_At.Opt(p, "ready", 1);
	}
	// how high his eyes are, in the map: the headset's own height. The game's view height is 15 cm under a man of 1.7 m
	static double Brow(PlayerPawn p) { Vector3 e = EyeAt(p, 0); return p.player.PlayInVR && p.HmdPosition.y > 0.3 ? e.z : p.player.viewz; }
	// the free hand's own fingers, when no gun has it: the grip alone points, the trigger alone pinches, both close
	int Fingers(PlayerPawn p, int look)
	{
		bool t = (p.player.cmd.buttons & (BT_OFFHANDATTACK | BT_OFFHANDALTATTACK)) != 0, g = WOSF_Game.Grip(p);
		return t && g ? 1 : g ? WOSF_FreeHand.POINT : t ? WOSF_FreeHand.PINCH : look;
	}
	void Tend(PlayerPawn p)
	{
		hangWas = hang;
		if (!p || !p.player) return;
		Hefts(p); Stock(p); OwnTick(p);
		lowWas = low;
		magWas = magOut; rackWas = rack; boltWas = bolt; kickWas = kick; tossWas = toss;
		kick *= 0.55; if (kick < 0.01) kick = 0;
		if (flash > 0) flash--;
		let fh = WOSF_FreeHand(p.player.OffhandWeapon);
		// (steadied with the hand that holds the OTHER gun too: the engine hides that gun while the grip is held, and his own hand has to be seen on this one. Nobody drew it, and the avatar put its spare one there: "have a weapon in
		// each hand and try to stabilize your main gun with your offhand = gloved hand, every time", 2026-12-25)
		braced = (fh || (!side && Other(p))) && (p.player.WeaponState & WF_TWOHANDSTABILIZED);
		int b = p.player.cmd.buttons;
		int with = WOSF_At.Opt(p, "takeby", 0);                 // what takes hold of things: the trigger, the grip or Use
		let og = fh ? null : Other(p);
		Weapon mt = side ? p.player.ReadyWeapon : p.player.OffhandWeapon;
		if (mt != mate) { if (mate && (has || phase == CARRY)) LetAllGo(p); mate = mt; wasOff = true; gripWas = true; wantFor = 0; }      // another gun there than the tic before
		bool trig = og ? (b & (side ? BT_ATTACK | BT_ALTATTACK : BT_OFFHANDATTACK | BT_OFFHANDALTATTACK)) != 0 : with == 1 ? WOSF_Game.Grip(p) : with == 2 ? (b & BT_USE) != 0 : (b & (BT_OFFHANDATTACK | BT_OFFHANDALTATTACK)) != 0;      // that one alone, as in BD22 VR
		bool off = trig, press = off && !wasOff;
		int does = og ? HandDoes(p, 1 - side) : 0;
		bool gripped = (does & 1) && !braced, grabbed = gripped && !gripWas;      // (a hand that steadies this gun has nothing to fetch)
		// a small tick as that hand comes into the pouch, if this gun could use something: nothing is drawn there
		if (og && (does & 2) && !inPouch && !has && WantsAmmo() && Any()) WOSF_At.Buzz(p, 1 - side, 0.25, 2);
		gripWas = !og || (does & 1); inPouch = (does & 2) != 0; gripAsks = gripped && !trig;
		bool rel = (b & (BT_RELOAD | BT_MAINHANDRELOAD | BT_OFFHANDRELOAD)) != 0, relPress = AskedFor(p, rel && !wasRel);
		bool asked = rel && !wasRel;
		if (!(b & Fires())) { heldOver = false; spentPull = false; }
		wasOff = off; wasRel = rel;
		if (!(b & Alts())) altLock = false;
		if (sel != 0 && !SelGood(sel)) SetSel(0);            // what that kind wants was taken off
		if (modes == SINGLE && sel < 2) full = classic;      // with no reloading a held trigger goes on shooting, as in Doom
		int how = WOSF_At.Opt(p, "rl_" .. grip, 1) ? WOSF_At.Opt(p, "reload", 0) : 2;      // 0 by hand, 1 the button does it, 2 none; each gun has its own switch
		slideWas = slideIn; slideIn = max(0, slideIn - 0.2); drumWas = drumBy; drumBy = max(0, drumBy - 0.125); if (drumOut && Direct()) drumOut = false;
		SetDirect(how == 2);
		recoil = (WOSF_At.Opt(p, "kick", 1) ? WOSF_At.OptF(p, "recoil", 1) : 0) * fKick * (shouldered ? 0.6 : cupped ? 0.7 : 1); assist = clamp(WOSF_At.OptF(p, "assist", 1.5), 0.5, 3.0);
		bool both = (fh || og) && WOSF_At.Good(p, side) && WOSF_At.Good(p, 1 - side), byHand = both && (how == 0 || (loading == BELT && fh));
		if (!og || !byHand) has = false;
		lend = og && WOSF_At.Good(p, side) ? og.Lent() : 0;        // and what this hand is doing for the other gun
		hang = lend > 0 ? min(1.0, hang + 0.2) : max(0, hang - 0.2);
		if (hang < 0.01) hang = 0;
		if (hasSpin && SpinFrame() < 0)
		{
			turnWas = turn;
			if (chambers > 0)
			{
				double step = 360.0 / chambers;
				if (turnBy > 0)                                  // open, and a palm has sent it round (Fool): it runs down, and stops on a chamber
				{
					turn += turnBy;
					turnBy = opened ? turnBy * 0.97 : 0;
					if (turnBy < 4) { turnBy = 0; turnGoal = step * ceil(turn / step); }
				}
				else
				{
					if (drumFed)                                 // which rocket is gone and how far the drum stands are one thing: the next one is always in the gun, the last one too (the owner, 2026-12-30)
					{
						turnGoal = step * (counts - Shown());
						if (turn - turnGoal > 180) { turn -= 360; turnWas -= 360; }
						turn += clamp(turnGoal - turn, -step / 4, step / 4);
					}
					else
					{
					if (turnGoal < turn) turnGoal = step * ceil(turn / step);
					turn = min(turnGoal, turn + step / 4);
					}
				}
				if (turn >= 360 && !drumFed) { turn -= 360; turnWas -= 360; turnGoal -= 360; }
			}
			else
			{
			bool other = false; if (b & Alts()) for (int i = 0; i < kindN; i++) if (kAlt[i] && Enough(i + 1)) other = true;      // a shot of the other trigger turns them as well (Saturn's Rotary Cannon stood still for its plasma, 2026-12-28)
			bool go = ((b & Fires()) || other) && (Direct() ? Any() : chamber);
			if (go && turnBy == 0 && Louder("spinup")) Say(p, "spinup", 0.7);
			if (!go && turnBy > spinRate * 0.8 && turnBy >= spinRate - 0.01 && Louder("spindown")) Say(p, "spindown", 0.7);
			turnBy = go ? min(spinRate, turnBy + spinRate / 4) : max(0, turnBy - spinRate / 26);
			turn += turnBy;
			if (turn > 3600) { turn -= 3600; turnWas -= 3600; }
			}
		}
		heatWas = heat;
		heat = building > 0 ? min(1.0, double(building) / max(1, Charge())) : max(0, heat - (letFly || holding > 0 ? 0 : 0.12));
		Vector3 hand = both ? InMe(p, WOSF_At.At(p, 1 - side, (-1.5, 0, -4.2))) : (0, 0, 0);
		WantNear((press || grabbed) && both, (trig || gripped) && both, hand);
		if (og)
		{
			byButton = false;
			if (byHand)
			{
				if (grabbed && gripAsks && inPouch) MakeRoom(p, hand);
				[off, press] = Helped(p, trig || gripped, press || grabbed, asked, hand);
			}
			else { off = false; press = false; }
			trig = off;
			// a slide left open over a new magazine, and no hand on it for two seconds: it goes home by itself, wherever the hands are
			leftOpen = locked && magIn && rounds > 0 && phase == IDLE && !has && !racking && byHand ? leftOpen + 1 : 0;
			if (leftOpen > 70) { leftOpen = 0; locked = false; Feed1(); Say(p, "close", 0.9); WOSF_At.Buzz(p, side, 0.5, 2); }
		}
		HowHeld(p, both && !og, trig, hand);
		int look = trig && !braced ? 1 : 0;                  // the free hand: 0 open, 1 closed, 2 with a magazine or shells, 3 on the magazine, 4 on the gun

		Moves(p);
		Fool(p, both && !og, trig && !og, hand);
		FaceTend(p);                                             // the gun to the face and Use: its parts (parts.zs)
		if (og) ModSet(p, false);
		bool swaps = !og && Swaps(p, both, press, trig, hand);
		if (swaps) press = false;
		if (Under(p, byHand && !og && !swaps, trig, hand)) { press = false; wantFor = 0; }      // the launcher under the barrel has that hand (under.zs)
		PartWork(p);

		// a pump that is due needs no button: a hand on it, back and forward. Or one hand: snap the gun down and up
		if (works == PUMP && !Direct())
		{
			bool due = pulled || spent || (!chamber && rounds > 0);
			bool on = byHand && !og && !tossing && acts != ACT_LEVER && !strung && WOSF_At.Opt(p, "pump", 0) == 0 && due && kick < 0.3 && (phase == IDLE || phase == EMPTY) && ((braced && acts == ACT_PUMP) || (hand - KnobNow()).Length() < GRAB_PUMP * assist);      // (held with the grip: the hand is drawn on the pump, so it has the pump)
			if (on && !racking && !wasOn) WOSF_At.Buzz(p, 1 - side, 0.3, 2);
			if (on && !racking) press = true;
			off = off || (racking && due) || on;
			wasOn = on;
			double v = mainGo.z;
			if (snap > 0) snap--;
			int one = WOSF_At.Opt(p, "flick", 2);
			bool free = due && acts < ACT_LEVER && cantLeft == 0 && !tossing && !racking && !on && one > 0 && rounds > 0 && rack == 0 && kick < 0.3 && (phase == IDLE || phase == EMPTY) && how == 0 && WOSF_At.Good(p, side);
			if (tossing == TOSS_HELD && abs(v) > SNAP_CM && tossClock > 2 && tossClock < 100) tossClock = 100;     // the jerk that works it
			if (v < -SNAP_CM) snap = 9;
			else if (free && snap > 0 && v > SNAP_CM * 0.7)
			{
				snap = 0; phase = BYSELF; clock = 32;
				WOSF_At.Buzz(p, side, 0.8, 3);
			}
			else if (free && acts == ACT_PUMP && snap == 0 && v > TOSS_CM && one > 1)
			{
				tossing = TOSS_UP; tossClock = 0;
				WOSF_At.Buzz(p, side, 0.4, 2);
			}
		}

		// A GUN IN EACH HAND: nobody has a hand for the pump, so it works itself between shots, as in BD22 VR Reloaded (his word, 2026-12-28; it waited to be flicked before)
		bool twoOut = side || WOSF_Gun(p.player.OffhandWeapon);

		// THE HANDLE, SLIDE OR PUMP: worked at any time
		bool nearMag = loading == MAGAZINE && magIn && AtMag(hand) && (hand - magGrabAt).Length() < (hand - (KnobBy(rack, lift))).Length();      // a pistol's slide is a hand's width from its magazine
		if (swaps || !byHand) wantFor = 0;
		else if (!og && !press && StillWants(p, hand)) press = true;
		int phaseWas = phase; bool openWas = opened, pullWas = pulling;
		if (byHand && press && !racking && !nearMag && hasRack && works != BREAKS && acts != ACT_LEVER && !strung && (acts != ACT_CRANK || CrankDue()) && (phase == IDLE || phase == EMPTY) && (!Direct() || loading == BELT) && ((works == PUMP && braced && acts == ACT_PUMP) || (hand - KnobNow()).Length() < (works == PUMP ? GRAB_PUMP : GRAB) * assist))
		{
			racking = true; if (!Stays() && !Goes()) pulled = false; grabAt = hand.x + rack; press = false; selfWork = false;
			if (acts == ACT_BOLT) TakeBolt(hand); else if (acts == ACT_CRANK) { crankSeen = CrankAngle(hand); crankTo = rack; }
			WOSF_At.Buzz(p, 1 - side, 0.3, 2);
		}
		if (racking)
		{
			look = works == PUMP && acts == ACT_PUMP ? 4 : 1;
			if (acts == ACT_BOLT ? !off || !byHand || LostBolt(hand) : acts == ACT_CRANK ? !off || !byHand || !CrankDue() || LostCrank(hand) : !off || !byHand || (!(works == PUMP && braced) && (hand.y - knobAt.y, hand.z - knobAt.z).Length() > max(LEAVE_HANDLE + (works == PUMP ? 6 : 0), (works == PUMP ? GRAB_PUMP : GRAB) * assist + 3))) racking = false;      // (further than it is taken from, whatever Reload Assist says: at 1.5 it was taken from 15 cm and dropped at 12, in the same tic)
			else if (acts == ACT_BOLT) BoltHand(p, hand);
			else if (acts == ACT_CRANK) CrankHand(p, hand);
			else
			{
				double far = acts == ACT_DRAW ? rackCm : works == PUMP ? min(rackCm, PULL_CM) : rackCm;                // a short pull works a long pump
				if (rack == 0 || works == PUMP) grabAt = max(grabAt, hand.x);              // a hand slid forward takes its hold from there
				if (works == PUMP) grabAt = clamp(grabAt, hand.x, hand.x + far);           // and one pulled too far does not owe the way back
				rack = Heavy(p, clamp((grabAt - hand.x) * rackCm / far, 0, rackCm), rackCm * (works == PUMP ? RACKED : Most(PULLFRAC)));      // (feel.zs)
			}
			if (!racking) LetFinish(p); else Ridden(p);
			if (acts != ACT_CRANK && rack > rackCm * (works == PUMP ? RACKED : Most(PULLFRAC)) && !pulled) { pulled = true; Say(p, "rack"); Thump(p, 1 - side, 0.8, 3); Eject(p); }
			if (works == PUMP && acts == ACT_PUMP && rack < rackCm * 0.25 && pulled)
			{
				pulled = false; Feed1(); Say(p, "close", 0.9); Thump(p, 1 - side, 0.8, 3);
				if (slamFire && chamber && (b & Fires()) && !heldOver) p.player.SetPsprite(Psp(), FindState("Shoot"));      // the trigger held while it was pumped: it goes off as it shuts
			}
		}
		else if (works == BREAKS) Hinge(p, byHand, press, relPress && byButton, hand, trig);      // (the Reload button opens any gun that breaks, a revolver too; alt fire opens none: his yes, 2026-12-24 14:12)
		else if (tossing) InTheAir(p);
		else if (classic && works == PUMP)
		{
			if (spent && cycle == 0 && kick == 0) cycle = 1;
			if (cycle > 0)
			{
				cycle++;
				rack = rackCm * (cycle <= 6 ? cycle / 6.0 : max(0, (12 - cycle) / 6.0));
				if (cycle == 6) { Say(p, "rack"); Brass(p); }
				if (cycle >= 12) { cycle = 0; rack = 0; spent = false; Say(p, "close", 0.9); }
			}
		}
		else if (rack > 0 && !(phase == BYSELF && clock > 32) && !Stays() && lever == 0 && acts != ACT_DRAW)
		{
			rack = max(0, rack - Springs());
			if (rack == 0 && pulled && acts != ACT_BOLT) { pulled = false; locked = false; Feed1(); Say(p, "close", 0.9); Thump(p, side, 0.5, 2); }
		}
		bolt = locked ? boltCm : max(rackCm > 0 ? rack / rackCm * boltCm : 0, bolt - 4.0, 0.0);

		if (classic) phase = IDLE;
		else if (works == BREAKS) LoadBreech(p, byHand, press && trig, relPress, trig, hand);
		else if (loading == MAGAZINE) LoadMagazine(p, byHand, press, relPress, off, hand);
		else if (loading == SHELLS && !Pressing(p, trig, byHand, hand)) LoadShells(p, byHand, press && trig, relPress, trig, hand);
		ActionTick(p, byHand, press && trig, asked, hand);
		// it has what it wanted. (The slide it may slip off, and take again)
		if (racking) wantFor &= WANT_SLIDE; else if (phase != phaseWas || opened != openWas || pulling != pullWas) wantFor = 0;
		if (!classic && works == PUMP && phase != BYSELF && (!byHand || twoOut || WOSF_At.Opt(p, "pump", 0) == 1) && !racking && (spent || !chamber) && rounds > 0 && kick == 0 && rack == 0 && !pulled && lever == 0) { phase = BYSELF; clock = 32; }
		// and a crank that is wound for every shot, with no free hand for it: a gun in the other one, or reloading on Automatic
		if (!classic && (!byHand || Other(p)) && !racking && WindEach()) WindSelf();
		// nothing to pump, and a hand on the pump all the same: it holds the wood, and the pump stays shut
		if (works == PUMP && acts == ACT_PUMP && look == 0 && (trig || gripped) && !classic && byHand && !tossing && !racking && phase == IDLE && WOSF_At.Opt(p, "pump", 0) == 0 && (hand - knobAt).Length() < GRAB_PUMP * assist) look = 4;
		look = phase == OUTHAND || phase == INSERT ? 3 : phase == CARRY ? 2 : braced || cupped ? 4 : look;
		if (look == 4 && !hasOff) look = trig ? 1 : 0;
		if (partIn != 'None' || uHand > 0 || (uHeld && !braced)) look = 1;
		if (racking && hasOver) { look = 5; letLeft = 7; }      // his hand is ON the slide, and rides it until he lets go
		// and on barrels that swing (2026-12-26: "Can we have it lock / ride the motion of rack slides and other things"): with a hold of its own for them, or with the one of the front end. (Not a short gun's: that one is round the hand on the grip, 8 cm from the drum. Ashes' find)
		else if (rides && byHand && (hasOver || (hasOff && !Short())) && (phase == IDLE || phase == EMPTY)) { look = hasOver ? 5 : 4; letLeft = hasOver ? 7 : 0; }
		// THE FINGERS FOLLOW WHAT HE DOES: they close as the hand comes near what it can take, go flat on the magazine that has just gone home, and spring open off the slide
		int step = 0;
		if (palmLeft > 0) palmLeft--;
		if (letLeft > 0 && look != 5) letLeft--;
		if (fh && byHand && (look == 0 || (look == 1 && palmLeft > 0)) && partIn == 'None')
		{
			if (palmLeft > 0) look = WOSF_FreeHand.PALM;
			else if (letLeft > 0) look = WOSF_FreeHand.LETGO;
			else if (canNear && !Direct())
			{
				double d = 99;
				if (false) d = 0;
				if (hasRack && acts != ACT_LEVER && (works == BREAKS ? (spent || opened) : rounds > 0 && !chamber)) d = min(d, (hand - (works == BREAKS && opened ? Swung(knobAt) : KnobBy(rack, lift))).Length());
				if (d < 30) { look = WOSF_FreeHand.NEARBY; step = clamp(int((30 - d) / 20 * 7), 0, 7); }
			}
		}
		Haunt();
		if (ghost > 0 && ((press && byHand) || !fh || braced)) { ghost = 0; ghosting = false; }
		if (ghost > 0) look = 6;
		if (og && !(braced && hasOff && look == 4)) look = 0;                                       // (that hand is drawn by the gun that is in it)
		quiet = (b & (Fires() | Alts())) || kick > 0 ? 0 : quiet + 1;
		if (fh) fh.Show(p, look < 2 && !braced && !racking && partIn == 'None' && with == 0 && WOSF_At.Opt(p, "fingers", 1) ? Fingers(p, look) : look, self, step);
		Extra(p);
		Layers(p, look);
		if (WOSF_At.Opt(p, "steps", 0)) Steps();
		if (both && WOSF_At.Opt(p, "zones", 0)) Zones(p);
	}
	// for finding problems (Test and Debug)
	String stepWas;
	void Steps()
	{
		static const String NAMES[] = { "in the gun", "dropping", "out", "in the hand", "going in", "pulled by the hand", "by itself" };
		String now = String.Format("%s: %s, rounds %d, chamber %d%s%s", GetTag(), NAMES[clamp(phase, 0, 6)], rounds, chamber, racking ? ", hand on the slide" : "", spent ? ", spent" : "");
		if (now != stepWas) Console.Printf("%s", now);
		stepWas = now;
	}
	void Zones(PlayerPawn p)
	{
		if (hasRack) Ring(p, KnobBy(rack, lift), works == PUMP || works == BREAKS ? GRAB_PUMP : GRAB, 0x40FF60);
		if (loading != BELT) Ring(p, works == BREAKS ? Swung(wellAt) : wellAt, loading == SHELLS ? PORT_NEAR : CAPTURE, 0xFFC446);
	}
	void Ring(PlayerPawn p, Vector3 at, double cm, Color c)
	{
		for (int i = 0; i < 24; i++)
		{
			Vector3 q = WOSF_At.At(p, side, at + (0, cos(i * 15), sin(i * 15)) * (cm * assist)) - p.pos;
			p.A_SpawnParticle(c, SPF_FULLBRIGHT, 1, 0.5, 0, q.x, q.y, q.z);
		}
	}

	const OPENING = 47;                                         // tics from a shot till it has opened and shut by itself, with hand reloading off
	// A GUN THAT BREAKS OPEN. The reload button or a trigger pulled at the floor drops the barrels; the empties fly out; shells go in
	// from the belt, both at once; a hand on the forend, or the same button, shuts it.
	bool offFire, offPull, byFire;                               // the other hand's trigger: held, pulled in this tic; it was that which opened the gun
	void Hinge(PlayerPawn p, bool byHand, bool press, bool want, Vector3 hand, bool held)
	{
		bool of = (p.player.cmd.buttons & (side ? BT_ATTACK | BT_ALTATTACK : BT_OFFHANDATTACK | BT_OFFHANDALTATTACK)) != 0; offPull = of && !offFire; offFire = of;
		if (classic)
		{
			// THE GUN'S OWN PACE GOES FIRST. Opening and shutting is for the eye, and only where there is time for it before the next shot (Doom's own super shotgun, 51 tics). It held every gun up: one that shoots
			// again after 9 or 12 stood open, clicked, and shot no more till the trigger was let go (Golden Souls' Over and Under, 2026-12-26; tests/stock).
			// restTics 0: a gun forged before it had one (Vanilla's). It opens as it did; the next shot cuts it short (A_Shoot)
			if (spent && cycle == 0 && kick == 0) { if (restTics > 0 && restTics + fPace < OPENING) { spent = false; empties = 0; } else cycle = 1; }
			if (cycle > 0)
			{
				cycle++;
				if (cycle == 8) opened = true;
				if (cycle == 24) Say(p, "magin");
				if (cycle == 32) opened = false;
				if (cycle >= 40) cycle = 0;
			}
		}
		else if (byHand && phase == IDLE)
		{
			bool snaps = WOSF_At.Opt(p, "flick", 2) > 0;
			// pulled down by the other hand (his own tooltip, 2026-12-23 10:29): take hold of the barrels and pull
			bool on = (hand - knobAt).Length() < GRAB_PUMP * assist;
			// STEADIED WITH THE OTHER HAND, THAT HAND'S TRIGGER OPENS IT (the owner, 2026-12-30: "ssg in mainhand, supported by offhand, offhand fire should open the breach"). It stays open while it is steadied, a round left in
			// it or not: the hand is at the barrels already, and would have shut it again in the same moment
			if (braced && offPull && !opened && rack <= 0) { opened = true; opens = 0; byFire = true; WOSF_At.Buzz(p, 1 - side, 0.7, 3); }
			if (!braced || !opened) byFire = false;
			if (opened || (rack > 0 && !pulling) || !held) pulling = false;
			else if (press && on)
			{
				rides = true;
				// from beyond the handle: a hand that closed right on it may have it 4 cm up. One that closed on its way counts from the handle itself: with 2 cm more a gun opened under a hand that only came down
				// on it with a gun in it, and wavered (Golden Souls' Over and Under, 11 of 12, 2026-12-26)
				double more = beganAt == level.maptime ? 4 : 0;
				pulling = true; pullFrom = swings ? min(-hand.y, more - knobAt.y) : min(hand.z, knobAt.z + more); WOSF_At.Buzz(p, 1 - side, 0.3, 2); }
			// counted from the farthest the hand came, not from where it took hold: that may be 16 cm off, on its way to the barrels, and it never got past that point again (Brutal Wolfenstein's .357: 4 of 6 missed, then 0).
			// But NEVER from beyond the handle: a hand that slid past it and came back, or came down on it from above, opened the gun without a pull
			if (pulling) pullFrom = max(pullFrom, swings ? min(-hand.y, -knobAt.y) : min(hand.z, knobAt.z));
			if (pulling && pullFrom - (swings ? -hand.y : hand.z) > PULL_CM) { pulling = false; opened = true; opens = 0; WOSF_At.Buzz(p, 1 - side, 0.7, 3); }
			else opens = opened ? opens + 1 : 0;
			if (press && opened && (hand - Swung(knobAt)).Length() < GRAB_PUMP * assist) rides = true;
			if (want) opened = !opened;
			else if (snaps && !opened && spent && (chambers == 0 || rounds == 0) && kick < 0.3 && (swings ? -mainGo.y : mainGo.z) < -SNAP_CM) { opened = true; tricks++; }          // snapped down: open. Snapped up: shut
			else if (snaps && opened && rack >= rackCm && opens > 12 && rounds > 0 && (swings ? -mainGo.y : mainGo.z) > SNAP_CM) { opened = false; tricks++; }      // (a drum: flicked out to the left, and shut to the right)
			else if (opened && opens > 6 && rack >= rackCm && (press || braced) && !byFire && rounds > 0 && (hand - Swung(knobAt)).Length() < GRAB_PUMP * assist) opened = false;
		}
		if (!held || !byHand || classic || phase != IDLE || (hand - Swung(knobAt)).Length() > GRAB_PUMP * assist + 10) rides = false;
		double was = rack;
		// while he pulls they give with his hand, a third of the way, and then drop open; let go before that and they fall shut
		double give = pulling ? clamp((pullFrom - (swings ? -hand.y : hand.z)) / PULL_CM, 0, 1) * rackCm * 0.33 : 0;
		rack = opened ? min(rackCm, rack + Falls()) : pulling ? clamp(give, rack - rackCm / 3, rack + rackCm / 6) : max(0, rack - rackCm / 3);
		if (opened && (was == 0 || opens == 0) && was < rackCm) { Say(p, "rack"); Thump(p, side, 0.6, 3); }
		if (opened && rack >= rackCm && was < rackCm)
		{
			Thump(p, side, 0.8, 2); if (rides && Felt() > 0) Thump(p, 1 - side, 0.8, 2);      // (and the hand that has the barrels)
			if (spent) { spent = false; for (int i = chambers > 0 || empties > 0 ? empties : 2; i > 0; i--) Brass(p); empties = 0; }
		}
		if (!opened && was > 0 && rack == 0) { Say(p, "close"); Thump(p, side, 1.0, 4); Thump(p, 1 - side, 0.6, 3); }
	}
	// a place on the barrels, in the gun's frame, as far as they have swung
	Vector3 Swung(Vector3 v)
	{
		Vector3 d = v - hingeAt;
		double s = sin(rack), c = cos(rack);
		if (swings) return hingeAt + (d.x, d.y * c + d.z * s + swingOut * clamp(rack / max(1, rackCm), 0, 1), d.z * c - d.y * s);
		return hingeAt + (d.x * c + d.z * s, d.y, d.z * c - d.x * s);
	}
	void LoadBreech(PlayerPawn p, bool byHand, bool press, bool relPress, bool off, Vector3 hand)
	{
		switch (phase)
		{
		case IDLE:
			if (relPress && !(byHand && byButton) && rounds < clipSize && Any()) { phase = BYSELF; clock = 0; opened = true; }
			else if (byHand && press && opened && rack >= rackCm && rounds < clipSize && AtPouch(p, hand))
			{
				clock = Take(clipSize - rounds);
				if (clock > 0) { phase = CARRY; Say(p, "magup", 0.8); WOSF_At.Buzz(p, 1 - side, 0.4, 2); }
			}
			break;
		case CARRY:
			if (!byHand || !off || !opened) { GiveBack(clock); clock = 0; phase = IDLE; break; }
			if (HeldNear(p, Swung(wellAt)) < PORT_NEAR * assist)
			{
				slideIn = slideWas = 1; rounds += clock; clock = 0; phase = IDLE;
				Say(p, "magin"); Thump(p, 1 - side, 0.9, 3); Thump(p, side, 0.4, 2);
			}
			break;
		case BYSELF:
			if (clock == 0) StartGhost(p);
			clock++;
			if (clock < 16 && byHand && press && opened && rack >= rackCm && AtPouch(p, hand))       // his own hand is quicker: it is his again
			{
				clock = Take(clipSize - rounds);
				phase = clock > 0 ? CARRY : IDLE;
				if (clock > 0) { Say(p, "magup", 0.8); WOSF_At.Buzz(p, 1 - side, 0.4, 2); }
				break;
			}
			if (clock == 16) { rounds += Take(clipSize - rounds); Say(p, "magin"); }
			if (clock == 26) opened = false;
			if (clock > 26 && rack == 0) phase = IDLE;
			break;
		}
	}
	bool AtPouch(PlayerPawn p, Vector3 hand)
	{
		if (gripAsks) return inPouch;
		if ((hand - wellAt).Length() < POUCH_MIN) return false;
		return WOSF_At.Opt(p, "pouch", 0) == 0 || p.OffhandPos.z < Brow(p) - 0.4 * WOSF_At.HisOwn(p, 'vr_vunits_per_meter', 34) / WOSF_At.PS();
	}
	double Up(Vector3 v) { return -(v dot magWay); }          // how far up the well
	// is that hand at the magazine's foot? While the slide stands open over a loaded magazine it is the slide that wants a hand: then only from below, where a magazine is pulled from. Between the two, a pistol's
	// slide is a hand's width from it, the magazine took the squeeze that was meant for the slide (tests/slide, 2026-12-25: 9 pulls of 60)
	bool AtMag(Vector3 hand) { return false; }                // NO HAND PULLS A MAGAZINE OUT (the owner, 2026-12-30): it took the squeeze that was meant for a pistol's slide. The Reload button, the flick and the trigger at the floor let it go

	double Most(double part) { return clamp(1 - (1 - part) * assist, 0.15, 1); }       // how much of a push or a pull has to be done
	void LoadMagazine(PlayerPawn p, bool byHand, bool press, bool relPress, bool off, Vector3 hand)
	{
		if (byHand && press && (phase == IDLE || phase == EMPTY) && Keeps(p) && !(gripAsks && inPouch))      // (in the pouch a new one: the old one has just dropped beside that hand, and it had that again)
		          // picked up off the floor: into the hand, or the pocket if the gun has one in it
		{
			let m = Found(p);
			if (m)
			{
				Say(p, "magup", 0.8); WOSF_At.Buzz(p, 1 - side, 0.6, 3);
				if (phase == EMPTY) { clock = m.left; m.Destroy(); phase = CARRY; away = true; }
				else m.Pocket(p);
				return;
			}
		}
		switch (phase)
		{
		case IDLE:
			if (relPress && byHand && byButton) { if (magIn) { phase = DROP; clock = 0; Say(p, "magout"); } }
			else if (relPress && Any()) { phase = BYSELF; clock = 0; if (magIn) Say(p, "magout"); }
			break;
		case DROP:                                           // the button: it slides out by itself
			magOut += DROP_CM / 4;
			if (magOut >= DROP_CM || !magIn) { if (bound) { GiveBack(half); half = 0; } Spill(p, 0, rounds); MagGone(p); }
			break;
		case OUTHAND:                                        // pulled out by the hand on it
			magOut = clamp(grabAt - Up(hand), 0, 40);
			if (!off) { phase = IDLE; if (magOut > 3) { Spill(p, 0, rounds); MagGone(p); } else magOut = 0; }
			else if (magOut > LEAVE_BELOW)
			{
				magIn = false; magOut = 0; phase = CARRY; clock = rounds; rounds = 0; away = false;
				if (bound) { int o = half; half = clock; clock = o; Say(p, "tick", 0.8); WOSF_At.Buzz(p, 1 - side, 0.5, 2); }      // two back to back: the other one is up now
			}
			break;
		case EMPTY:
			if (byHand && press && AtPouch(p, hand))
			{
				clock = Take(clipSize);
				if (clock > 0) { phase = CARRY; away = true; if (bound) half = Take(clipSize); Say(p, "magup", 0.8); WOSF_At.Buzz(p, 1 - side, 0.5, 3); }
			}
			else if (relPress && !(byHand && byButton) && Any()) { phase = BYSELF; clock = CanGhost(p) ? 0 : 6; }
			break;
		case CARRY:
		{
			if (!byHand) { HandBack(); phase = BYSELF; clock = 6; break; }
			if (!off && gripHas && Other(p)) { HandBack(); break; }                // let go on the way: back into the pouch, there is no hand to pick it up
			if (!off) { if (bound) { GiveBack(half); half = 0; } if (!Keeps(p)) GiveBack(clock); Spill(p, 1, clock); phase = EMPTY; clock = 0; break; }
			Vector3 top = InMe(p, WOSF_At.At(p, 1 - side, heldTopAt)), d = top - wellAt;
			double deep = Up(d);
			Vector3 beside = d + magWay * deep;
			double cap = REACH * assist, mouth = (wellAt - magTopAt) dot magWay;
			if (beside.Length() > cap || deep < -cap) away = true;                 // one just pulled out has to leave the gun before it can go back in
			if (away && beside.Length() < cap && deep < mouth + cap * 0.5 && deep > -cap)      // caught, however he holds it (his answer, 2026-12-22): it goes on the well's own line, and he only has to push along it
			{
				phase = INSERT; magIn = true; rounds = clock;
				magOut = magWas = (top - magTopAt) dot magWay;
				grabAt = Up(hand) + magOut;
				WOSF_At.Buzz(p, 1 - side, 0.4, 2);
			}
			break;
		}
		case INSERT:
			magOut = grabAt - Up(hand);
			if (!off) { if (magOut < 3) { Home(p); break; } Spill(p, 0, rounds); MagGone(p); break; }
			// HOME AS SOON AS IT IS AT THE MOUTH: its top within 6 cm (times the assist) of the well, and the gun takes it the rest of the way. BD22's 60%
			// of the way in still had his controllers hitting each other (2026-12-22, asked twice)
			if (magOut < (wellAt - magTopAt) dot magWay + MOUTH * assist) { slideIn = slideWas = min(1.6, magOut / 7); Home(p); break; }
			if (magOut > (wellAt - magTopAt) dot magWay + REACH * assist * LEAVE_MUL) { clock = rounds; rounds = 0; magIn = false; magOut = 0; phase = CARRY; }
			break;
		case BYSELF:                                         // something in the other hand, or the setting: it reloads itself
			if (clock == 0) StartGhost(p);
			clock++;
			if (clock > 4 && clock < 24 && !magIn && byHand && press && AtPouch(p, hand))        // his own hand is quicker: it is his again
			{
				clock = Take(clipSize);
				phase = clock > 0 ? CARRY : EMPTY;
				if (clock > 0) { away = true; Say(p, "magup", 0.8); WOSF_At.Buzz(p, 1 - side, 0.5, 3); }
				break;
			}
			if (clock <= 4 && magIn) { magOut += DROP_CM / 4; if (clock == 4) { if (Spare() < clipSize * 2) { GiveBack(rounds); rounds = 0; }      /* not enough left for a new one in each hand: what was in it goes back first */ Spill(p, 0, rounds); MagGone(p); phase = BYSELF; } }
			else if (ghosting)                                  // with the hand seen doing it (moves.py auto)
			{
				if (clock == 12) { rounds = Take(clipSize); magIn = rounds > 0; magOut = magWas = AutoOut(12); if (!magIn) { phase = EMPTY; break; } }
				if (clock >= 12 && clock <= 29) magOut = AutoOut(clock);
				if (clock == 24) Say(p, "magup", 0.6);
				if (clock == 29) { magOut = 0; Say(p, "magin"); Say(p, "magslap", 0.8); Thump(p, side, 0.9, 4); Thump(p, 1 - side, 0.6, 3); }
				RackItself(p, 8);
				break;
			}
			else if (clock == 24) { rounds = Take(clipSize); magIn = rounds > 0; magOut = magWas = DROP_CM; if (!magIn) phase = EMPTY; }
			else if (clock > 24 && clock <= 30) magOut = max(0, magOut - DROP_CM / 6);
			if (clock == 30) Say(p, "magin");
			RackItself(p);
			break;
		}
	}
	// A CYLINDER THAT IS SWAPPED WHOLE (the owner, 2026-12-30). Reload, the flick or the trigger at the floor drop it, with what is left in it. With a free hand there the next one is that hand's to bring, all of it at
	// once; with the gesture, a gun in each hand, or Reload again, it comes by itself. While it is in, a hand from the belt still puts single rounds in (handful)
	bool DrumWork(PlayerPawn p, bool byHand, bool press, bool relPress, bool off, Vector3 hand)
	{
		if (phase == IDLE && relPress && Any() && (drumOut || rounds < Cap() || !chamber))
		{
			bool his = byHand && byButton && !drumOut;
			if (!drumOut) DrumFalls(p);
			if (!his) { phase = BYSELF; clock = 0; }
			return true;
		}
		if (!drumOut) return false;
		if (phase == IDLE)
		{
			if (byHand && press && !racking && AtPouch(p, hand))
			{
				clock = Take(clipSize);
				if (clock > 0) { phase = CARRY; away = true; Say(p, "magup", 0.9); WOSF_At.Buzz(p, 1 - side, 0.6, 3); }
			}
		}
		else if (phase == CARRY)
		{
			if (!byHand || !off) { GiveBack(clock); clock = 0; phase = IDLE; return true; }
			double near = min(HeldNear(p, wellAt), (InMe(p, WOSF_At.At(p, 1 - side, drumHeld)) - bayAt).Length() - 4);
			if (near > PORT_AWAY * assist) away = true;
			else if (near < PORT_NEAR * assist && away) { int n = clock; clock = 0; DrumGoesIn(p, n, 0.6); WOSF_At.Buzz(p, 1 - side, 0.9, 4); }
		}
		else if (phase == BYSELF)
		{
			clock++;
			if (clock == 6) Say(p, "magup", 0.8);
			if (clock >= 18) { clock = 0; DrumGoesIn(p, Take(clipSize), 1); }
		}
		return true;
	}
	void DrumGoesIn(PlayerPawn p, int n, double from)
	{
		rounds = n; chamber = false; spent = false; drumOut = false; phase = IDLE; drumBy = drumWas = from;
		Feed1(); if (chambers > 0) { turnGoal = 360.0 / chambers * (counts - Shown()); turn = turnWas = turnGoal; turnBy = 0; }
		Say(p, "magin"); WOSF_At.Buzz(p, side, 0.9, 4);
	}
	void DrumFalls(PlayerPawn p)
	{
		int n = rounds + (chamber ? 1 : 0);
		rounds = 0; chamber = false; spent = false; drumOut = true;
		if (WOSF_At.Opt(p, "keepammo", 1) == 0 || Spare() < clipSize) { GiveBack(n); n = 0; }
		if (Endless()) n = 0;
		Say(p, "magout"); WOSF_At.Buzz(p, side, 0.7, 4);
		class<Actor> c = drumKind; let m = c ? Actor.Spawn(c, WOSF_At.At(p, side, bayAt), NO_REPLACE) : null; if (!m) return;
		m.frame = clipSize - clamp(n, 0, clipSize); m.angle = p.angle; m.target = p;
		let dm = WOSF_DroppedMag(m); if (dm) { dm.left = n * Unit(); dm.full = clipSize * Unit(); dm.kind = feed; }
		m.vel = p.vel + (frandom(-0.4, 0.4), frandom(-0.4, 0.4), -1.0);
	}
	// what the free hand holds is more than the one round of its usual picture: 1, 2, 3 for two, three, four of them, 4 for the cylinder; 0: the usual one
	int InHandful() { return loading != SHELLS || phase != CARRY ? 0 : drumOut ? 4 : handful > 0 ? clamp(clock, 1, 4) - 1 : 0; }
	void LoadShells(PlayerPawn p, bool byHand, bool press, bool relPress, bool off, Vector3 hand)
	{
		if (drumSwaps && DrumWork(p, byHand, press, relPress, off, hand)) return;
		if (justIn > 0)
		{
			justIn--;
			if (trick == 'ram' && Fun(p) && shove > RAM_CM && (hand - wellAt).Length() < 36 && rounds < Cap() && (phase == IDLE || phase == CARRY))      // rammed, straight in: the rest go in behind it
			{
				int more = phase == CARRY ? min(clock, Cap() - rounds) : 0;
				rounds += more;
				if (phase == CARRY) { GiveBack(clock - more); clock = 0; phase = IDLE; }
				rounds += Take(Cap() - rounds);
				justIn = 0; tricks++;
				Say(p, "clang", 0.9); WOSF_At.Buzz(p, side, 1.0, 4); kick = max(kick, 0.25);
			}
		}
		switch (phase)
		{
		case IDLE:
			if (relPress && !(byHand && byButton) && (rounds < Cap() || !chamber) && Any()) { if (Celled()) CellOut(p, true); phase = BYSELF; clock = 0; }      // (one gun and a free hand: a shell gun has nothing to drop, so the button does nothing)
			else if (relPress && Celled()) CellOut(p, false);
			else if (byHand && press && !racking && rounds < Cap() && !(Celled() && chamber) && AtPouch(p, hand))
			{
				clock = Take(Celled() ? Cap() - rounds : min(handful > 0 ? handful : grabs * clamp(WOSF_At.Opt(p, "shells", 1), 1, 4), Cap() - rounds));
				if (clock > 0) { phase = CARRY; away = true; Say(p, "magup", 0.8); WOSF_At.Buzz(p, 1 - side, 0.4, 2); }
			}
			break;
		case CARRY:
		{
			if (!byHand || !off || rounds >= Cap()) { GiveBack(clock); clock = 0; phase = IDLE; break; }
			double near = HeldNear(p, wellAt);
			if (near > PORT_AWAY * assist) away = true;
			else if (near < PORT_NEAR * assist && away && ActionOpen())
			{
				int put = min(clock, Cap() - rounds, Celled() ? clipSize : handful > 0 ? handful : clamp(WOSF_At.Opt(p, "shells", 1), 1, 4));
				away = false; rounds += put; clock -= put; slideIn = slideWas = 1;
				justIn = 5;
				if (!hasRack) Feed1();
				Say(p, "magin"); Thump(p, 1 - side, 0.8, 3); Thump(p, side, 0.3, 2);
				if (clock <= 0) { clock = 0; phase = IDLE; }
			}
			break;
		}
		case BYSELF:                                         // the button: one after another; the trigger stops it
			if (clock == 0 && !ghosting) StartGhost(p);
			clock++;
			if (clock < 32 && byHand && press && !racking && rounds < Cap() && AtPouch(p, hand)) { phase = IDLE; ghost = 0; ghosting = false; LoadShells(p, byHand, press, false, off, hand); break; }      // his own hand is quicker: it is his again
			if (clock < 32)
			{
				if ((p.player.cmd.buttons & Fires()) && !heldOver && rounds > 0) { clock = 31; ghost = 0; ghosting = false; }      // (not the very pull that asked for it)
				else if (clock >= 12 && !gDone)
				{
					if (rounds < Cap() && Any()) { rounds += Take(Celled() ? Cap() - rounds : 1); if (!hasRack) Feed1(); Say(p, "magin"); clock = 0; }
					else if (ghosting) { gDone = true; clock = 20; }       // (the hand has to get from the port to the pump)
					else clock = 31;
				}
			}
			RackItself(p);
			break;
		}
	}
	// THE TOSS: the gun hops out of the hand, the hand catches it by the pump, a jerk works it by its own weight, and it goes back into the grip
	void InTheAir(PlayerPawn p)
	{
		tossClock++;
		if (tossing == TOSS_UP)
		{
			toss = min(1.0, tossClock / AIR);
			if (toss >= 1) { tossing = TOSS_HELD; tossClock = 0; Say(p, "magin", 0.6); WOSF_At.Buzz(p, side, 0.7, 3); }
		}
		else if (tossing == TOSS_HELD)
		{
			if (tossClock > 100)
			{
				int n = tossClock - 100;
				rack = rackCm * (n <= 3 ? n / 3.0 : max(0, (7 - n) / 3.0));
				if (n == 3) { pulled = true; Say(p, "rack"); WOSF_At.Buzz(p, side, 1.0, 3); Eject(p); }
				if (n >= 7) { rack = 0; pulled = false; Feed1(); Say(p, "close", 0.9); WOSF_At.Buzz(p, side, 0.9, 3); tossing = TOSS_BACK; tossClock = 0; }
			}
			else if (tossClock > 70) { tossing = TOSS_BACK; tossClock = 0; }           // no jerk: it goes back as it was
		}
		else
		{
			toss = max(0, 1 - tossClock / AIR);
			if (toss <= 0) { tossing = 0; WOSF_At.Buzz(p, side, 0.5, 2); }
		}
	}
	void RackItself(PlayerPawn p, int late = 0)
	{
		int c = clock - (chamber ? 0 : late);
		if (c <= 32) return;
		if (chamber || rounds <= 0 || !hasRack) { if (!chamber && rounds > 0) { locked = false; Feed1(); } phase = IDLE; return; }
		if (acts == ACT_CRANK) { rack += rackCm / 14; if (rack >= rackCm - 1) { CrankDone(p); phase = IDLE; } return; }      // nobody to turn it: it goes round by itself
		selfWork = true;
		if (c <= 37) { rack = min(rackCm, rack + rackCm / 4); if (c == 37) { pulled = true; Say(p, "rack"); Eject(p); } }
		else phase = IDLE;                                   // let go: it springs back and feeds
	}
	void MagGone(PlayerPawn p) { if (!Keeps(p)) GiveBack(rounds); rounds = 0; magIn = false; magOut = 0; phase = EMPTY; }
	void Home(PlayerPawn p)
	{
		magOut = 0; phase = IDLE; palmLeft = 10;
		if (acts == ACT_CRANK && chamber) { chamber = false; GiveBack(1); }      // a new magazine wants its turn of the crank, whatever was left in the gun; that round goes back into his pocket
		if (!hasRack) Feed1();
		Say(p, "magin"); Say(p, "magslap", 0.7);
		WOSF_At.Buzz(p, 1 - side, 1.0, 4); WOSF_At.Buzz(p, side, 0.6, 3);
	}
	// how near what the free hand holds is to a place on the gun: any of it, not only its tip (cm)
	double HeldNear(PlayerPawn p, Vector3 to)
	{
		Vector3 a = InMe(p, WOSF_At.At(p, 1 - side, heldTopAt)), d = InMe(p, WOSF_At.At(p, 1 - side, heldTopAt - heldAxis * 6)) - a;
		return (a + d * clamp(((to - a) dot d) / max(0.01, d dot d), 0, 1) - to).Length();
	}
	int Cap() { return (chambers > 0 || Unit() > 1) && works != BREAKS && chamber ? clipSize - 1 : clipSize; }      // a drum's round to be fired is one of its own
	int Shown()                                             // how many of its rounds can be seen in it
	{
		if (works == BREAKS) return spent ? clipSize : Direct() ? min(clipSize, Endless() ? clipSize : Spare()) : rounds;
		return min(clipSize, Direct() ? (Endless() ? clipSize : Spare()) : rounds + chamber);
	}
	void Feed1() { if (!chamber && magIn && rounds > 0) { chamber = true; rounds--; } }
	// racked: the empty case, or the live round that was in it, flies out
	void Eject(PlayerPawn p)
	{
		if (spent) { spent = false; Brass(p); }
		else if (chamber) { chamber = false; Brass(p); }          // a live round racked out is gone: the count goes down by one. It went back in his pocket, and the count went up (his word, 2026-12-24 11:10)
	}
	// a magazine keeps what is in it, if he wants it so
	bool Keeps(PlayerPawn p) { return loading == MAGAZINE && WOSF_At.Opt(p, "keepammo", 1) != 0 && !Endless(); }
	// one of ours with rounds in it, on the floor under the free hand
	WOSF_DroppedMag Found(PlayerPawn p)
	{
		Vector3 h = WOSF_At.At(p, 1 - side, (-1.5, 0, -4.2)); class<Actor> c = magKind;
		WOSF_DroppedMag best = null; double near = 24 * assist * WOSF_At.CmToMap(p);
		let it = ThinkerIterator.Create("WOSF_DroppedMag");
		for (let m = WOSF_DroppedMag(it.Next()); m; m = WOSF_DroppedMag(it.Next()))
			if (m.left > 0 && m.GetClass() == c && (m.pos - h).Length() < near) { near = (m.pos - h).Length(); best = m; }
		return best;
	}
	void Spill(PlayerPawn p, int hand, int n)
	{
		if ((hand == 0 && !magIn) || !hasMag) return;
		class<Actor> c = magKind;
		if (!c) return;
		let m = Actor.Spawn(c, hand ? WOSF_At.At(p, 1 - side, heldTopAt - heldAxis * 9) : WOSF_At.At(p, side, magGrabAt + magWay * magOut), NO_REPLACE);
		let dm = WOSF_DroppedMag(m);
		if (dm) { dm.left = Keeps(p) ? n : 0; dm.full = clipSize; dm.kind = feed; dm.target = p; if (stack > 0) dm.frame = Gone(n); }
		if (m) { m.angle = p.angle; m.vel = p.vel + (frandom(-0.4, 0.4), frandom(-0.4, 0.4), -1.0) + fling; }
		fling = (0, 0, 0);
	}
	bool Celled() { return cellKind != 'None'; }                // fed by a cell, whole: one goes out, one goes in, as a magazine does (2026-12-23 10:46: "we can drop it early too like any other clip gun")
	// the cell let go with shots still in it. They stay in it where magazines keep their ammo, unless there is not enough left for a new one (back)
	void CellOut(PlayerPawn p, bool back)
	{
		int n = rounds + (chamber ? 1 : 0);
		if (n <= 0) return;
		rounds = 0; chamber = false;
		if (WOSF_At.Opt(p, "keepammo", 1) == 0 || (back && Spare() < clipSize)) { GiveBack(n); n = 0; }
		if (Endless()) n = 0;
		Say(p, "magout"); WOSF_At.Buzz(p, side, 0.5, 3);
		SpentCell(p, n);
	}
	void SpentCell(PlayerPawn p, int n = 0)
	{
		class<Actor> c = cellKind;
		let m = c ? Actor.Spawn(c, WOSF_At.At(p, side, cellAt), NO_REPLACE) : null;
		if (!m) return;
		m.frame = cellFrame * (clipSize - clamp(n, 0, clipSize)) / max(1, clipSize); m.angle = p.angle; m.target = p;
		let dm = WOSF_DroppedMag(m);
		if (dm) { dm.left = n * Unit(); dm.full = clipSize * Unit(); dm.kind = feed; }
		m.vel = p.vel + (frandom(-0.4, 0.4), frandom(-0.4, 0.4), -1.0);
	}
	void Brass(PlayerPawn p)
	{
		class<Actor> k = casingKind;
		if (!k || !WOSF_At.Opt(p, "casings", 1)) return;
		let c = Actor.Spawn(k, WOSF_At.At(p, side, portAt), NO_REPLACE);
		if (!c) return;
		let lies = WOSF_Game(EventHandler.Find("WOSF_Game")); if (lies) lies.Lies(c);
		c.vel = p.vel + WOSF_At.Way(p, side, (frandom(-1.6, -0.6), (side ? 1 : -1) * frandom(3.0, 4.4), frandom(1.8, 2.8)));
		c.angle = p.angle + frandom(-20, 20); c.pitch = frandom(-30, 30);
		if (hasHull)                                             // it was seen riding out on the bolt: it leaves from there, lying as it lay, and only then turns over
		{
			c.angle = p.angle; c.pitch = p.pitch;
			if (WOSF_At.Good(p, side)) { Vector3 d = WOSF_At.Dir(p, side, 0, 0); c.angle = atan2(d.y, d.x); c.pitch = -WOSF_At.Pitch(p, side); }
			c.vel = p.vel + WOSF_At.Way(p, side, (frandom(-1.0, -0.5), (side ? 1 : -1) * frandom(2.6, 3.4), frandom(1.6, 2.2)));
			c.prev = c.pos;
		}
		double big = WOSF_At.OptF(p, "casing_size", 1);
		c.Scale *= big;
	}

	// ---- one shot
	action void A_Shoot()
	{
		let p = PlayerPawn(self);
		let w = invoker;
		if (w.Swing(p)) return;
		// pointed at the floor, the trigger asks for a reload
		if (w.phase == BYSELF && w.WantsAmmo() && !w.Direct() && w.ByGesture(p) && WOSF_At.Good(p, invoker.side) && WOSF_At.Pitch(p, invoker.side) < -max(40, WOSF_At.OptF(p, "down", 60)))      // it is loading itself: not a shot into the floor in the middle of it (2026-12-30)
		{
			w.heldOver = true; w.building = 0; w.oneOnly = false; w.altAsk = 0;
			player.SetPsprite(invoker.Psp(), w.FindState("DryHold"));
			return;
		}
		if (w.burstLeft == 0 && w.ByGesture(p) && !w.Direct() && (w.phase == IDLE || w.phase == EMPTY) && !w.racking && ((w.WantsAmmo() && w.Any()) || w.UnderWants(p)) && !w.opened && WOSF_At.Good(p, invoker.side) && WOSF_At.Pitch(p, invoker.side) < -(w.Dry() ? 30 : max(40, WOSF_At.OptF(p, "down", 60))))
		{
			w.OwnOver(p); w.loadWait = ASKFOR; w.byButton = false; w.heldOver = true; w.building = 0; w.oneOnly = false; w.altAsk = 0;
			player.SetPsprite(invoker.Psp(), w.FindState("DryHold"));
			return;
		}
		int kind = w.burstLeft > 0 ? w.shotOf : w.altAsk > 0 ? w.altAsk : w.sel >= 2 ? w.sel - 1 : 0, kk = kind - 1;      // whose shot this is: 0 its own
		if (w.mixed && w.burstLeft == 0 && w.altAsk == 0) { kind = w.InChamber(); kk = kind - 1; }      // the shell that is in it says what it is (feeds.zs)
		if (kind > 0 && w.kAlt[kk] && w.works == BREAKS && !w.Enough(kind) && w.CanShoot()) { kind = 0; kk = -1; }      // both barrels, and one shell left: that one goes, as in the Golden Souls games
		w.altAsk = 0; w.shotOf = kind;
		bool ready = w.CanShoot() && w.Enough(kind), one = kind == 0 && w.Twin2() && w.Costs() == 1; int cost = w.Costs(); w.oneOnly = false;
		if (kind > 0) cost *= max(1, w.kUse[kk]);
		if (!ready) { w.OwnOver(p); w.burstLeft = 0; w.Say(p, "dry"); WOSF_At.Buzz(p, invoker.side, 0.2, 1); player.SetPsprite(invoker.Psp(), w.FindState("Dry")); return; }
		if (w.burstLeft == 0 && w.Gathers(p, kind)) return;       // held, and let go: that is the shot
		bool first = !player.refire; w.owesRest = true;
		w.sinceShot = 0; w.restN = 0; w.restMore = max(0, w.fPace + (kind > 0 ? w.kTics[kk] : 0)); w.building = 0; w.fumes = 150; w.twirl = 0; w.twirlWas = 0;
		if (w.shares > 1 && ++w.shareN % w.shares != 0) { }          // this one is still out of the last round
		else if (w.Direct())
		{
			w.thin = w.weakKind != 'None' && !w.Endless() && w.Spare() < cost;
			w.Take(cost);
			if (w.classic) { w.cycle = 0; w.opened = false; w.rack = 0; w.spent = false; }      // still shutting, or still being pumped: it is done (Hinge; a pump lost a beat to it now and then)
			if (one && !w.oneGone && w.Any()) w.oneGone = true;      // the other barrel is still loaded
			else { w.oneGone = false; if (w.works == PUMP || (w.works == BREAKS && w.chambers == 0)) w.spent = true; }
		}
		else if (w.works == BREAKS) { w.rounds -= cost; w.empties += cost; w.spent = true; }
		else
		{
			w.chamber = false;
			if (kind > 0) w.rounds = max(0, w.rounds - (w.kUse[kk] - 1));      // a dear one takes more out of the magazine
			if (w.works == PUMP) w.spent = true;
			else if (w.WindEach() && w.magIn && w.rounds > 0) { }        // the next one wants its turn of the crank first
			else if (w.magIn && w.rounds > 0 && (w.loading == SHELLS || w.phase != CARRY)) { w.chamber = true; w.rounds--; }
			else if (w.hasRack) w.locked = true;                // the last one: it stays open
			else if (w.cellKind != 'None') w.SpentCell(p);
		}
		int own = kind == 0 && !w.exact ? w.OwnAsk(p, 0) : -1;       // it has a firing of its own (own.zs)
		if (own >= 0) { w.ownOn = true; w.ownStep = 0; w.OwnTook(p, own - 1); A_OwnThrow(); }
		Sound s = one ? (w.Louder("fire") ? "wosf/shotgun/x/fire" : "weapons/shotgf") : w.Heard("fire");      // one barrel sounds as one
		if (one && w.Louder("one")) s = w.Heard("one");           // one barrel alone, where the mod has a sound for it
		if (kind > 0 && w.kSound[kk]) s = String.Format("%sshot%d", w.snd, kind);
		if (!w.Direct() && !w.chamber && w.rounds <= 0 && w.Louder("last")) w.Say(p, "last");      // the ping after the last round
		int pel = own >= 0 ? 0 : kind > 0 ? max(1, w.kPellets[kk]) : one ? max(1, w.pellets / 2) : w.pellets, boomWas = w.boom, hurt = kind > 0 ? w.kDamage[kk] : w.shotDamage;
		hurt = max(1, int(hurt * w.Share01(kind) + 0.5)); w.Warms();
		if (kind > 0 && w.kBurst[kk] > 1)                     // the rest of a burst comes by itself (A_Rest)
		{
			w.burstLeft = (w.burstLeft > 0 ? w.burstLeft : w.kBurst[kk]) - 1; w.burstWait = 0;
			if (w.burstLeft > 0) w.restMore = 99;
		}
		if ((own < 0 || w.ownLoud) && (w.chargeTics == 0 || w.buildSays || kind > 0) && (!w.Steady(kind) || w.Begins(kind))) A_StartSound(s, CHAN_WEAPON, CHANF_OVERLAP, 1 - w.fQuiet * 0.7, ATTN_NORM, 1 + w.fQuiet * 0.2);
		if (w.fQuiet > 0.4) w.PartSay(p, w.With('quiet'), "quiet");      // its own shot, small, and the silencer's thump on top: two guns with one still sound like two
		// a shot leaves the hand, not the sight above it, so the sight is zeroed: the two meet zeroCm ahead
		// (the engine turns these angles with the hand, roll and all)
		double up = w.Rise(), aside = 0;
		[aside, up] = w.ShotOff(up);                            // where the gun points, if it is behind the hand (weight.zs)
		double wide = (w.braced || w.cupped ? w.spreadTwo : w.spreadOne) * w.fSpread * (w.shouldered ? 0.5 : 1);      // (word for word as forge2/avatar/hold.py looks for it)
		if (w.exact) wide = 0;
		else if (kind > 0) wide = (w.braced || w.cupped ? w.kTwo[kk] : w.kOne[kk]) * w.fSpread * (w.shouldered ? 0.5 : 1);
		Name still = 'WOSF_StillPuff', flies = kind > 0 ? w.kMissile[kk] : w.missileKind;
		if (w.buildOf[kind] > 0 && w.power >= 1 && w.fullOf[kind] != 'None') flies = w.fullOf[kind];      // it has gathered all it can hold
		if (w.thin && w.Direct()) flies = w.buildOf[kind] > 0 && w.power >= 1 && w.weakFull != 'None' ? w.weakFull : w.weakKind;
		class<Actor> puff = w.exact ? still : w.puffKind, shot = flies;
		// Doom's own scatter: always for a shotgun's pellets, for the rest only if asked (and never on the first shot, as in Doom)
		// how far to the side and how far up it scatters: a second kind has its own, and two at once may scatter more than one (own.zs)
		double wideBy, highBy; [wideBy, highBy] = w.Scatters(p, kind);
		int many = kind == 0 ? w.pellets : pel; bool two = kind == 0 && w.Paired(p), doom = wideBy > 0 && !w.exact && (many > 1 || two || (WOSF_At.Opt(p, "spread", 1) == 1 && !first));
		if (wideBy > 0 && many == 1 && first) wide = 0;
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (air) { air.taking = !w.exact && (WOSF_At.Opt(p, "bullets", 0) || (w.DoesAny(kind) && WOSF_Game.TheirsFly())) ? p : null; air.pellets = pel; air.from = w; air.firing = w.exact ? null : p; air.heavy = hurt * w.fHurt * (w.dice ? 2 : 1) >= WOSF_Game.DK_HEAVY; if (!w.exact) { air.Doing(w, kind); air.Credit(w); } }
		bool lined = own < 0 && air && !w.exact && w.lineOf[kind] != LN_NONE;      // a beam, a rail, a flame, lightning (shots.zs)
		if (lined) { w.FireLine(p, air, kind, max(1, int(hurt * w.fHurt + 0.5))); pel = 0; }
		for (int i = 0; i < pel; i++)
		{
			double turn = frandom(0, 360), far = wide * sqrt(frandom(0, 1));
			double sx = doom ? (frandom(-0.5, 0.5) + frandom(-0.5, 0.5)) * wideBy : far * cos(turn);
			double sy = doom ? (frandom(-0.5, 0.5) + frandom(-0.5, 0.5)) * highBy : far * sin(turn);
			if (kind > 0) sx += (i - (pel - 1) * 0.5) * w.kFan[kk];      // side by side: two rockets
			if (shot)
			{
				Actor a, b;
				[a, b] = A_FireProjectile(shot, aside + sx, false, 0, 0, FPF_AIMATANGLE | FPF_NOAUTOAIM, up + sy);
				if (air && b && !w.exact)
				{
					let fly = w.flyOf[kind];
					if (fly && fly.Ours())                       // one of our own goes in its place, and carries its blast (flight.zs)
					{
						let own = WOSF_Charge.Make(p, w, kind, shot, max(1, int(hurt * w.fHurt + 0.5)), b.pos, fly);
						if (own) { own.vel = b.vel; own.angle = b.angle; own.pitch = b.pitch; if (w.chargeKind == 'None') own.A_SetRenderStyle(b.Alpha, b.GetRenderStyle()); b.Destroy(); b = own; }
					}
					else { air.Note(b, w, kind); air.Claim(b, w); }
					w.Sent(p, air, b, kind);
				}
				if (w.exact && b)
				{
					Vector3 line = WOSF_At.At(p, invoker.side, w.BoreLine() + (1000, 0, 0)) - WOSF_At.At(p, invoker.side, w.BoreLine()), go = b.vel;
					Console.Printf("BALL slope %.4f turn %.2f", go.z / go.xy.Length(), Actor.DeltaAngle(VectorAngle(go.x, go.y), VectorAngle(line.x, line.y)));
				}
			}
			else A_FireBullets(aside + sx, up + sy, -1, max(1, int(hurt * w.fHurt + 0.5)), puff, (w.dice ? 0 : FBF_NORANDOM) | FBF_EXPLICITANGLE | FBF_NORANDOMPUFFZ);   // -1: one bullet, and the first of a burst is aimed too
		}
		if (own < 0 && kind == 0 && w.besideN > 0 && !one) A_Beside(aside, up, puff);      // the ball that comes with the pellets (own.zs)
		if (kind > 0 && w.kBoom[kk] >= 0) w.boom = w.kBoom[kk];
		if (air) { air.taking = null; air.firing = null; if (!w.exact) { air.Paid(w); air.Doing(null, 0); } if (one) w.boom = 1; if (!w.exact && !w.Steady(kind)) air.Shot(p, w); }
		if (w.exact)
		{
			Vector3 m = WOSF_At.At(p, invoker.side, w.BoreLine()), q = WOSF_At.At(p, invoker.side, w.BoreLine() + (1000, 0, 0)) - m, e = WOSF_At.At(p, invoker.side, w.Eye()) - p.AttackPos;
			Console.Printf("BARREL slope %.4f sight up %.2f zero %.1f", q.z / q.xy.Length(), e.z, w.zeroCm * WOSF_At.HisOwn(p, 'vr_vunits_per_meter', 34) * 0.01);
		}
		A_GunFlash("Nothing", GFF_NOEXTCHANGE);
		if (w.fQuiet > 0) p.A_AlertMonsters(1024 * (1 - w.fQuiet)); else p.A_AlertMonsters();
		if (w.chambers > 0) w.turnGoal += 360.0 / w.chambers;
		w.kick = kind > 0 ? w.kKick[kk] : w.Steady(0) ? 0.15 : one ? 0.6 : 1; w.kickWas = w.Steady(kind) ? w.kick : 0.4; w.flash = w.Steady(kind) ? 0 : 3; w.flashTurn = (w.flashTurn + random(1, 2)) % 3;
		if (w.works != PUMP && w.works != BREAKS) { w.bolt = w.boltCm; w.Brass(p); }
		WOSF_At.Buzz(p, invoker.side, 0.9, 3);
		if (w.braced || w.cupped) WOSF_At.Buzz(p, 1 - invoker.side, 0.45, 2);
		int boomNow = w.boom; w.boom = boomWas;
		if (!WOSF_At.Opt(p, "light", 1) || (w.fQuiet > 0.4 && !w.Steady(kind))) return;
		let l = WOSF_FlashLight(Actor.Spawn("WOSF_FlashLight", WOSF_At.At(p, invoker.side, w.Nose() + (6, 0, 0)), NO_REPLACE));
		if (l) l.tint = w.flashColor;
		if (air && air.fx && !w.Steady(kind)) WOSF_Glow.OfShot(p, WOSF_At.At(p, invoker.side, w.Nose()), WOSF_At.Way(p, invoker.side, (1, 0, 0)), w.flashColor, boomNow);
	}
	// a gun that builds up: it hums, its lamps come on, and nothing stops it once it has begun
	// how long it builds up: a third of it with the fire rates unlocked
	clearscope int Charge() { return owner && WOSF_At.Opt(PlayerPawn(owner), "rate", 0) ? (chargeTics + 2) / 3 : chargeTics; }
	action void A_Build()
	{
		let w = invoker;
		if (w.building == 0)
		{
			if (!w.CanShoot()) { player.SetPsprite(invoker.Psp(), w.FindState("Shoot")); return; }
			Sound s = w.Heard(w.buildSays ? "build" : "fire");
			A_StartSound(s, CHAN_WEAPON, CHANF_OVERLAP);
		}
		w.building++;
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (air) air.Fill(PlayerPawn(self), w, min(1.0, double(w.building) / max(1, w.Charge())));
		if (w.building % 5 == 0) WOSF_At.Buzz(PlayerPawn(self), invoker.side, 0.15 + 0.5 * w.building / max(1, w.Charge()), 5);
		if (w.building > w.Charge()) player.SetPsprite(invoker.Psp(), w.FindState("Shoot"));
	}
	// After a shot. Fire rate unlocked: let go of the trigger and the gun is ready at once, so it shoots as fast as he pulls, and a pump gun as soon
	// as it is pumped. Held down, or with the rate left to Doom, it waits its tics out.
	action void A_Rest()
	{
		let w = invoker; let p = PlayerPawn(self);
		A_Tend();
		if (w.ownOn) { w.OwnTook(p, w.OwnAsk(p, ++w.ownStep)); A_OwnThrow(); }
		if (w.burstLeft > 0)                                 // the next one of a burst
		{
			if (++w.burstWait < w.kGap[w.shotOf - 1]) return;
			if (w.CanShoot() && w.Enough(w.shotOf)) { player.SetPsprite(invoker.Psp(), w.FindState("Shoot")); return; }
			w.burstLeft = 0; w.restMore = 0;
			return;
		}
		int quick = w.fPace + (w.shotOf > 0 ? w.kTics[w.shotOf - 1] : 0);      // (a second kind of shot may be quicker than the gun's own: the mod's machine pistol, held sideways. Ashes' find)
		if (quick < 0 && ++w.restN >= max(1, w.restTics + quick)) { let on = w.FindState("Rested"); if (on) { player.SetPsprite(invoker.Psp(), on); return; } }      // a barrel that shoots faster
		if (w.shotOf > 0 && w.kTics[w.shotOf - 1] > 0) return;                        // a slow kind is waited out, whatever the fire rate says
		bool slow = w.chargeTics > 0 || (w.chambers > 0 && w.works != BREAKS);       // a launcher or a gun that builds up: Doom holds these back too, and he wants them let go
		if (++w.sinceShot < 2 || (w.modes != SINGLE && !slow) || !WOSF_At.Opt(p, "rate", 0) || (w.Direct() && (w.works == PUMP || w.works == BREAKS))) return;
		if (player.cmd.buttons & invoker.Fires()) return;
		player.refire = 0;
		player.SetPsprite(invoker.Psp(), w.FindState("Ready"));
	}
	// UP AND DOWN ARE THE GUN'S OWN. The engine tips a gun that is on its way about a place of its own, and a part that is turned (barrels, a drum) is tipped
	// the wrong way with it: it stood off the gun. So the engine is told it is up, and the gun tips itself (Placed), all of it about one place.
	void StayUp(PlayerPawn p) { let g = p && p.player ? p.player.FindPSprite(Psp()) : null; if (g) { g.y = WEAPONTOP; g.oldy = WEAPONTOP; } }
	// what the other hand has of this gun goes back into the pocket, and the hand is free (docs/LEARNED_IN_HIS_HANDS.md 46)
	void HandBack()                                              // the magazine or the shells in the other hand; and of two bound together, both
	{
		if (phase != CARRY) return;
		GiveBack(clock); if (bound) { GiveBack(half); half = 0; }
		clock = 0; phase = magIn || loading == SHELLS || works == BREAKS ? IDLE : EMPTY;
	}
	void LetAllGo(PlayerPawn p)
	{
		if (phase == CARRY) HandBack();
		else if (phase == OUTHAND || phase == INSERT) { magOut = 0; phase = magIn ? IDLE : EMPTY; clock = 0; }
		has = false; gripHas = false; racking = false; lend = 0; ghost = 0; ghosting = false; uHand = 0; uHeld = false;
		if (!p || !p.player) return;
		let fh = WOSF_FreeHand(p.player.OffhandWeapon);
		if (fh && fh.gun == self) fh.Show(p, 0, null);
	}
	action void A_Up()
	{
		let p = PlayerPawn(self); let w = invoker;
		w.going = false;
		if (!w.begun) { w.begun = true; w.Match(p); w.burstLeft = 0; w.altAsk = 0; w.low = 1; w.safeOff = 6; w.wasOff = true; w.wasRel = true; w.has = false; }
		w.StayUp(p);
		A_Tend();
		w.low = WOSF_At.Opt(p, "switch", 0) ? 0 : max(0, w.low - 0.19);
		if (w.low <= 0) A_Raise(200);
	}
	// Put away whole, with the hand that holds it and all that is on it (it sank bare, its hand and magazine gone from the first tic). All of it goes
	// in the tic that ends it: A_Lower brings the next gun up from inside that call, so this is the last chance.
	action void A_Down()
	{
		let p = PlayerPawn(self); let w = invoker;
		if (!p || !p.player) { A_Lower(200); return; }         // (nobody holds it: what follows asks for his hands, and a null there ends the game. Brutal Wolfenstein's lane)
		if (!w.going)                                           // the first tic of it: nobody has anything of it any more, nor it of the other one
		{
			w.going = true; let o = p ? w.Other(p) : null; bool held = w.Lent() > 0;
			w.LetAllGo(p); w.hang = 0; w.hangWas = 0;
			if (o) { o.LetAllGo(p); if (held && (p.player.cmd.buttons & o.Fires())) o.spentPull = true; }
		}
		w.lowWas = w.low;
		w.low = min(1, w.low + 0.19);
		bool last = w.low >= 1 || WOSF_At.Opt(p, "switch", 0) || !p || !p.player || (p.player.cheats & CF_INSTANTWEAPSWITCH);
		if (!last) { w.StayUp(p); return; }
		w.PutAway(p);
		A_Lower(200);
	}
	// alt fire: lets a bolt or slide that stayed open run home on a new magazine, or else turns the selector
	action void A_Selector()
	{
		let p = PlayerPawn(self);
		if (invoker.locked && invoker.magIn && invoker.rounds > 0 && invoker.phase == IDLE)
		{
			invoker.locked = false; invoker.Feed1();
			invoker.Say(p, "close"); WOSF_At.Buzz(p, invoker.side, 0.6, 2);
			return;
		}
		if (invoker.Twin2())                                 // one barrel
		{
			if (invoker.opened || invoker.phase != IDLE || invoker.rack > 0) return;
			invoker.oneOnly = true;
			player.SetPsprite(invoker.Psp(), invoker.FindState("Shoot"));
			return;
		}
		if (invoker.Remote()) { let air = WOSF_Game(EventHandler.Find("WOSF_Game")); if (air && air.AllOff(invoker)) { invoker.Say(p, "select", 0.8); WOSF_At.Buzz(p, invoker.side, 0.6, 3); return; } }      // what it stuck to the walls goes off
		if (A_Zoom()) return;                               // the eye at a scope: alt fire is its zoom
		if (A_Launch()) return;                             // the barrel that was put under it
		int a = invoker.AltKind();
		if (a > 0)                                           // alt fire is a shot of its own
		{
			if (invoker.altLock && !invoker.kAuto[a - 1]) return;      // one a pull
			invoker.altLock = true; invoker.altAsk = a;
			player.SetPsprite(invoker.Psp(), invoker.FindState("Shoot"));
			return;
		}
		int s = invoker.sel;                                 // (alt fire opens a gun that breaks: Hinge)
		do { s = (s + 1) % (2 + invoker.kindN); } while (!invoker.SelGood(s));
		if (s == invoker.sel) return;                        // there is nothing to switch
		invoker.SetSel(s);
		invoker.Say(p, "select", 0.8);
		WOSF_At.Buzz(p, invoker.side, 0.25 + 0.15 * s, 1 + s);
		if (invoker.kindN > 0) p.A_Print(s >= 2 ? invoker.kName[s - 2] : invoker.mixed ? "Its own shells" : s == 1 || invoker.modes == SINGLE ? "Single" : "Automatic");
	}
	// THE OTHER HAND'S GUN, as BD22 VR Reloaded has it (rsq/dual.zs, RSQ_Dual; his words, 2026-12-23 09:01: "when i switch mainhand weapon, my offhand weapon goes away. i
	// hate that"). What is in the other hand is its own: it stays when the main gun is changed. The Dual button (+user3) puts this gun's second one there, or empties the hand.
	bool CanTwo(PlayerPawn p) { return WOSF_At.Opt(p, "dual_" .. grip, 1) != 0; }       // its own switch, on the Dual Wield page. The button itself: extras.zs, Dual
	action void A_Tend()
	{
		invoker.Tend(PlayerPawn(self));
		for (int i = L_GLASS + invoker.side * 30; i <= L_HEAT + invoker.side * 30; i++)                 // the lit layers add their light to what is behind them
		{
			A_OverlayFlags(i, PSPF_RENDERSTYLE | PSPF_FORCESTYLE, true);
			A_OverlayRenderStyle(i, STYLE_Add);
		}
		if (invoker.signOn) for (int c = 0; c < 3; c++) for (int k = 0; k < invoker.SIGNPARTS; k++) { int i = invoker.L_SIGN + c * 10 + k + invoker.side * 30; A_OverlayFlags(i, PSPF_RENDERSTYLE | PSPF_FORCESTYLE | PSPF_FORCEALPHA, true); A_OverlayRenderStyle(i, STYLE_Add); A_OverlayAlpha(i, min(1.0, invoker.signTone[c] * (k == 8 && invoker.signLook % 10 != 6 ? invoker.signDim : 1))); }
		if (invoker.fLens && !invoker.fScope) { A_OverlayFlags(L_LENS + invoker.side * 30, PSPF_RENDERSTYLE | PSPF_FORCESTYLE, true); A_OverlayRenderStyle(L_LENS + invoker.side * 30, STYLE_Add); }
		if (invoker.hasHeat) { A_OverlayFlags(L_HEAT + invoker.side * 30, PSPF_FORCEALPHA, true); A_OverlayAlpha(L_HEAT + invoker.side * 30, invoker.heat); }
	}
	int restAfter, restTill; bool owesRest;
	action void A_GunReady()
	{
		// A SWITCH THAT WAS CALLED OFF HALF WAY: the engine puts the gun straight back to ready, and it hung out of sight for good (rig, 12-24: grabbing with both hands)
		if (invoker.low > 0) { invoker.going = false; invoker.lowWas = invoker.low; invoker.low = max(0, invoker.low - 0.19); }
		// this hand is busy with the other gun, or its trigger is about to take hold of something there: then it is not a shot
		let p = PlayerPawn(self); let s = invoker.Other(p);
		invoker.OwnOver(p);
		// let go of: the original waits a moment here (Doom's plasma rifle 20 tics). It was missed, and tapping it was faster than in 1993
		if (invoker.owesRest) { invoker.owesRest = false; invoker.restTill = invoker.restAfter > 0 && !WOSF_At.Opt(p, "rate", 0) ? level.maptime + invoker.restAfter : 0; }
		bool rests = level.maptime < invoker.restTill && invoker.restTill - level.maptime <= invoker.restAfter;
		A_WeaponReady(rests || invoker.spentPull || (s && s.Takes(p)) ? WRF_NOFIRE : WRF_ALLOWRELOAD);
		A_Tend();
	}

	// ---- what is drawn: one layer a part. On from the first tic it is raised, gone with the gun
	void Layer(PlayerPawn p, int id, StateLabel st, bool on, int frame = -1, Actor by = null)
	{
		if (!by) by = self;
		id += side * 30;                                        // the off hand's gun has layers of its own
		let ps = p.player.FindPSprite(id);
		if (!on) { if (ps) p.player.SetPsprite(id, null); return; }
		if (!ps || ps.Caller != by || !ps.CurState)
		{
			ps = p.player.GetPSprite(id);
			if (!ps) return;
			ps.Caller = by;
			ps.SetState(by.FindState(st));
			ps = p.player.FindPSprite(id);
			if (!ps) return;
			ps.bAddWeapon = false; ps.bAddBob = true;
		}
		let g = p.player.FindPSprite(Psp());              // raised and lowered with the gun
		ps.x = g ? g.x : 0; ps.y = g ? g.y : WEAPONTOP;
		ps.oldx = g ? g.oldx : 0; ps.oldy = g ? g.oldy : WEAPONTOP;
		if (frame >= 0) ps.Frame = frame;
	}
	void Wear(PlayerPawn p, int id, String hand, int frame)
	{
		id += side * 30;
		let ps = p.player.FindPSprite(id);
		if (!ps || ps.Caller != self) return;
		Name n = code .. hand;
		ps.Sprite = GetSpriteIndex(n); ps.Frame = frame;
	}
	int lentAt;                                              // level.maptime + 1 another mod last drew this fist's hand itself (RSQ Avatar's gestures)
	void Layers(PlayerPawn p, int look)
	{
		if (bareFist && lentAt > 0 && level.maptime + 1 - lentAt >= 0 && level.maptime + 1 - lentAt <= 1)
		{
			offLook = look; NoLayers(p);
			let ps = p.player.FindPSprite(Psp());
			if (ps) ps.Sprite = GetSpriteIndex("TNT1");
			return;
		}
		bool sq = p.player.cmd.buttons & Fires();
		offLook = look;
		int suit = WOSF_At.Suit(p), blue = WOSF_At.SuitFrame(p, suit);
		// the gloves are the one hand and move from grip to grip (WOSF_Hand); the avatar's own gauntlets are models of this gun's
		let right = side || bareFist ? null : WOSF_Hand.Of(p, "WOSF_HandRight"), left = side ? null : WOSF_Hand.Of(p, "WOSF_HandLeft");
		let to = lend > 0 ? Other(p) : null;
		if (right)
		{
			if (to)                                                 // it has something of the other gun's, and this one hangs from its finger
			{
				if (lend == 3) right.Hold(suit, "pinch", 0, true, 4); else right.Hold(suit, to.InHand() .. "_lend");
				right.Bring(lend == 1 ? to.Held() .. (suit ? "_helds.iqm" : "_held.iqm") : "None", to.HeldSkin());
			}
			else
			{
				// the trigger finger is on the trigger when there is something to shoot, and lies along the gun when there is not, or when nothing has happened for a while; the thumb lets the magazine go
				int f = sq && hasPull ? F_BACK : !magIn && letGo > 0 || phase == DROP ? F_PRESS : (phase != IDLE || racking || opened || ghost > 0 || (!Direct() && !chamber && works != BREAKS) || (works == BREAKS && !Direct() && rounds == 0)) ? F_STRAIGHT
					: upright ? F_STRAIGHT : quiet > 400 ? (quiet % 260 < 16 ? F_LOOSE : F_STRAIGHT) : F_HELD;
				right.Hold(suit, grip, f, true, f == F_BACK || right.at == F_BACK ? 2 : f == F_PRESS ? 3 : 6);
				right.Bring('None', "");
			}
			Layer(p, L_HAND, "Show", true, -1, right);
		}
		else { Layer(p, L_HAND, "PartHand", true, sq ? 1 : 0); Wear(p, L_HAND, suit ? "U" : "Y", (sq ? 1 : 0) + blue); }     // (Y: a second gun's glove is a model of that gun's, because the engine draws it in the off hand only for the weapon itself)
		bool slides = works == PUMP && loading == SHELLS;       // a pump gun's is the shell on its way in
		int see = counts > 0 ? Shown() : 0;
		Layer(p, L_MAG, "PartMag", hasMag && !(fInstead && loading == MAGAZINE) && (counts > 0 ? see > 0 : slides ? slideIn > 0 : works == BREAKS ? rounds > 0 || spent : magIn), counts > 0 ? clamp(counts - see, 0, counts - 1) : stack > 0 ? (laps ? stack : InStack()) : -1);
		Layer(p, L_BOLT, "PartBolt", hasBolt);
		Layer(p, L_RACK, "PartRack", hasRack, hasSafe ? (low > 0 || safeOff > 0 ? 1 : 0) : -1);
		if (safeOff > 0 && low <= 0 && --safeOff == 0) Say(p, "safe", 0.6);
		// the hammer: back once the slide has been, down on an empty chamber. The stop: up when the slide stays back. The button: in while the magazine is being let go
		if (hasLever) Layer(p, L_LEVER, "PartLever", true, (chamber || locked || rack > 1 || bolt > 0.5 || (Direct() && Any()) ? 0 : 1) + (locked ? 2 : 0) + (!Direct() && !magIn && letGo > 0 ? 4 : 0));
		letGo = magIn ? 7 : max(0, letGo - 1);
		if (side)                                               // a second gun's hand is a model of its own: with something of the first gun's, another one of them
		{
			Layer(p, 2321, "PartLent", to && lend == 1);
			let ps = p.player.FindPSprite(2321 + 30);
			if (to && lend == 1 && ps && ps.Caller == self) { Name n = to.HandCode() .. "J"; ps.Sprite = GetSpriteIndex(n); ps.Frame = to.stack > 0 ? to.Gone(to.clock) : 0; }
			let ph = p.player.FindPSprite(L_HAND + 30);
			if (to && !bareFist && ph && ph.Caller == self) { Name n = to.HandCode() .. (suit ? "W" : "X"); ph.Sprite = GetSpriteIndex(n); ph.Frame = suit ? WOSF_At.SuitFrame(p, suit) : 0; }
		}
		Layer(p, L_TRIG, "PartTrigger", hasTrig, sq && lend == 0 ? 1 : 0);
		Layer(p, L_SEL, "PartSelector", hasSel, full ? 1 : 0);
		if (left)
		{
			bool was = p.player.FindPSprite(L_OFF) != null;
			bool on = look >= 3 && look <= 6;
			if (look == 6) left.Hold(suit, grip .. "_auto", clamp(ghost - 1, 0, autoLong - 1), was, 1);
			else if (on) left.Hold(suit, grip .. (look == 3 ? "_mag" : look == 5 ? "_slide" : look == 4 && fHands > 0 ? "_off" .. fHands : "_off"), 0, was);
			if (on) left.Bring(look == 6 && autoTo > autoFrom && !gDone && (ghost - 1 >= autoFrom && ghost - 1 < autoTo) ? Held() .. (suit ? "_heldsl.iqm" : "_heldl.iqm") : "None", HeldSkin());
			Layer(p, L_OFF, "Show", on, -1, left);
		}
		else if (side) Layer(p, L_OFF, "PartOff", false);
		else { Layer(p, L_OFF, "PartOff", look >= 3, look == 3 ? 1 : 0); if (look >= 3) Wear(p, L_OFF, look == 5 ? "N" : "V", (look == 3 ? 1 : 0) + blue); }
		if (suit && bareFist) { let ps = p.player.FindPSprite(Psp()); if (ps) { if (hasSuited) ps.Frame = 1; else ps.Sprite = GetSpriteIndex("TNT1"); } }      // the knuckles are a glove's size
		Layer(p, L_GLASS, "PartGlass", hasGlass);
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		Layer(p, L_FLASH, "PartFlash", flash > 0 && fQuiet < 0.4 && boom != 6 && !(air && air.fx), flashTurn);      // (fx.zs has its own, and this one would cut a square out of it)
		Layer(p, L_HEAT, "PartHeat", hasHeat && heat > 0.01 && (heatOnPart ? fHot && suit : !(suit && bareFist) || hasSuited), hasSuited && !heatOnPart ? (suit ? 1 : 0) : -1);
		if (heatOnPart && fHot) OfPart(p, L_HEAT, hotAt, 11);
		if (fMarks > 0 || p.player.FindPSprite(L_GORE + side * 30))
		{
			Layer(p, L_GORE, "PartTube", fMarks > 0 && gore > 0 && suit);
			if (fMarks > 0) OfPart(p, L_GORE, marksAt, 12 + clamp(gore - 1 + (goreAge > WET ? fMarks / 2 : 0), 0, fMarks - 1));
		}
		Layer(p, L_SPIN, "PartSpin", hasSpin && !drumOut, SpinFrame());
		if (marks > 0) Layer(p, L_TUBE, "PartTube", gore > 0 && (!suit || hasSuited), clamp(gore - 1 + (goreAge > WET ? marks / 2 : 0), 0, marks - 1) + (suit ? 8 : 0));      // what stays on the knuckles
		else if (tubes > 0 && tubeBy) Layer(p, L_TUBE, "PartTube", Direct() || magIn, tubes - Share());
		else if (tubes > 0) Layer(p, L_TUBE, "PartTube", true, clamp(tubes - (Direct() ? min(tubes, Endless() ? tubes : Spare()) : loading == MAGAZINE ? (tubes > 1 ? rounds : 0) + chamber : rounds), 0, tubes));       // what is in the tube, seen through its windows
		if (limbCm > 0) { Layer(p, L_LIMB, "PartSign", true); let ps = p.player.FindPSprite(L_LIMB + side * 30); if (ps && ps.Caller == self) { Name n = code .. "7"; ps.Sprite = GetSpriteIndex(n); ps.Frame = clamp(int(rack / max(0.1, rackCm) * 4 + 0.5), 0, 4); } }
		SwayTick(p); SwayLayers(p, true);                        // what hangs on it (sways.zs)
		ShowLayers(p, true);                                     // what is left, on parts of its own (shows.zs)
		if (Hidden()) { let ps = p.player.FindPSprite(Psp()); if (ps) ps.Sprite = GetSpriteIndex("TNT1"); }        // it is on its way somewhere, or there is none left (others.zs)
		if (hasHull) Layer(p, L_HULL, "PartHull", spent && !tossing);                                                                            // the empty in the chamber: the bolt has it by the rim, and it goes with the bolt
		PartLayers(p);
		Signs(p);
	}
	int InStack() { return Gone(Direct() ? min(clipSize, Endless() ? clipSize : Spare()) : rounds); }
	int Gone(int n) { return stack - clamp((n * stack + clipSize - 1) / max(1, clipSize), 0, stack); }      // the picture of a magazine with n in it
	int Share() { int n = Direct() ? min(clipSize, Endless() ? clipSize : Spare()) : rounds; return clamp((n * tubes + clipSize - 1) / max(1, clipSize), 0, tubes); }
	void NoLayers(PlayerPawn p) { for (int i = L_HAND; i <= L_LEVER; i++) if (i != 2321 || side) p.player.SetPsprite(i + side * 30, null); if (signOn) for (int k = 0; k < 30; k++) p.player.SetPsprite(L_SIGN + k + side * 30, null); p.player.SetPsprite(L_SIGNBOX + side * 30, null); p.player.SetPsprite(L_GORE + side * 30, null); for (int i = 0; i < MOSTSWAYS; i++) p.player.SetPsprite(L_SWAY + i + side * 30, null); for (int i = 0; i < shows; i++) p.player.SetPsprite(L_SHOW + i + side * 30, null); signOn = false; }
	virtual void PutAway(PlayerPawn p)
	{
		NoLayers(p); NoParts(p); OwnOver(p); OwnAway(); UnderDrop(p);
		HandBack();
		ghost = 0; ghosting = false; gDone = false; pullOwed = false; pushOwed = false; has = false; lend = 0; hang = 0; hangWas = 0; leftOpen = 0; palmLeft = 0; letLeft = 0; going = false; mate = null; spentPull = false;
		tossing = 0; toss = 0; tossWas = 0; snap = 0; wasOn = false; twirl = 0; twirlWas = 0; fumes = 0; lamp = 0; byPalm = false; tracked = false;
		WorkOff();
		loadWait = 0; pitN = 0; oneOnly = false; racking = false; rack = strung ? rackCm : 0; magOut = 0; building = 0; heat = 0; turnBy = 0; cycle = 0; opened = false; spent = spent && !classic;
		phase = magIn ? IDLE : EMPTY; clock = 0; begun = false;
	}

	// ---- AMMO, SHOWN ON THE GUN (forge2/ammo.py puts the figures into a pack, and says by a service where each gun has them; without it there is nothing here).
	// The big arc: beside the gun, on the free hand's side: a mark a round in an arc, the number loaded, what is left over and what it is. It breathes: green, down through
	// yellow and orange to a red that pants (his words, 05:18), or from whatever colour he picks in the menu. Every figure is there in pure red, green and blue light, laid over each other: how strong
	// each is makes the shade. A reload counts up, an empty one says RELOAD in turns with 0, and when it is low it stutters.
	const L_SIGN = 2370; const SIGNPARTS = 9;                       // the arc, three figures, three small ones, the word, RELOAD
	bool signAsked, signOn; Vector3 signAt; double signBig; int signMarks, signWord, signShown, signFrom; double signX[9], signY[9], signTone[3], signTear[3], signShare, signBreath; int signTorn, signNone;
	// WHICH LOOK (forge2/ammo_looks.py): 0 a box over the gun, 1 let into its metal, 2 a screen, 3 a counter in its side, 4 a bar of light, 5 the end of a line, 6 the big arc.
	// 10 more: the same with something on top of the gun. Only the figures are moved about; the rest is made where it stands.
	const L_SIGNBOX = 2339;                                          // the metal of it: below the lights, so that it is drawn before them
	int signKey, signLook, signMine, signSpr[55], signDig, signAge, signPhase; bool signRide, signSmall, signPad, signFrame; Vector3 signA, signB; double signBX, signBY, signSX, signSY, signDim, signSize[3];
	bool SignLoad(PlayerPawn p, Service sv, int key)
	{
		String s = key % 10 == 6 ? "" : sv.GetString("look", "", key, 0, self);
		if (s == "" && key >= 10) { key -= 10; s = key == 6 ? "" : sv.GetString("look", "", key, 0, self); }
		if (s.Left(1) == "@") { key = s.Mid(1).ToInt(); s = sv.GetString("look", "", key, 0, self); }
		signLook = key;
		Array<String> w;
		if (key % 10 == 6)
		{
			s = sv.GetString("spot", "", 0, 0, self); s.Split(w, " ");
			if (w.Size() < 6) return false;
			signAt = (w[0].ToDouble(), w[1].ToDouble(), w[2].ToDouble()); for (int i = 0; i < 3; i++) signSize[i] = w[3].ToDouble();
			signA = (0.042, -0.999, 0); signB = (0.295, 0.012, 0.955); signBX = -1.6; signBY = 0; signSX = 1.75; signSY = 0.95; signDig = 3; signRide = false; signSmall = true; signPad = false;
		}
		else
		{
			s.Split(w, " ");
			if (w.Size() < 20) return false;
			signAt = (w[0].ToDouble(), w[1].ToDouble(), w[2].ToDouble()); signA = (w[3].ToDouble(), w[4].ToDouble(), w[5].ToDouble()); signB = (w[6].ToDouble(), w[7].ToDouble(), w[8].ToDouble());
			for (int i = 0; i < 3; i++) signSize[i] = w[9 + i].ToDouble();
			signBX = w[12].ToDouble(); signBY = w[13].ToDouble(); signSX = w[14].ToDouble(); signSY = w[15].ToDouble();
			signDig = w[16].ToInt(); signRide = w[17].ToInt() > 0; signSmall = w[18].ToInt() > 0; signPad = w[19].ToInt() > 0;
		}
		Array<String> n; s = sv.GetString("names", "", key % 10); s.Split(n, " ");
		signNone = GetSpriteIndex("TNT1");
		for (int i = 0; i < 55; i++) { Name nm = i < n.Size() ? n[i] : "TNT1"; signSpr[i] = GetSpriteIndex(nm); }
		signFrame = n.Size() > 36 && n[36] != "TNT1";
		return true;
	}
	void SignSet(PlayerPawn p, int k, bool on, int kind, int skin, int frame, double x, double y)
	{
		signX[k] = x; signY[k] = y;
		for (int c = 0; c < 3; c++)
		{
			bool lit = on && signTone[c] > 0.03;
			Layer(p, L_SIGN + c * 10 + k, "PartSign", lit);
			if (!lit) continue;
			let ps = p.player.FindPSprite(L_SIGN + c * 10 + k + side * 30);
			if (!ps || ps.Caller != self) continue;
			// torn: the same figure cut in bands that have slid sideways, red, green and blue each in their own way
			int cut = signTorn > 0 && kind == 3 ? 37 + ((signTorn + c) & 1) * 9 + skin + c : -1;
			ps.Sprite = cut >= 0 && signSpr[cut] != signNone ? signSpr[cut] : signSpr[kind + skin + c]; ps.Frame = frame;
		}
	}
	// red, green and blue for how much of it is left, 0 to 1. From: the player's own color, by the picker (as RSQ Laser Sight's)
	static Vector3 SignColour(double s, int rgb, bool warns)
	{
		static const double AT[] = { 0.72, 0.46, 0.26, 0.10 };
		static const double DOWN[] = { 0, 0, 0,  1.00, 0.86, 0.08,  1.00, 0.42, 0.04,  1.00, 0.07, 0.05 };       // yellow, orange, red
		Vector3 c = (((rgb >> 16) & 255) / 255.0, ((rgb >> 8) & 255) / 255.0, (rgb & 255) / 255.0);
		if (!warns || s >= AT[0]) return c;
		for (int i = 1; i < 4; i++)
		{
			Vector3 to = (DOWN[i * 3], DOWN[i * 3 + 1], DOWN[i * 3 + 2]);
			if (s >= AT[i]) { double k = (s - AT[i]) / (AT[i - 1] - AT[i]); return c * k + to * (1 - k); }
			c = to;
		}
		return c;
	}
	void SignsOff(PlayerPawn p) { for (int k = 0; k < 30; k++) if (k % 10 < SIGNPARTS) Layer(p, L_SIGN + k, "PartSign", false); signOn = false; }
	void Signs(PlayerPawn p)
	{
		Name sn = "WOSF_SignSpots"; class<Service> sc = sn;          // (by name: a set forge2/ammo.py has not been over has no such class)
		let sv = sc ? Service.Find(sc) : null;
		if (!sv) return;
		if (!signAsked)
		{
			signAsked = true; signKey = -2; signMine = sv.GetString("mine", "", 0, 0, self).ToInt();
			Array<String> w; String s = sv.GetString("spot", "", 0, 0, self); s.Split(w, " ");
			if (w.Size() >= 6) { signMarks = w[4].ToInt(); signWord = w[5].ToInt(); } else signMarks = 0;
		}
		if (signMarks <= 0) return;
		int want = WOSF_At.Opt(p, "ammo_show", 1); if (want == 2) want = 1;      // 2 was the Small Box: out on the owner's word (2026-12-24 10:59), a solid tile in VR
		int key = want <= 0 ? -1 : want == 1 ? signMine : clamp(want - 2, 0, 6);
		if (key >= 0 && fitted[1] != 'None') key += 10;
		if (key != signKey) { SignsOff(p); Layer(p, L_SIGNBOX, "PartSignBox", false); signKey = key; if (key < 0 || !SignLoad(p, sv, key)) { signKey = key; signLook = -1; } }
		if (signLook < 0) return;
		int look = signLook % 10, late = signLook >= 10 ? 10 : 0;
		bool air = look == 0 || look >= 5;                       // it hangs in the air: it goes when the eye is behind the sights, and it has no metal
		Layer(p, L_SIGNBOX, "PartSignBox", signFrame);
		if (signFrame) { let ps = p.player.FindPSprite(L_SIGNBOX + side * 30); if (ps && ps.Caller == self) { ps.Sprite = signSpr[36]; ps.Frame = 0; } }
		bool on = feed && !sighting && (!air || (low <= 0.01 && twirl == 0 && !tossing));
		if (on && air && (sightAt.x != 0 || sightAt.z != 0) && WOSF_At.Good(p, side))             // an eye behind the sights sees the sights
		{
			Vector3 eye = InMe(p, (p.pos.xy, Brow(p))), se = Eye();
			if (eye.x < se.x && abs(eye.y - se.y) < 5 && abs(eye.z - se.z) < 6) on = false;
		}
		if (!on) { if (signOn) SignsOff(p); return; }
		int cost = Unit() > 1 ? 1 : max(1, perShot), n, top, spare = -1;
		if (Direct()) { let a = Ammo(p.FindInventory(feed)); n = Spare() / (cost > 2 ? cost : 1); top = max(1, (a ? a.MaxAmount / Unit() : 1) / (cost > 2 ? cost : 1)); }
		else { n = rounds + (works != BREAKS && chamber ? 1 : 0); top = max(1, clipSize + (works == PUMP ? 1 : 0)); spare = Spare(); }
		if (Endless()) { n = max(n, 1); if (Direct()) n = top; }
		// a reload counts up, and the line comes out again
		if (!signOn || (phase != signPhase && phase == DROP)) signAge = 0; else signAge++;
		signPhase = phase;
		if (!signOn || n <= signShown) { signShown = n; signFrom = n; }
		else { if (signFrom > signShown) signFrom = signShown; signShown = min(n, signShown + max(1, (n - signFrom) / 18)); }
		int show = min(signDig > 2 ? 999 : 99, signShown);
		double share = clamp(double(signShown) / top, 0, 1);
		bool low4 = signShown * 4 <= top || (signShown <= 3 && top > 6);       // a quarter (RSQ Gun Cards), or three shots left (RSQ Laser Sight, his word 12-15)
		int bars = clamp(int(share * 20 + 0.95), 0, 20);
		if (low4) share = min(share, 0.10);
		signShare = signOn ? signShare + (share - signShare) * 0.06 : share;      // from one shade to the next slowly
		signOn = true;
		bool alive = WOSF_At.Opt(p, "ammo_breathe", 1), warns = WOSF_At.Opt(p, "ammo_warn", 1);
		double hurry = warns ? signShare : 1;
		signBreath += 360.0 / (20 + 50 * hurry); if (signBreath >= 360) signBreath -= 360;      // a breath every two seconds, as Gun Cards' (Cards Alive); a little over half a second when it is dry
		double wave = alive ? sin(signBreath) : 0;
		Vector3 tint = SignColour(signShare + 0.05 * wave, WOSF_At.Opt(p, "ammo_color", 0x1AFF48), warns);
		double air2 = alive ? 0.84 + (0.16 + 0.10 * (1 - hurry)) * wave : 1;
		signTone[0] = tint.x * air2; signTone[1] = tint.y * air2; signTone[2] = tint.z * air2;
		signDim = signAge < 30 ? 1 : max(0, 1 - (signAge - 30) / 15.0);
		// LOW: it glitches as the small card of RSQ Gun Cards does (his words, 2026-12-23 09:01). On a beat its bands slide sideways and turn red, now and then white, a new
		// tear every other tic, with pauses between. It rests while a reload counts up
		signTorn = 0; signTear[0] = signTear[1] = signTear[2] = 0;
		if (low4 && warns && signShown >= n)
		{
			int beat = level.maptime / 2 + side * 17, any1 = (beat * 7919 + (beat >> 3) * 104729) & 0x7fff;
			if ((beat / 9 + beat / 23) % 3 != 0 && any1 % 5 != 0)
			{
				signTorn = 1 + any1 % 4;
				for (int c = 0; c < 3; c++) signTear[c] = (((any1 >> (c * 3)) & 7) - 3.5) * 0.055;
				double hot = 0.75 + (any1 % 11) * 0.03;
				if (any1 % 7 == 0) { signTone[0] = signTone[1] = signTone[2] = hot; }
				else { signTone[0] = hot; signTone[1] = 0.10 * (any1 % 3); signTone[2] = 0.12 * (any1 % 4); }
			}
		}
		if (low4 && warns && (level.maptime * 7 + side * 11) % 41 < 6) signDim = frandom[Sign](0.4, 1);                  // it crackles back when there is little left
		int font = clamp(WOSF_At.Opt(p, "ammo_font", 0), 0, 2), skin = font * 3; signBig = signSize[font];
		static const double BIG[] = { 2.10, 2.25, 3.10 }; static const double SMALL[] = { 0.95, 1.00, 1.25 }; static const double STEP[] = { 1.07, 1.16, 0.64 };
		static const double WIDE[] = { 3.30, 3.30, 3.30, 3.30, 3.30, 3.30, 3.30, 3.30, 3.30, 3.30, 3.30, 3.30, 2.77, 3.21, 3.30, 2.23, 2.83, 2.45 };       // how wide each word is (forge2/ammo.py, wide)
		bool turned = (side == 1) != WOSF_At.LeftHanded(p);       // drawn as a mirror image: the figures are the ones made the other way round, in the other order
		int flip = turned ? 10 : 0; double way = turned ? -1 : 1;
		bool empty = n == 0 && spare > 0 && (level.maptime / (look == 6 ? 52 : 12)) % 2 == 0;      // the arc says RELOAD in turns with 0; the others blink it
		double jig = signTorn == 3 ? 0.30 : signTorn == 4 ? -0.22 : 0;
		if (look == 4) { SignSet(p, 7, true, 30, 0, bars, 0, 0); return; }
		bool begun2 = !(look == 5 || late) || signAge > 6;        // the figures come on when the line has got there
		if (look == 6) SignSet(p, 0, true, 0, 0, clamp((signShown * signMarks + top - 1) / top, 0, signMarks), -2.45, 0);
		else if (look != 1 && look != 3) SignSet(p, 0, begun2, 0, 0, late, 0, 0);
		int d = show > 99 ? 3 : show > 9 || signPad ? 2 : 1, q = show; double w = BIG[font] * STEP[font], bx = signBX;
		for (int i = 0; i < 3; i++) { bool there = i < d && !empty && begun2; SignSet(p, 1 + i, there, 3, skin, q % 10 + flip, bx + way * ((d - 1) * 0.5 - i) * w + (i == 1 ? -jig : jig), signBY); q /= 10; }
		double by = look == 6 && d == 3 ? 2.95 : signSX;       // three figures want more room
		q = clamp(spare, 0, 999); int e = q > 99 ? 3 : q > 9 ? 2 : 1; w = SMALL[font] * STEP[font];
		for (int i = 0; i < 3; i++) { SignSet(p, 4 + i, signSmall && begun2 && i < e && spare >= 0, 12, skin, q % 10 + flip, by + e * w * 0.5 + way * ((e - 1) * 0.5 - i) * w, signSY); q /= 10; }
		if (look == 6)
		{
			SignSet(p, 7, true, 21, skin, signWord + flip, by + WIDE[font * 6 + signWord] * 0.5, spare >= 0 ? -0.45 : 0.1);
			SignSet(p, 8, empty, 21, skin, 4 + flip, -1.6 + jig, 0);
			return;
		}
		SignSet(p, 7, look == 2 && signSpr[30] != signSpr[21], 30, 0, bars, 0, 0);
		SignSet(p, 8, (look == 5 || late) && signDim > 0.02, 33, 0, late + min(7, signAge), 0, 0);
	}

	// THE ENGINE ASKS EACH FRAME. Its space: x to the left as this model is drawn (Scale -1), y up, z back; cm.
	// QUESTZDOOM 17.3 GETS THE SECOND QUESTION WRONG (hw_weapon.cpp, PreparePlayerSprites3D): it hands ModifyBobPivotLayer3D the pivot's x and y
	// where the layer and the fraction should be, so `layer` is always 0 there. It asks where a layer is and then, at once, what it turns about: so
	// the first answer keeps the layer for the second. Right on an engine that does it right, too.
	ui int asked; ui double askedAt; ui bool askedMain;
	// with a gun in the other hand the engine asks THAT one where the main gun's own hand is (the hand is an actor of its own): it hands the question on
	ui WOSF_Gun MainOf(int layer)
	{
		if (!side || !owner || !owner.player || !((layer >= L_HAND && layer < L_HAND + 30) || (layer >= L_SIGN && layer < L_SIGN + 30))) return null;
		let g = WOSF_Gun(owner.player.ReadyWeapon);
		return g && g != self && !g.side ? g : null;
	}
	ui WOSF_LayerGuest guest; ui bool guestAsked;              // another pack's layers on these hands (extras.zs: RSQ Avatar's arms)
	ui WOSF_LayerGuest AskGuest() { if (!guestAsked) { guestAsked = true; guest = WOSF_LayerGuest.Find(); } return guest; }
	// A BLADE IN BOTH HANDS (others.zs). The engine points what is steadied from the gun hand AT the other one, and on a sword that one is behind, on the handle: so all of it is turned about the fist
	// until its handle lies on the line between the hands, the blade away from the other hand (BD22 VR Reloaded turns its sword's model, MODELDEF DSL2: "the handle points at the off hand").
	// Which way its flat looks the line does not say: it is what it was, carried along (BothHold), and turned with the wrist.
	bool turnedBack; double bTilt; Vector3 holdWay, bU, bV, bW, flatAt; double rollWas;      // holdWay: along the handle, from the gun hand's place to the other's
	const FIST_X = -1.5; const FIST_Z = -4.2;
	Vector3 TurnedWay(Vector3 v)
	{
		if (!turnedBack) return v;
		double y = v dot bV, z = v dot bW, s = sin(bTilt), c = cos(bTilt);
		return (v dot bU, y * c - z * s, y * s + z * c);
	}
	Vector3 TurnedAt(Vector3 v) { Vector3 c = (FIST_X, 0, FIST_Z); return turnedBack ? c + TurnedWay(v - c) : v; }
	// each tic, before the blade is asked where it is. steady: both hands have it
	void BothHold(PlayerPawn p, bool steady)
	{
		if (side || holdWay.Length() < 0.5 || !WOSF_At.Good(p, 0) || !WOSF_At.Good(p, 1)) { turnedBack = false; return; }
		Vector3 at, fw, lf, up;
		[at, fw, lf, up] = WOSF_At.Axes(p, 0);
		double roll = atan2(lf.z, up.z);
		if (!steady)
		{
			turnedBack = false;
			Vector3 c = (FIST_X, 0, FIST_Z), o = WOSF_At.InGun(p, WOSF_At.At(p, 1, c)) - c, y = (0, 1, 0);
			bU = (o dot holdWay) < 0 ? -holdWay : holdWay;            // (he may take it the other way round)
			bV = y - bU * (y dot bU);
			if (bV.Length() > 0.1) bV = bV.Unit(); else bV = (1, 0, 0);
			bW = bU cross bV;
			flatAt = fw * bV.x + lf * bV.y + up * bV.z; rollWas = roll;
			return;
		}
		turnedBack = true;
		double hand = ((fw cross lf) dot up) < 0 ? -1 : 1, by = Actor.deltaangle(rollWas, roll);
		rollWas = roll;
		Vector3 v = flatAt - fw * (flatAt dot fw);
		if (v.Length() < 0.05) v = lf;
		v = v.Unit();
		by = abs(by) < 60 ? by * bU.x * hand : 0;                   // (the line going over the top turns the engine's roll right round: that is no wrist)
		v = v * cos(by) + (fw cross v) * sin(by);
		flatAt = v; bTilt = atan2(v dot up, v dot lf);
	}
	override Vector3, Vector3 ModifyBobLayer3D(Vector3 t, Vector3 r, int layer, double f)
	{
		[t, r] = LaidOne(t, r, layer, f);
		if (behind && !askedMain && (layer < WOSF_LayerGuest.FROM || layer == PSP_OFFHANDWEAPON)) { [t, r] = Lags(t, r, layer, f); return t, r; }      // (a sword has no weight, a gun is not turned back: never both)
		if (!turnedBack || askedMain || (layer >= WOSF_LayerGuest.FROM && layer != PSP_OFFHANDWEAPON)) return t, r;
		// the same turn in this space (x: left, y: up, z: back), its three columns; then what the layer had of its own after it
		Vector3 cx = Told((0, 1, 0)), cy = Told((0, 0, 1)), cz = Told((-1, 0, 0)), d = ModifyBobPivotLayer3D(layer, f) - Seen((FIST_X, 0, FIST_Z)), go = cx * d.x + cy * d.y + cz * d.z - d;
		Vector3 x = Whirl((1, 0, 0), r), y = Whirl((0, 1, 0), r), z = Whirl((0, 0, 1), r);
		x = cx * x.x + cy * x.y + cz * x.z; y = cx * y.x + cy * y.y + cz * y.z; z = cx * z.x + cy * z.y + cz * z.z;
		return t + (go dot x, go dot y, go dot z), Angles(x, y, z);
	}
	ui Vector3 Told(Vector3 v)                                   // a way on the gun, turned, in the engine's space
	{
		double y = v dot bV, z = v dot bW, s = sin(bTilt), c = cos(bTilt);
		return (y * c - z * s, y * s + z * c, -(v dot bU));
	}
	ui Vector3, Vector3 LaidOne(Vector3 t, Vector3 r, int layer, double f)
	{
		let mg = MainOf(layer);
		askedMain = mg != null;
		if (mg) { [t, r] = mg.ModifyBobLayer3D(t, r, layer, f); return t, r; }
		if (layer >= WOSF_LayerGuest.FROM && layer != PSP_OFFHANDWEAPON)                        // not one of this set's: the engine asks the gun in the OTHER hand about every layer that is not the ready gun's
		{
			asked = layer; askedAt = f;
			let gs = AskGuest();
			if (gs && gs.Has(layer)) [t, r] = gs.Place(self, layer, f);
			return t, r;
		}
		if (layer >= L_SIGN && layer < L_SIGN + 60)
		{
			int k = (layer - L_SIGN) % 30, c = k / 10;
			k %= 10;
			[t, r] = Placed(t, r, signRide ? L_RACK : PSP_WEAPON, f);
			Vector3 near = (signA.y * signB.z - signA.z * signB.y, signA.z * signB.x - signA.x * signB.z, signA.x * signB.y - signA.y * signB.x) * (0.012 * (c + 1));       // (one a hair in front of the other, or the second would not be drawn)
			if (signLook % 10 == 6 || (k > 0 && k < 7)) near += signAt + (signA * signX[k] + signB * signY[k]) * signBig;
			near += signA * (signTear[c] * signBig);
			t += Off(near);
			return t, r;
		}
		if (layer == L_LINE + side * 30 || layer == L_LINE + 1 + side * 30) { int k = layer - L_LINE - side * 30; [t, r] = Placed(t, r, PSP_WEAPON, f); t += Off(LinePlace(k)); return t, r; }
		if (layer == L_SIGNBOX + side * 30) { [t, r] = Placed(t, r, signRide ? L_RACK : PSP_WEAPON, f); return t, r; }
		if (layer >= L_TIP + side * 30 && layer < L_TIP + side * 30 + TIPS) { int k = layer - L_TIP - side * 30; [t, r] = Placed(t, r, PSP_WEAPON, f); [t, r] = TipFaced(t, r, k, f); return t, r; }
		if (layer >= L_HAND && layer < WOSF_LayerGuest.FROM) layer -= side * 30;      // (not the gun itself, PSP_OFFHANDWEAPON: taken for a guest, it turned about another place than its parts, and a twirled pistol came parted)
		if (layer == L_UTUBE || layer == L_UROUND) { [t, r] = UnderLay(t, r, layer, f); return t, r; }
		if (layer == L_PART) { asked = PSP_WEAPON; askedAt = f; return Off(partWas + (partAt - partWas) * f), (0, 0, 0); }
		if (layer >= L_SHOW && layer < L_SHOW + shows) { [t, r] = Placed(t, r, shHost[layer - L_SHOW], f); return t, r; }
		if (layer >= L_SWAY && layer < L_SWAY + sways) { int k = layer - L_SWAY; [t, r] = Placed(t, r, swHost[k], f); [t, r] = Swayed(t, r, k, f, ModifyBobPivotLayer3D(layer, f), swPiece[k] >= 0 ? Place(swPiece[k]) : (0, 0, 0)); return t, r; }
		int i = PlaceOf(layer);
		if (i < 0) { [t, r] = Placed(t, r, layer, f); if (layer == L_FLASH) t += Off((fLong, fMouth.y, fMouth.z)); return t, r; }
		[t, r] = Placed(t, r, Host(i), f);                     // where what it is on is, and what that turns about (asked): the engine turns after it moves
		if (partSway[i] >= 0 && partSway[i] < sways && ownSways > 0) { [t, r] = Swayed(t, r, partSway[i], f, ModifyBobPivotLayer3D(layer, f), Place(i)); return t, r; }
		return t + Off(Place(i)), r;
	}
	ui Vector3, Vector3 Placed(Vector3 t, Vector3 r, int layer, double f)
	{
		asked = layer; askedAt = f;
		double k = kickWas + (kick - kickWas) * f, bo = boltWas + (bolt - boltWas) * f, ra = rackWas + (rack - rackWas) * f;
		k *= recoil;
		double lo = lowWas + (low - lowWas) * f; lo *= lo;
		t = (0, -9 * lo, k * kickCm); r = (0, k * kickDeg - 34 * lo, 0);
		if (shake > 0)
		{
			double n = (level.time + f) * 360;                   // an engine running
			t += (sin(n * 0.43), sin(n * 0.31 + 40), sin(n * 0.37 + 90)) * (shake * 0.32);
			r.x += sin(n * 0.29) * shake * 0.5;
		}
		if (layer == L_MAG || (layer == L_OFF && (phase == OUTHAND || phase == INSERT)))
		{
			double o = magWas + (magOut - magWas) * f;
			if (layer == L_MAG && chambers == 0) o += 7 * (slideWas + (slideIn - slideWas) * f);      // shells slide in
			t += (magWay.y * o, magWay.z * o, -magWay.x * o);
		}
		if (works == BREAKS)
		{
			Vector3 about = Pivot();
			if (Tw(f) != 0 && !Mine(layer)) { r.y += Tw(f); about = Pin(trigAt); }
			else if (ra > 0 && (layer == L_RACK || layer == L_MAG || layer == L_OFF || layer == L_SPIN))
			{
				if (swings) { [t, r] = OnCrane(t, r, f, ra, layer, about); return t, r; }
				double s = sin(r.y), c = cos(r.y), so = sin(-ra), co = cos(ra);
				Vector3 d = Pivot() - Seen(hingeAt), q = (0, d.y * c + d.z * s, d.z * c - d.y * s) - d + t;
				t = (q.x, q.y * co + q.z * so, q.z * co - q.y * so);
				r.y -= ra; about = Seen(hingeAt);
			}
			if (Rolls(layer)) [t, r] = Round(t, r, f, about);
			return t, r;
		}
		if (layer == L_RACK && acts == ACT_BOLT)                // round, and back
		{
			double li = liftWas + (lift - liftWas) * f;
			t.z += ra;
			if (li > 0) [t, r] = About(t, r, -liftDeg * li, Seen(muzzleAt), Pivot());
			return t, r;
		}
		if (layer == L_RACK && acts == ACT_CRANK) ra *= crankWay;
		if (layer == L_RACK && ((acts == ACT_LEVER && ra > 0) || (acts == ACT_CRANK && ra != 0)))      // about its pin, the loop going round the hand with the gun; a crank about its axle
		{
			if (Tw(f) != 0) r.y += Tw(f);
			double s = sin(r.y), c = cos(r.y), so = sin(ra), co = cos(ra);
			Vector3 pv = Tw(f) != 0 ? Pin(trigAt) : Pivot(), d = pv - Seen(hingeAt), q = (0, d.y * c + d.z * s, d.z * c - d.y * s) - d + t;
			t = (q.x, q.y * co + q.z * so, q.z * co - q.y * so);
			r.y += ra;
			return t, r;
		}
		if (layer == L_RACK && acts != ACT_CRANK) t.z += works == SLIDE && boltCm > 0 ? max(ra, bo / boltCm * rackCm) : ra;
		if (layer == L_OFF && ((works == PUMP && acts == ACT_PUMP) || offLook == 5)) { if (acts == ACT_CRANK || acts == ACT_BOLT) t += Off(KnobBy(ra, liftWas + (lift - liftWas) * f) - knobAt); else t.z += HandAlong(ra, bo); }      // (on a crank's knob, and on a bolt that is lifted first, the hand goes round with it, and does not turn over)
		if (layer == L_OFF && offLook == 6 && ghost < 10) t += Off(ghostOff * GhostNear());        // it comes from where his hand was
		if (layer == L_OFF && offLook == 4) t += Off(fGrip + (fHold + (uHeld ? UnderPull(f) : 0), 0, -fDeep));      // a shorter front end: the hand is further back; a thicker one: it is lower
		if (layer == L_BOLT || layer == L_HULL) t.z += bo;
		if (Tw(f) != 0 && !Mine(layer)) r.y += Tw(f);
		double air = tossWas + (toss - tossWas) * f;
		if (air > 0 && layer != L_HAND)
		{
			double e = air * air * (3 - 2 * air), a = TOSS_DEG * e + 30 * sin(180 * air), s = sin(a), c = cos(a);
			Vector3 q = (Seen((-1.5, 0, -4.2)) - Seen(knobAt)) * e + (0, 15 * sin(180 * air), 0);
			t += (0, q.y * c + q.z * s, q.z * c - q.y * s);
			t.z -= ra * e;                                       // the hand has the pump, so it is the gun that moves
			r.y += a;
		}
		if (drumBy + drumWas > 0 && Rolls(layer)) t += Off((0, -15, -5) * (drumWas + (drumBy - drumWas) * f));      // a cylinder on its way in, from the side it hangs on
		if (Rolls(layer) || (layer == L_SPIN && SpinFrame() < 0)) { [t, r] = Round(t, r, f, Tw(f) != 0 ? Pin(trigAt) : Pivot()); }
		return t, r;
	}
	// round the trigger finger: a twirl, or hanging there while the hand is busy with the other gun. The hand itself, and what is in it, stay
	clearscope double Tw(double f) { return twirlWas + (twirl - twirlWas) * f + HANG_DEG * (hangWas + (hang - hangWas) * f); }
	clearscope bool Mine(int layer) { return layer == L_HAND || layer == 2321; }
	// a revolver's cylinder and the rounds in it
	clearscope bool Rolls(int layer) { return chambers > 0 && (layer == L_SPIN || layer == L_MAG); }
	// two turns about two different places, and the engine has room for one: turn about the axle, and make up the rest of the other (`about`) by moving
	clearscope Vector3, Vector3 Round(Vector3 t, Vector3 r, double f, Vector3 about)
	{
		double a = turnWas + (turn - turnWas) * f, s = sin(r.y), c = cos(r.y);
		Vector3 d = about - Axle(), q = (d.x, d.y * c + d.z * s, d.z * c - d.y * s) - d + t;         // the kick undone, seen from the axle (d.x: an axle that is not on the gun's middle)
		return (q.x * cos(a) + q.y * sin(a), q.y * cos(a) - q.x * sin(a), q.z), (r.x, r.y, a);
	}
	clearscope Vector3, Vector3 About(Vector3 t, Vector3 r, double a, Vector3 axle, Vector3 pv)       // the same, about any line along the gun
	{
		double s = sin(r.y), c = cos(r.y);
		Vector3 d = pv - axle, q = (d.x, d.y * c + d.z * s, d.z * c - d.y * s) - d + t;
		return (q.x * cos(a) + q.y * sin(a), q.y * cos(a) - q.x * sin(a), q.z), (r.x, r.y, a);
	}
	// out on its crane, and what rolls has rolled as well: two turns about two lines along the gun are one turn, about the axle, and a step aside
	clearscope Vector3, Vector3 OnCrane(Vector3 t, Vector3 r, double f, double ra, int layer, Vector3 about)
	{
		bool own = Rolls(layer);
		Vector3 pv = own ? Axle() : Off(hingeAt), h = Off(hingeAt), d = about - pv, e = pv - h;
		double s = sin(r.y), c = cos(r.y), a = -ra + (own ? turnWas + (turn - turnWas) * f : 0), so = sin(-ra), co = cos(ra);
		Vector3 q = (0, d.y * c + d.z * s, d.z * c - d.y * s) - (0, d.y, d.z) + t + (e.x * co - e.y * so - e.x, e.x * so + e.y * co - e.y, 0) + Off((0, swingOut * clamp(ra / max(1, rackCm), 0, 1), 0));
		return (q.x * cos(a) + q.y * sin(a), q.y * cos(a) - q.x * sin(a), q.z), (r.x, r.y, a);
	}
	clearscope Vector3 Pin(Vector3 v) { return Seen(v); }
	clearscope Vector3 Pivot() { return (0, -6, 8); }
	clearscope Vector3 Seen(Vector3 v) { double w = WOSF_At.HisOwn(PlayerPawn(owner), 'vr_weaponScale', 1); return (0, v.z * w, -v.x * w); }    // a place on the gun's middle, in this space
	clearscope Vector3 Axle() { Vector3 v = Seen(spinAt), o = Off(spinAt); v.x = o.x; return v; }      // (a drum may hang beside the barrel: Weapons of Saturn's Saturn V, 4.5 cm)
	override Vector3 ModifyBobPivotLayer3D(int layer, double f)
	{
		if (askedMain && owner && owner.player) { let mg = WOSF_Gun(owner.player.ReadyWeapon); if (mg && mg != self) return mg.ModifyBobPivotLayer3D(layer, f); }
		layer = asked; f = askedAt;                              // (above)
		if (layer >= WOSF_LayerGuest.FROM && layer != PSP_OFFHANDWEAPON) return BobPivot3D;     // a guest's layer turns about the plain place, whatever the gun is doing
		double ra = rackWas + (rack - rackWas) * f;
		if (Rolls(layer) || (layer == L_SPIN && SpinFrame() < 0)) return Axle();
		if (layer == L_RACK && acts == ACT_BOLT && liftWas + (lift - liftWas) * f > 0) return Seen(muzzleAt);
		if (layer == L_RACK && ((acts == ACT_LEVER && ra > 0) || (acts == ACT_CRANK && ra != 0))) return Seen(hingeAt);      // (a crank too: told only where to go and not about what, it went round the grip. Golden Souls, 2026-12-26, read)
		if (Tw(f) != 0 && !Mine(layer)) return Pin(trigAt);
		if (layer != L_HAND && tossWas + (toss - tossWas) * f > 0) return Seen(knobAt);
		if (works == BREAKS && rackWas + (rack - rackWas) * f > 0 && (layer == L_RACK || layer == L_MAG || layer == L_OFF || layer == L_SPIN)) return swings ? Off(hingeAt) : Seen(hingeAt);
		return Pivot();
	}

	States
	{
	PartShow:
		TNT1 A -1;
		Stop;
	PartSign:
		TNT1 A -1 Bright;
		Stop;
	PartSignBox: TNT1 A -1; Stop;
	Nothing:
		TNT1 A 1;
		Stop;
	}
}

// what a gun is doing, for the test robot (forge2/robot) and anything else that asks
class WOSF_F2State : Service
{
	override String GetString(String request, String stringArg, int intArg, double doubleArg, Object objectArg, Name nameArg)
	{
		let w = WOSF_Gun(objectArg);
		if (!w) return "";
		if (request.IndexOf("mount ") == 0)                  // put one on, whatever it takes: for tests, and for a loadout screen
		{
			let p = PlayerPawn(w.owner); Name n = request.Mid(6);
			for (int i = 0; p && i < w.PLACES; i++) if (w.Fits(n, i)) return w.Mounted(p, i, n) ? "on" : "no";
			return "it does not fit";
		}
		if (request == "exact") { w.exact = true; return "exact shots"; }
		if (request != "state") return "";
		Vector3 eye = w.Eye();
		return String.Format("rounds %d chamber %d mag %d phase %d magOut %.1f rack %.1f bolt %.1f full %d spare %d braced %d kick %.2f locked %d direct %d turn %.0f heat %.2f toss %.2f tricks %d clip %d fitted %d carry %d fires %d eye %.2f long %.1f spread %.2f zoom %d fov %.2f sighting %d sel %d shot %d burst %d", w.rounds, w.chamber, w.magIn, w.phase, w.magOut, w.rack, w.bolt, w.full, w.Spare(), w.braced, w.kick, w.locked, w.classic, w.turnBy, w.heat, w.toss, w.tricks, w.clipSize, w.On(), w.partIn != 'None', w.fLaunch != 'None', eye.z, w.fLong, w.fSpread, w.zoom, w.scopeFov, w.sighting, w.sel, w.shotOf, w.burstLeft);
	}
}
class WOSF_StillPuff : BulletPuff { Default { VSpeed 0; } }
