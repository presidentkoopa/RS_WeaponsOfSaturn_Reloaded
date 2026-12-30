// WHAT CAN BE PUT ON A GUN (forge2/mounts.py). A gun has up to seven places. What is on one is a layer of the gun's own, set at that place and
// moving with whatever the place is on: the frame, the slide or the barrels (on = the charge part), the magazine.
//
// A set's own attachments are drawn as the gun's, so nothing in the other hand can move them. Another pack's (any pk3 made by Forge 2) are found
// by name through its ForgePartsService and drawn as their own item's; the engine asks the off hand's weapon where those are, so they are only
// shown while that is this set's free hand.
extend class WOSF_Gun
{
	const L_PARTS = 2328; const L_LENS = 2337; const L_PART = 2338; const PLACES = 9; const BARREL = 7; const FRONT = 8; const TOUCH_CM = 5.0;
	const ON_BODY = 0; const ON_RACK = 1; const ON_MAG = 2; const ON_SPIN = 3; String kin;      // kin: which gun of its set it is, in either hand (an attachment's only=)
	Vector3 mountAt[PLACES]; int mountSize[PLACES], mountOn[PLACES];            // from the design. size 0: no such place
	String mountJoint[PLACES], mountTakes[PLACES]; Vector3 fitOff[PLACES], fMouth; int fShut; Vector3 fGrip;      // its joint, a word; what goes on with the gun's adapter, ",plug:0 0 0 0,plate:31 0 -3 12,"; how far from the joint the part then stands; where the mouth is over the gun's own; places the barrel took away (bits); how far ahead the hand is on a front that says so
	Name fitted[PLACES], after[PLACES]; String fitLook[PLACES]; bool fitBare[PLACES];                 // what is on each, and what was last taken off it
	Name comes[PLACES]; Vector3 touchAt[PLACES], grabOff;                       // a section: what is there from the start, and always; where a hand takes it, from where it is joined on
	int fHands;                                                                 // the front end is held in a way of its own: which (Attachment.grip)
	double fNose, fHold, fDeep; int fPace, restMore, restN;                            // the barrel's length over the one it was made with, how far ahead the front hand is, tics more or fewer a shot
	Name partIn; String heldLook; Vector3 partAt, partWas; bool partHome;       // one in the free hand (By Hand)
	int baseClip, fMore, fBlade, fWait, fUse, launchWait, stabWait, lensAt; bool fLight, fLaser, fSight, fLens;
	double fQuiet, fSpread, fKick, fHurt, fLong; Vector3 sightOn; Name fLaunch, fAmmo; Color fTint;
	Actor lamplight, spot;

	clearscope Vector3 Off(Vector3 v) { double w = WOSF_At.HisOwn(PlayerPawn(owner), 'vr_weaponScale', 1); return (v.y * w, v.z * w, -v.x * w); }      // a place on the gun, as the engine moves layers
	Vector3 Hand0(PlayerPawn p) { return side ? p.OffhandPos : p.AttackPos; }
	clearscope Vector3 Eye() { return fSight ? sightOn : sightAt; }
	clearscope Vector3 Nose() { return muzzleAt + (fLong, fMouth.y, fMouth.z); }
	clearscope Vector3 BoreLine() { return muzzleAt + (0, fMouth.y, fMouth.z); }               // the line it shoots along
	clearscope int PlaceOf(int layer) { return layer >= L_PARTS && layer < L_PARTS + PLACES ? layer - L_PARTS : layer == L_LENS ? lensAt : -1; }
	bool fInstead;                                              // a drum where the stick was: the gun's own magazine is not drawn while it is on (the PPSh's stick stood out of its drum, Brutal Wolfenstein's judge)
	bool fHot, heatOnPart; int hotAt, fMarks, marksAt; const L_GORE = 2325;      // a front of a fist that glows with Berserk and gets bloody itself; the fist has no glow of its own (Vanilla in sections: its thorns went with their front, and the glow with them, 2026-12-26)
	bool mountHide[PLACES];                                     // what is on it is drawn by a script of the set's own (Mount(hidden=))
	clearscope int Host(int i) { return mountOn[i] == ON_RACK ? L_RACK : mountOn[i] == ON_MAG ? L_MAG : mountOn[i] == ON_SPIN ? L_SPIN : PSP_WEAPON; }

	void Bare() { for (int i = 0; i < PLACES; i++) { if (side) mountSize[i] = 0; fitted[i] = comes[i]; after[i] = 'None'; } partIn = 'None'; baseClip = clipSize; Refit(); }
	// where a place is now: the muzzle is at the end of whatever barrel is on, and what is under and beside the front end goes with it
	clearscope Vector3 Place(int i) { return mountAt[i] + fitOff[i] + (i == 0 ? (fNose, fMouth.y, fMouth.z) : (i == 2 || i == 3 ? fHold : 0, 0, 0)); }
	clearscope int Room(int i) { return fShut & (1 << i) ? 0 : mountSize[i]; }               // how big a thing goes there now: 0 none
	clearscope bool Whole() { return comes[BARREL] == 'None' || fitted[BARREL] != 'None'; }      // no barrel, no shot
	int On() { int n = 0; for (int i = 0; i < PLACES; i++) if (fitted[i] != 'None') n |= 1 << i; return n; }

	// what all of them together do to it
	void Refit()
	{
		fMore = 0; fBlade = 0; fWait = 0; fUse = 0; fLight = false; fLaser = false; fSight = false; fLens = false; fScope = false;
		fQuiet = 0; fSpread = 1; fKick = 1; fHurt = 1; fLong = 0; fLaunch = 'None'; fAmmo = 'None'; fUnder = false; fTint = Color(255, 240, 210);
		fHot = false; fMarks = 0; fInstead = false;
		fNose = 0; fHold = 0; fDeep = 0; fPace = 0; fHands = 0; fMouth = (0, 0, 0); fGrip = (0, 0, 0); fShut = 0;
		Proper();
		if (fitted[BARREL] != 'None')
		{
			String a = WOSF_Parts.About(fitted[BARREL]), r = WOSF_Parts.Get(a, "reach");
			fNose = WOSF_Parts.Num(a, "long", 0);
			if (r != "") { fMouth = mountAt[BARREL] + fitOff[BARREL] + WOSF_Parts.Vec(r) - muzzleAt; fNose = fMouth.x; }      // it knows how long it is: right on any gun
		}
		if (fitted[FRONT] != 'None')
		{
			String a = WOSF_Parts.About(fitted[FRONT]), h = WOSF_Parts.Get(a, "hand");
			if (h != "") fGrip = mountAt[FRONT] + fitOff[FRONT] + WOSF_Parts.Vec(h) - frontHand;
		}
		if (fitted[FRONT] != 'None') { fHold = WOSF_Parts.Num(WOSF_Parts.About(fitted[FRONT]), "hold", 0); fDeep = WOSF_Parts.Num(WOSF_Parts.About(fitted[FRONT]), "deep", 0); fHands = int(WOSF_Parts.Num(WOSF_Parts.About(fitted[FRONT]), "hands", 0)); }
		for (int i = 0; i < PLACES; i++)
		{
			if (fitted[i] == 'None') continue;
			String a = WOSF_Parts.About(fitted[i]);
			if (a == "") { fitted[i] = 'None'; continue; }                      // the pack it came from is not loaded any more
			fitLook[i] = WOSF_Parts.Get(a, "look"); fitBare[i] = WOSF_Parts.Num(a, "bare", 0) != 0;
			fQuiet = max(fQuiet, WOSF_Parts.Num(a, "quiet", 0));
			fSpread *= WOSF_Parts.Num(a, "spread", 1); fKick *= WOSF_Parts.Num(a, "kick", 1); fHurt *= WOSF_Parts.Num(a, "hurt", 1);
			fMore += int(WOSF_Parts.Num(a, "more", 0));
			if (WOSF_Parts.Num(a, "hot", 0) > 0) { fHot = true; hotAt = i; }
			if (WOSF_Parts.Num(a, "instead", 0) > 0) fInstead = true;
			int mk = int(WOSF_Parts.Num(a, "marks", 0)); if (mk > 0) { fMarks = mk; marksAt = i; }
			if (i == BARREL) fLong += fNose; else if (i == 0) fLong += WOSF_Parts.Num(a, "long", 0);
			fPace += int(WOSF_Parts.Num(a, "tics", 0));
			fBlade = max(fBlade, int(WOSF_Parts.Num(a, "blade", 0)));
			if (WOSF_Parts.Num(a, "light", 0) > 0) fLight = true;
			if (WOSF_Parts.Num(a, "laser", 0) > 0) fLaser = true;
			String s = WOSF_Parts.Get(a, "sight");
			if (s != "") { fSight = true; lensAt = i; fLens = WOSF_Parts.Num(a, "lens", 0) > 0; sightOn = Place(i) + WOSF_Parts.Vec(s); }
			s = WOSF_Parts.Get(a, "scope");
			if (s != "") { fScope = true; scopeAt = Place(i) + WOSF_Parts.Vec(s); scopeHalf = WOSF_Parts.Num(a, "glass", 1); zoomTop = int(WOSF_Parts.Num(a, "power", 3)); zoom = zoomTop; scopePic = WOSF_Parts.Get(a, "cam"); lensAt = i; fLens = true; fSight = true; sightOn = scopeAt; }
			s = WOSF_Parts.Get(a, "fires");
			if (s != "") { fLaunch = s; s = WOSF_Parts.Get(a, "ammo"); fAmmo = s; fWait = int(WOSF_Parts.Num(a, "wait", 35)); fUse = int(WOSF_Parts.Num(a, "use", 1)); UnderSays(a); }
		}
		int now = baseClip + (loading == BELT ? 0 : fMore), room = works == BREAKS ? now : now - 1;
		if (loading != BELT && rounds > room) { GiveBack(rounds - room); rounds = room; }
		clipSize = now;
		HangParts();                                               // a charm swings (sways.zs)
	}

	Vector3 frontHand;                                                                      // where the second hand closes on the gun as it was made
	// Only what goes on is on: a saved game may know a part that this gun has no joint for now, or whose pack is gone. And where each stands, and what they take away
	void Proper()
	{
		let p = PlayerPawn(owner);
		for (int i = 0; i < PLACES; i++)
		{
			fitOff[i] = (0, 0, 0);
			if (fitted[i] == 'None') continue;                        // (By Hand a section may be off, in his hand or in his bag: that is his)
			bool ok; Vector3 off; int gone; [ok, off, gone] = Joins(fitted[i], i);
			if (!ok && fitted[i] != comes[i]) { if (p && !side) Bag(p, fitted[i], 1); fitted[i] = comes[i]; [ok, off, gone] = Joins(fitted[i], i); }
			fitOff[i] = off;
			if (fitted[i] != 'None') fShut |= gone | int(WOSF_Parts.Num(WOSF_Parts.About(fitted[i]), "shuts", 0));
		}
		for (int i = 0; i < PLACES; i++)
			if ((fShut & (1 << i)) && fitted[i] != 'None' && comes[i] == 'None') { if (p && !side) Bag(p, fitted[i], 1); after[i] = fitted[i]; fitted[i] = 'None'; }
	}

	// A GUN IN SECTIONS, IN BOTH HANDS. The second one comes up with the barrel, front end, stock and sight that are on the first, unless it was the first one a moment ago and brought its own (extras.zs, Trade)
	bool Sectioned() { for (int i = 0; i < PLACES; i++) if (comes[i] != 'None') return true; return false; }
	void Match(PlayerPawn p)
	{
		if (!side) return;
		if (kept) { kept = false; return; }
		class<Inventory> c = mainKind;
		let m = c ? WOSF_Gun(p.FindInventory(c)) : null;
		if (!m || !Sectioned()) return;
		for (int i = 0; i < PLACES; i++)
		{
			class<Inventory> f = m.fitted[i];
			if (comes[i] != 'None' && f is "WOSF_Part") fitted[i] = m.fitted[i];
		}
		Refit();
	}

	// an attachment's own sound, or the kit's
	void PartSay(PlayerPawn p, Name n, String ev, double vol = 1)
	{
		String a = WOSF_Parts.About(n), own = WOSF_Parts.Get(a, "s_" .. ev);
		if (own == "" && WOSF_Parts.Num(a, "place", -1) == 0 && (ev == "on" || ev == "off")) ev = "screw_" .. ev;
		Sound s = own != "" ? own : "wosf/parts/" .. ev;
		p.A_StartSound(s, CHAN_AUTO, 0, vol);
	}
	Name With(Name what) { for (int i = 0; i < PLACES; i++) if (fitted[i] != 'None' && WOSF_Parts.Get(WOSF_Parts.About(fitted[i]), what) != "") return fitted[i]; return 'None'; }

	// one more or one fewer in the bag
	static bool Bag(PlayerPawn p, Name n, int by)
	{
		class<Inventory> c = n;
		if (!c) return false;
		let i = p.FindInventory(c);
		if (by > 0)
		{
			if (!i) { p.GiveInventory(c, 1); return true; }
			i.Amount = min(i.MaxAmount, i.Amount + by);
			return true;
		}
		if (!i || i.Amount < -by) return false;
		i.Amount += by;
		return true;
	}
	bool Fits(Name n, int i)
	{
		if (Room(i) < 1) return false;
		bool ok = Joins(n, i);
		return ok;
	}
	// THE RULE (forge2/mounts.py, goes(): the same, there or not at all): its place, its size, and its joint. With another joint only if the gun has an adapter for it, and then the part stands `off` from the gun's own joint
	bool, Vector3, int Joins(Name n, int i)
	{
		String a = WOSF_Parts.About(n), o = WOSF_Parts.Get(a, "only"), w = WOSF_Parts.Get(a, "joint");
		if (a == "" || int(WOSF_Parts.Num(a, "place", -1)) != i || (o != "" && o.IndexOf("," .. kin .. ",") < 0)) return false, (0, 0, 0), 0;      // (only: made for another gun)
		int big = side ? 0 : mountSize[i];                                              // (the other hand's gun wears what the first one does: Match)
		if (big > 0 && (WOSF_Parts.Num(a, "real", WOSF_Parts.Num(a, "size", 1)) > big || WOSF_Parts.Num(a, "most", 3) < big)) return false, (0, 0, 0), 0;
		if (w == "" && i == 4) w = "flat";
		if (w == mountJoint[i] || (mountJoint[i] == "" && w == "flat")) return true, (0, 0, 0), 0;
		int k = mountTakes[i].IndexOf("," .. w .. ":");
		if (k < 0 && w == "flat") { w = ""; k = mountTakes[i].IndexOf(",:"); }
		if (k < 0) return false, (0, 0, 0), 0;
		String to = mountTakes[i].Mid(k + 2 + w.Length());
		to = to.Left(to.IndexOf(","));
		Array<String> q; to.Split(q, " ");
		return true, WOSF_Parts.Vec(to), q.Size() > 3 ? q[3].ToInt() : 0;                  // (and the places of the gun that go with its own barrel)
	}
	// the next one he has that goes there, after `was`; None after the last
	Name Next(PlayerPawn p, int i, Name was)
	{
		bool past = was == 'None';
		for (let v = p.Inv; v; v = v.Inv)
		{
			Name n = v.GetClassName();
			if (n == was) { past = true; continue; }
			if (past && v.Amount > 0 && Fits(n, i)) return n;
		}
		return 'None';
	}
	// put one on (None: only take off what is there). True: something changed
	bool Mounted(PlayerPawn p, int i, Name n, bool inHand = false)
	{
		if (i < 0 || i >= PLACES || Room(i) < 1 || n == fitted[i]) return false;
		if (n != 'None' && (!Fits(n, i) || (!inHand && !Bag(p, n, -1)))) return false;
		Name was = fitted[i];
		if (was != 'None') Bag(p, was, 1);
		fitted[i] = n;
		Refit();
		PartSay(p, n == 'None' ? was : n, n == 'None' ? "off" : "on");
		WOSF_At.Buzz(p, 1 - side, 0.7, 3); WOSF_At.Buzz(p, side, 0.4, 2);
		return true;
	}
	Vector3 MountNow(int i) { return Place(i) - fitOff[i] + touchAt[i] + (i == BARREL ? min(0, fNose) : 0, 0, 0) - (mountOn[i] == ON_RACK && works != BREAKS ? rack : 0, 0, 0); }
	int Near(Vector3 hand, Name fit = 'None')
	{
		int best = -1; double near = TOUCH_CM * assist;
		for (int i = 0; i < PLACES; i++)
		{
			if (Room(i) < 1 || (fit != 'None' && !Fits(fit, i))) continue;
			double d = (hand - MountNow(i)).Length();
			if (d < near) { near = d; best = i; }
		}
		return best;
	}

	// the free hand at a place. Simple: squeeze there, and the next one you have goes on. By hand: take it off, carry it, push it on
	bool Swaps(PlayerPawn p, bool both, bool press, bool held, Vector3 hand)
	{
		partWas = partAt;
		if (partIn != 'None')
		{
			TipsOff(p);
			if (!both) { Bag(p, partIn, 1); partIn = 'None'; return false; }
			partAt = hand - grabOff;
			int m = Near(hand, partIn);
			if (m >= 0 && fitted[m] != 'None') m = -1;
			if ((m >= 0) != partHome) { partHome = m >= 0; if (partHome) WOSF_At.Buzz(p, 1 - side, 0.35, 2); }
			if (held) return true;
			if (m < 0 || !Mounted(p, m, partIn, true)) { Bag(p, partIn, 1); WOSF_At.Buzz(p, 1 - side, 0.2, 2); }
			partIn = 'None';
			return true;
		}
		bool deep = WOSF_At.Opt(p, "depth", 0) != 0, always = WOSF_At.Opt(p, "change", 1) == 0;       // (the row Change Parts: Always On is how it was before the mode)
		if (always) { modding = false; modHeld = 0; modTook = false; }
		int m = always ? Offered(both, hand) : ModTend(p, both, press, held, hand);
		if (!always && !modding) { TipsOff(p); return modTook; }
		Hint(p, m, both, hand);
		if (m < 0 || (always && !press)) return modTook;
		// A PIECE OF THE GUN ITSELF (barrel, pump, stock, its own sight) is never pulled off into the hand: a short squeeze and the next one is on in its place. Only what is hung on the gun comes off by hand
		// (his word, 2026-12-28: "i take off a piece of the inside of the barrel, or a flat metal slab, i don't understand")
		bool full = deep && comes[m] == 'None';
		if (!always && (full ? !press : modTap != m)) return true;                                              // By Hand takes it at once; else it changes when the squeeze ends
		if (!full) {
			Name nx = Next(p, m, fitted[m]);
			if (nx == 'None' && comes[m] != 'None') nx = Next(p, m, 'None');          // a section goes round and round: there is always one on
			if (nx == 'None' && comes[m] != 'None') return false;
			tipAge = 99;                                                                            // the words are the new part's at once
			return Mounted(p, m, nx);
		}
		Name n = fitted[m];
		if (n != 'None')
		{
			if (m == BARREL && fitted[0] != 'None') { Bag(p, fitted[0], 1); after[0] = fitted[0]; fitted[0] = 'None'; }      // what was screwed on it is put away
			after[m] = n; fitted[m] = 'None'; Refit(); PartSay(p, n, "off");
		}
		else
		{
			n = Next(p, m, after[m]);
			if (n == 'None') n = Next(p, m, 'None');
			if (n == 'None' || !Bag(p, n, -1)) return false;
		}
		partIn = n; heldLook = WOSF_Parts.Get(WOSF_Parts.About(n), "look"); grabOff = touchAt[m]; partAt = hand - grabOff; partWas = partAt; partHome = true;
		WOSF_At.Buzz(p, 1 - side, 0.5, 2);
		return true;
	}

	// PARTS CHANGE IN A MODE OF THEIR OWN, and it is off (2026-12-25, playing Weapons of Saturn: he could not rack the slide without changing the sight, a centimetre off, and the points were always on). While it is
	// off a squeeze never changes a part, nothing is lit, and the slide always gets the hand. A mode by a gesture or a key was his to ask for:
	//   on    THE GUN TO THE FACE, looked at and turned, and Use (below), which also opens the page of what goes on this gun. (A fist, palm up, was here first: out, his word, 2026-12-28: "it still talks about making a fist, too, which we removed")
	//         In it a short squeeze on a part puts the next one on.
	//   off   the gun taken away from the face, a shot, the free hand gone from the gun, or another gun
	const MODSTILL = 2.5; const MODGONE = 65.0;
	bool modding, modSeen, modTook; int modHeld, modAt, modTap, modFar; Vector3 modFrom;
	void ModSet(PlayerPawn p, bool on)
	{
		if (!on) faceOn = false;
		if (on == modding || (on && WOSF_At.Opt(p, "change", 1) == 0)) return;
		if (on) { on = false; for (int i = 0; i < PLACES; i++) if (!side && Room(i) > 0) on = true; if (!on) return; }      // nothing on this gun changes
		modding = on; modSeen = false; modFar = 0; modHeld = -1;
		if (on) cupped = false;                                                                     // (the hand that comes to change a part does not take hold of the grip: HowHeld)
		if (on) { WOSF_At.Buzz(p, 1 - side, 0.9, 9); WOSF_At.Buzz(p, side, 0.5, 9); } else { TipsOff(p); WOSF_At.Buzz(p, 1 - side, 0.4, 3); }
	}
	// THE GUN TO THE FACE, his idea, 2026-12-25: "we need a gesture system like Crysis, bring the gun to face at an angle and press use to toggle mode on. move gun away from face too far or press use again while
	// there and menu goes away". HE NEVER SAW IT (2026-12-28: "the button press makes a sound but doesn't bring a menu up"): there was no menu, only the rings, and what counted as at the face was so narrow (34 cm, a hand free, 40 degrees)
	// that the press went to the game, which grunts at a wall. So: the gun near the eyes, LOOKED AT, and turned away from where he looks: nobody aims like that, and a hand at rest is not looked at. A small buzz says it is there. While it
	// is, Use is the gun's alone: no door, no switch. It opens the page of this gun's parts (menu.zs), with a gun in the other hand too, and lights the rings for a free one. Only the main hand's gun
	const FACE_NEAR = 42.0; const FACE_GONE = 54.0; const FACE_LOOK = 45.0; const FACE_ANGLE = 30.0; const FACE_HOLD = 5; const FACE_LEFT = 9;      // cm, cm, degrees off the middle of what he sees, degrees, tics, tics (gone: a gun held at rest is about 49 from the eyes, tests/face). His hands have not judged it yet
	int faceFor, faceAway; bool faceOn, faceUse, faceSelf;      // faceSelf: the points came up without a button
	double, bool FromFace(PlayerPawn p)
	{
		Vector3 h = WOSF_Game.HandFrom(p, 0);                     // from the eyes; map units, and up is squeezed by the engine
		double cm = WOSF_At.HisOwn(p, 'vr_vunits_per_meter', 34) * 0.01;
		h = (h.x / cm, h.y / cm, h.z * WOSF_At.PS() / cm);
		Vector3 eyesTo = (cos(p.pitch) * cos(p.angle), cos(p.pitch) * sin(p.angle), -sin(p.pitch)), barrelTo = WOSF_At.Dir(p, 0, 0, 0);
		bool seen = h.Length() > 1 && acos(clamp((eyesTo dot h) / h.Length(), -1, 1)) < FACE_LOOK;
		return h.Length(), seen && acos(clamp(eyesTo dot barrelTo, -1, 1)) > FACE_ANGLE;
	}
	int pageAsked;                                                // level.time + 1 when Use asked for the page of this gun's parts; the screen's side opens it (extras.zs, UiTick)
	void FaceTend(PlayerPawn p)
	{
		bool useNow = (p.player.cmd.buttons & BT_USE) != 0, useHit = useNow && !faceUse; faceUse = useNow;
		if (side || WOSF_At.Opt(p, "change", 1) == 2) { faceFor = 0; faceOn = false; return; }
		if (!WOSF_At.Good(p, 0)) { faceFor = 0; return; }           // (a page that is open, or was a moment ago: no hand to read. The points stay the face's, or they stayed lit for ten seconds after the gun was taken away: the hidden test, 2026-12-28)
		double far; bool aslant; [far, aslant] = FromFace(p);
		if (faceOn && faceSelf && partIn == 'None' && Waits()) { ModSet(p, false); faceFor = 0; }
		if (faceOn)
		{
			if (far > FACE_GONE || (faceSelf && !aslant && modHeld <= 0 && partIn == 'None')) faceAway++; else faceAway = 0;      // (what came by itself goes by itself when he turns the gun to aim: a sight is as near to the eye as this)
			if (faceAway > FACE_LEFT) { ModSet(p, false); faceFor = 0; return; }
		}
		bool still = (phase == IDLE || phase == EMPTY) && !racking && !tossing && !opened && twirl == 0 && kick < 0.3 && low <= 0;
		if (!still || far > (faceFor >= FACE_HOLD ? FACE_NEAR + 6 : FACE_NEAR) || !aslant) { faceFor = 0; return; }
		if (faceFor < FACE_HOLD && ++faceFor == FACE_HOLD) WOSF_At.Buzz(p, side, 0.3, 2);
		if (faceFor < FACE_HOLD) return;
		// THE POINTS ARE THERE BY THEMSELVES as soon as it is at the face: "please let me bring gun to face to see attachment points ok?" (2026-12-28). Use opens the page beside them
		bool any = false; for (int i = 0; i < PLACES; i++) if (Room(i) > 0) any = true;
		if (any && !modding && !Other(p) && !Waits()) { ModSet(p, true); faceOn = modding; faceSelf = true; faceAway = 0; }
		if (!useHit) { if (!useNow) p.player.usedown = true; return; }      // (the engine looks at this just before the gun has its turn: the next press opens no door)
		if (!any) return;                                         // nothing on this gun changes
		pageAsked = level.time + 1; faceSelf = false; tipAge = 99;
	}
	bool AtFace() { return faceFor >= FACE_HOLD; }
	// how far a place is from the gun itself, from behind the grip to the muzzle
	double FromGun(Vector3 h) { return (h.x - clamp(h.x, -6, max(6, muzzleAt.x)), h.y, h.z - clamp(h.z, -6, max(0, muzzleAt.z))).Length(); }
	// each tic: the place the free hand is at (-1: none), and the mode with it. modTap: a short squeeze ended there. modTook: this squeeze is the mode's, and nobody else's
	int ModTend(PlayerPawn p, bool both, bool press, bool held, Vector3 hand)
	{
		modTap = -1; modTook = false;
		if (modding && (p.player.cmd.buttons & Fires())) ModSet(p, false);
		bool can = both && !braced && !tossing && !opened && ghost == 0 && (phase == IDLE || phase == EMPTY) && (!racking || rack < 0.6);
		int at = can ? Near(hand) : -1;
		if (at >= 0 && faceOn && faceSelf && LoadsFirst(at, hand)) at = -1;
		if (!held)
		{
			if (modding && modHeld > 0 && at >= 0 && at == modAt) modTap = at;
			modHeld = 0;
		}
		else if (press && at >= 0) { modHeld = 1; modAt = at; modFrom = hand; }
		else if (modHeld > 0 && (at < 0 || (hand - modFrom).Length() > MODSTILL * 2)) modHeld = -1;      // it moved off: that was something else. Not again before he lets go
		if (modding)
		{
			modTook = modTook || (held && (at >= 0 || modHeld != 0));
			double near = both ? (hand - KnobNow()).Length() : 999;
			if (both) for (int i = 0; i < PLACES; i++) if (Room(i) > 0) near = min(near, (hand - MountNow(i)).Length());
			if (near < MODGONE) { modSeen = true; modFar = 0; }
			else if (!faceOn && ++modFar > (modSeen ? 35 : 350)) ModSet(p, false);                             // (by the key: ten seconds to come to the gun)
		}
		return at;
	}
	// WORKING THE GUN COMES BEFORE CHANGING IT. A gun is looked at from near and aslant while it is racked, too, and since the points come up by themselves there, a squeeze on the pump or the slide took the part under it off instead
	// (2026-12-28: "the pump and rack are a real pain in the ass now, they used to work?"). So: a gun that waits for its slide, pump, barrels or magazine shows no points by itself; and while they came by themselves, the slide,
	// the pump and the magazine get the hand wherever they are as near as the part. Use asks for all of them
	const LOADS_CM = 3.0;
	bool Waits() { return !Direct() && (racking || pulled || spent || opened || locked || (works != BREAKS && !chamber && rounds > 0) || (loading == MAGAZINE && !magIn)); }
	bool LoadsFirst(int i, Vector3 hand)
	{
		if (Direct()) return false;
		double d = (hand - MountNow(i)).Length() + LOADS_CM;
		return (hasRack && (hand - KnobBy(rack, lift)).Length() < d) || (loading == MAGAZINE && magIn && (hand - magGrabAt).Length() < d);
	}
	// Always On: the place a free hand is at, if a squeeze would do something there
	int Offered(bool both, Vector3 hand)
	{
		if (!both || racking || tossing || opened || (phase != IDLE && phase != EMPTY)) return -1;
		int m = Near(hand);
		if (m < 0) return -1;
		if (braced && comes[m] != 'None') return -1;                                                 // the hand that holds the front end does not change it
		double d = (hand - MountNow(m)).Length();
		if (hasRack && (hand - (KnobBy(rack, lift))).Length() < d) return -1;                     // nearer to what loads the gun: that comes first
		if (loading == MAGAZINE && magIn && !Direct() && (hand - magGrabAt).Length() < d) return -1;
		return m;
	}
	// WHAT COMES OFF, SHOWN ON THE GUN (forge2/partsmenu.py makes the models; the owner, 2026-12-24 13:21: "i have no menu, and ive no idea waht to do", 13:24: "maybe a hotspot or the part itself can glow").
	// In the parts mode (above), a free hand near the gun: a ring at every place a squeeze would change. At one of them: that part glows, and a little screen on an arm comes out of it with what is on, what the trigger puts there and what
	// that does; over the screen stands the next part itself, in lines of light. (His pick of four pictures, 13:47: "the 2 and 4".)
	const L_TIP = 2430; const TIPS = 16;                                        // what is on, what comes, a ring a place (9), the place's name, the screen, its arm, the next part, the brackets round it
	const TIP_NEAR = 24.0;
	int hinted, tipAge, tipRest; bool tipOn, tipHas[PLACES]; Name tipNext[PLACES]; bool tipCan, tipAsked;
	Service tipSpots;
	void TipSet(PlayerPawn p, int k, Name spr, int frame)
	{
		if (k == 12 || k == 13) Layer(p, L_TIP + k, "PartSignBox", spr != 'None', frame); else Layer(p, L_TIP + k, "PartSign", spr != 'None', frame);
		if (spr == 'None') return;
		let ps = p.player.FindPSprite(L_TIP + k + side * 30);
		if (ps && ps.Caller == self) { ps.Sprite = GetSpriteIndex(spr); ps.Frame = frame; }
	}
	void TipsOff(PlayerPawn p) { if (tipOn) for (int k = 0; k < TIPS; k++) p.player.SetPsprite(L_TIP + k + side * 30, null); tipOn = false; hinted = 0; tipFor = -1; }
	Name Own(Name n) { class<Inventory> c = n; if (!(c is "WOSF_Part")) return 'None'; Name l = WOSF_Parts.Get(WOSF_Parts.About(n), "look"); return l; }      // (another pack's has no words here)
	void Hint(PlayerPawn p, int m, bool both, Vector3 hand)
	{
		if (side) return;
		if (!tipAsked) { tipAsked = true; tipFor = -1; Name sn = "WOSF_TipSpots"; class<Service> sc = sn; tipSpots = sc ? Service.Find(sc) : null; tipCan = false; }      // the pack has the models only if it has the switch
		bool near = false;
		// never while the gun is steadied (his word, 13:34), nor for a third of a second after, nor while the grip is held to steady it
		if (faceOn) tipRest = 0; else if (braced || (WOSF_At.Opt(p, "takeby", 0) != 1 && WOSF_Game.Grip(p))) tipRest = 12; else if (tipRest > 0) tipRest--;
		if (tipCan && both && tipRest == 0 && !racking && !tossing && !opened && partIn == 'None' && (phase == IDLE || phase == EMPTY) && WOSF_At.Opt(p, "hints", 0))
		{
			near = modding;                                         // asked for: they are there at once
			for (int i = 0; i < PLACES && !near; i++) near = Room(i) > 0 && (hand - MountNow(i)).Length() < TIP_NEAR;
		}
		if (!near) { TipsOff(p); return; }
		if (!tipOn || ++tipAge > 35 || m != hinted - 1)          // asked for now and then, not every tic: each question goes through all he carries
		{
			tipAge = 0;
			for (int i = 0; i < PLACES; i++)
			{
				tipNext[i] = 'None'; tipHas[i] = false;
				if (Room(i) < 1 || (faceOn && faceSelf && LoadsFirst(i, MountNow(i)))) continue;
				Name nx = Next(p, i, fitted[i]);
				if (nx == 'None' && comes[i] != 'None') nx = Next(p, i, 'None');
				tipNext[i] = nx; tipHas[i] = nx != 'None' || (fitted[i] != 'None' && comes[i] == 'None');
			}
			if (m >= 0 && m != hinted - 1 && tipHas[m]) WOSF_At.Buzz(p, 1 - side, 0.2, 2);
		}
		// where his eyes are from the gun, and which way is up for him: the circles and the screen turn to them (TipFaced)
		Vector3 ex, ey, ez, ew, ue = (sin(p.pitch) * cos(p.angle), sin(p.pitch) * sin(p.angle), cos(p.pitch));
		[ew, ex, ey, ez] = WOSF_At.Axes(p, side);
		tipEyeWas = tipEye; tipUpWas = tipUp;
		tipEye = InMe(p, Hand0(p) - WOSF_Game.HandFrom(p, 0)); tipUp = (ue dot ex, ue dot ey, ue dot ez);
		if (!tipOn) { tipEyeWas = tipEye; tipUpWas = tipUp; }
		tipOn = true; hinted = m + 1;
		bool on = m >= 0 && tipHas[m], full = m >= 0 && comes[m] == 'None' && WOSF_At.Opt(p, "depth", 0) != 0;
		int turned = (side == 1) != WOSF_At.LeftHanded(p) ? 1 : 0;
		for (int i = 0; i < PLACES; i++) TipSet(p, 2 + i, tipHas[i] ? 'WFZZ' : 'None', i == m ? 1 : 0);
		if (!on) { TipSet(p, 0, 'None', 0); TipSet(p, 1, 'None', 0); for (int k = 11; k < TIPS; k++) TipSet(p, k, 'None', 0); return; }
		if (m != tipFor) { tipFor = m; tipOff = WOSF_Parts.Vec(tipSpots.GetString("tip", "", m, 0, self)); }
		if (fitted[m] == 'None') TipSet(p, 0, 'WFZZ', 2 + turned); else TipSet(p, 0, Own(fitted[m]), 4 + turned);
		bool off = full ? fitted[m] != 'None' : tipNext[m] == 'None';
		Name nxt = off ? 'None' : Own(tipNext[m]);
		if (off) TipSet(p, 1, 'WFZZ', 4 + turned); else TipSet(p, 1, nxt, 6 + turned);
		TipSet(p, 11, 'WFZY', m * 2 + turned);
		TipSet(p, 12, 'WFZX', 0); TipSet(p, 13, 'WFZX', 1 + m);
		TipSet(p, 14, nxt, 8); TipSet(p, 15, nxt != 'None' ? 'WFZX' : 'None', 10);
	}
	int tipFor; Vector3 tipOff;                                                  // where the screen stands from the ring of that place (partsmenu.py works it out for each gun, with the arm that goes there)
	ui Vector3 TipPlace(int k)
	{
		if (k < 2 || k == 11 || k == 12 || k > 13) return TipPlace(2 + tipFor) + tipOff;
		int i = k == 13 ? tipFor : k - 2;
		return Place(i) - fitOff[i] + touchAt[i] + (i == BARREL ? min(0, fNose) : 0, 0, 0) - (mountOn[i] == ON_RACK && works != BREAKS ? rack : 0, 0, 0) + (-0.5, 3.2, 1.3);
	}
	// THE CIRCLES FACE HIM, whichever way the gun is turned, and so does the screen with its words (his word, 2026-12-28: "when i inspect the gun the circles need to face me"). They looked back along the barrel, and a gun that is
	// looked at is turned. Each about its own middle; the arm between them (13) belongs to the gun and stays. The engine moves, then turns about its pivot: p = P + R(t + m - P), so a turn F of the thing itself is R F, with
	// t = F'(t - P) + P
	Vector3 tipEye, tipEyeWas, tipUp, tipUpWas;
	ui Vector3, Vector3 TipFaced(Vector3 t, Vector3 r, int k, double f)
	{
		Vector3 o = TipPlace(k), e = tipEyeWas + (tipEye - tipEyeWas) * f - o, u = tipUpWas + (tipUp - tipUpWas) * f;
		t += Off(o);
		if (k == 13 || e.Length() < 1) return t, r;
		Vector3 z = (e.y, e.z, -e.x), x = (u.y, u.z, -u.x);      // in the engine's space: left, up, back
		z = z.Unit(); x = x cross z;
		if (x.Length() < 0.05) return t, r;
		x = x.Unit();
		Vector3 y = z cross x, pv = ModifyBobPivotLayer3D(PSP_WEAPON, f), d = t - pv;
		return (d dot x, d dot y, d dot z) + pv, Angles(Whirl(x, r), Whirl(y, r), Whirl(z, r));
	}
	bool Glows(int i) { return tipOn && hinted == i + 1 && tipHas[i]; }
	// the page Parts On This Gun: a row a place, 0 nothing, else the number of the part in the set's own list. A row he changed is done; a part changed by hand is written back to its row
	int rowNow[PLACES]; transient bool rowsRead;      // (not saved: a loaded game says what is on the gun, and the rows are written from it. Saved, the rows of before the load put the later part back on: tests/life 1002)
	static int RowOf(Name n) { for (int k = 0; k < WOSF_PartsGame.PARTS.Size(); k++) { Name q = WOSF_PartsGame.PARTS[k]; if (q == n) return k + 1; } return 0; }
	void Rows(PlayerPawn p)
	{
		if (side || partIn != 'None') return;
		// (not in a game of two: these rows are "nosave", so every machine has ONE of each for all players' guns: his barrel went on the other one's
		// gun, and his gun's refusal took it off again, 2026-12-28. There the wheel and the hands do it)
		if (multiplayer) return;
		for (int i = 0; i < PLACES; i++)
		{
			let c = CVar.GetCVar("wosf_fit" .. i, p.player);
			if (!c) continue;
			int sits = RowOf(fitted[i]), v = c.GetInt();
			if (rowsRead && sits == rowNow[i] && v != sits && v >= 0 && v <= WOSF_PartsGame.PARTS.Size())
			{
				Name n = 'None';
				if (v > 0) n = WOSF_PartsGame.PARTS[v - 1];
				if ((n != 'None' || comes[i] == 'None') && (phase == IDLE || phase == EMPTY)) Mounted(p, i, n);
				sits = RowOf(fitted[i]);
			}
			if (v != sits) c.SetInt(sits);
			rowNow[i] = sits;
		}
		rowsRead = true;
	}

	// ---- drawn
	void Part(PlayerPawn p, int id, Name n, String look, bool on, int frame = 0)
	{
		class<Inventory> c = n;
		bool own = c is "WOSF_Part";
		let by = own ? null : p.FindInventory(c);
		if (!c || (!own && (!by || !(p.player.OffhandWeapon is "WOSF_FreeHand")))) on = false;
		if (!on) { Layer(p, id, "PartShow", false); return; }
		if (own) Layer(p, id, "PartShow", true); else Layer(p, id, "Show", true, -1, by);
		let ps = p.player.FindPSprite(id + side * 30);
		if (!ps) return;
		Name s = look;
		ps.Sprite = GetSpriteIndex(s); ps.Frame = frame;
	}
	// a layer of the gun's under a picture of the part's: L its glow, M on what a blow left on it
	void OfPart(PlayerPawn p, int id, int i, int frame)
	{
		let ps = p.player.FindPSprite(id + side * 30); if (!ps || ps.Caller != self) return;
		Name s = fitLook[i]; ps.Sprite = GetSpriteIndex(s); ps.Frame = frame;
	}
	void PartLayers(PlayerPawn p)
	{
		int suit = WOSF_At.Suit(p);                                  // (the avatar's hands are on)
		bool plain = WOSF_At.Opt(p, "accents", 1) == 0;            // Hanging Accents is off: a part with a strap of its own is shown without it (frame K: D to I are the parts menu's, J a knuckle's front)
		for (int i = 0; i < PLACES; i++) Part(p, L_PARTS + i, fitted[i], fitLook[i], fitted[i] != 'None' && !mountHide[i] && (mountOn[i] != ON_MAG || magIn), Glows(i) && Own(fitted[i]) != 'None' ? 3 : suit && bareFist && hasSuited ? 9 : plain && fitBare[i] ? 10 : 0);
		Part(p, L_LENS, fSight ? fitted[lensAt] : 'None', fSight ? fitLook[lensAt] : "", fSight && fLens, 1);
		Part(p, L_PART, partIn, heldLook, partIn != 'None');
		UnderLayers(p);
	}
	void NoParts(PlayerPawn p)
	{
		rowsRead = false; modding = false; modHeld = 0; faceFor = 0; faceOn = false; TipsOff(p); LineOff(p); UnderOff(p);
		for (int i = L_PARTS; i <= L_PART; i++) p.player.SetPsprite(i + side * 30, null);
		if (partIn != 'None') { Bag(p, partIn, 1); partIn = 'None'; }
		if (spot) spot.Destroy();
		if (lamplight) lamplight.Destroy();
		if (scopeCam) scopeCam.Destroy();
	}

	// ---- what they do while the gun is up
	void PartWork(PlayerPawn p)
	{
		if (launchWait > 0) launchWait--;
		if (stabWait > 0) stabWait--;
		LineTick(p); Locks(p);
		Rows(p);
		Scoped(p);
		bool ok = WOSF_At.Good(p, side) || !p.OverrideAttackPosDir;
		// where the bullets go, marked
		if (fLaser && ok)
		{
			double up = Rise();
			Vector3 at = Hand0(p), w = WOSF_At.Way(p, side, (cos(up), 0, sin(up)));
			if (!WOSF_At.Good(p, side)) at = p.pos + (0, 0, p.height * 0.7);
			FLineTraceData d;
			p.LineTrace(VectorAngle(w.x, w.y), 8192, -VectorAngle(w.xy.Length(), w.z), TRF_ABSPOSITION, at.z, at.x, at.y, d);
			if (d.HitType != TRACE_HitNone && d.HitType != TRACE_HasHitSky)
			{
				Vector3 to = d.HitLocation - d.HitDir * 1.5;
				if (!spot) spot = Actor.Spawn("WOSF_LaserDot", to, NO_REPLACE); else spot.SetOrigin(to, true);
				if (spot) { double s = clamp(d.Distance / 9000.0, 0.02, 0.20); spot.Scale = (s, s); }
			}
			else if (spot) spot.Destroy();
		}
		else if (spot) spot.Destroy();
		if (fLight && ok)
		{
			Vector3 at = WOSF_At.At(p, side, Nose() + (4, 0, 0)), w = WOSF_At.Way(p, side, (1, 0, 0));
			if (!lamplight)
			{
				let l = DynamicLight(Actor.Spawn("SpotLight", at, NO_REPLACE));
				if (l) { l.args[0] = fTint.r; l.args[1] = fTint.g; l.args[2] = fTint.b; l.args[3] = 640; l.SpotInnerAngle = 9; l.SpotOuterAngle = 24; l.bAttenuate = false; }
				lamplight = l;
			}
			else lamplight.SetOrigin(at, true);
			if (lamplight) { lamplight.angle = VectorAngle(w.x, w.y); lamplight.pitch = -VectorAngle(w.xy.Length(), w.z); }
		}
		else if (lamplight) lamplight.Destroy();
		// a blade goes in as fast as the hand does
		if (fBlade > 0 && stabWait == 0)
		{
			Vector3 fw = WOSF_At.Way(p, side, (1, 0, 0));
			if (mainGo dot fw > 5)
			{
				Vector3 a = WOSF_At.At(p, side, BoreLine()), b = WOSF_At.At(p, side, BoreLine() + (max(fLong, 12), 0, 0));
				let v = WOSF_Blow.Touch(p, a, b, 10);
				if (v)
				{
					b.z = clamp(b.z, v.pos.z + 4, v.pos.z + max(6, v.height - 4));
					WOSF_Blow.Land(p, v, b, fBlade, 'Melee', fw.xy, 3);
					PartSay(p, With('blade'), "stab");
					WOSF_At.Buzz(p, side, 1.0, 4);
					stabWait = 14;
				}
			}
		}
	}
	clearscope double Rise() { Vector3 e = Eye(); return zeroCm > 0 || fSight ? atan(e.z * WOSF_At.HisOwn(PlayerPawn(owner), 'vr_weaponScale', 1) / (zeroCm > 0 ? zeroCm : 2000)) : 0; }
	// the second barrel
	action bool A_Launch()
	{
		let w = invoker; let p = PlayerPawn(self);
		if (w.fLaunch == 'None') return false;
		class<Actor> what = w.fLaunch; class<Inventory> kind = w.fAmmo;
		if (!what) return false;
		if (w.launchWait > 0) return true;
		bool under = w.HasUnder();                               // one round in it, put there by hand (under.zs)
		if (under)
		{
			if (!w.UnderByHand(p)) { if (!w.uLoaded || w.uOpen) w.UnderQuick(p); }
			else if (w.UnderWants(p) && w.ByGesture(p) && WOSF_At.Pitch(p, w.side) < -max(40, WOSF_At.OptF(p, "down", 60)) && w.UnderQuick(p)) { w.launchWait = 8; return true; }      // at the floor: it is loaded
			if (!w.uLoaded || w.uOpen || w.uPull > 0) { w.PartSay(p, w.With('fires'), "dry"); WOSF_At.Buzz(p, w.side, 0.2, 1); w.launchWait = 8; return true; }
			w.uLoaded = false; w.uFired = true;
		}
		else if (kind && !w.Endless() && p.CountInv(kind) < w.fUse) { w.PartSay(p, w.With('fires'), "dry"); WOSF_At.Buzz(p, invoker.side, 0.2, 1); w.launchWait = 8; return true; }
		if (!under && kind && !w.Endless()) p.TakeInventory(kind, w.fUse);
		double aside, rise;
		[aside, rise] = w.ShotOff(w.Rise());
		A_FireProjectile(what, aside, false, 0, 0, FPF_AIMATANGLE | FPF_NOAUTOAIM, rise);
		p.A_AlertMonsters();
		w.launchWait = w.fWait; w.kick = 1; w.kickWas = 0.4;
		w.PartSay(p, w.With('fires'), "launch");
		WOSF_At.Buzz(p, invoker.side, 1.0, 5);
		return true;
	}
}

// HIS ARCADE'S GUN BENCH ASKS (RSQ_UBQSeries, ArcadeSystems, RSQAS_BenchToy): which places of this gun he has something for, what is on one, and the next one on, please. Any gun he carries, in his hand or not
class WOSF_ForgeBenchService : Service
{
	static play bool Has(WOSF_Gun g, PlayerPawn p, int i) { return g.Room(i) > 0 && (g.Next(p, i, g.fitted[i]) != 'None' || (g.comes[i] == 'None' ? g.fitted[i] != 'None' : g.Next(p, i, 'None') != 'None')); }
	override String GetString(String request, String stringArg, int intArg, double doubleArg, Object objectArg, Name nameArg)
	{
		let g = WOSF_Gun(objectArg);
		if (!g || request != "on" || intArg < 0 || intArg >= g.PLACES || g.fitted[intArg] == 'None') return "";
		return WOSF_Parts.Get(WOSF_Parts.About(g.fitted[intArg]), "tag");
	}
	override int GetInt(String request, String stringArg, int intArg, double doubleArg, Object objectArg, Name nameArg)
	{
		let g = WOSF_Gun(objectArg); let p = g ? PlayerPawn(g.owner) : null;
		if (!p || !p.player || g.side) return 0;
		if (request == "places")
		{
			int n = 0;
			for (int i = 0; i < g.PLACES; i++) if (Has(g, p, i)) n |= 1 << i;
			return n;
		}
		if (request != "next" || intArg < 0 || intArg >= g.PLACES || !Has(g, p, intArg)) return 0;
		if (g.racking || g.tossing || g.opened || g.flash > 0 || g.partIn != 'None' || (g.phase != g.IDLE && g.phase != g.EMPTY)) return 0;      // not while it shoots, reloads or stands open
		Name nx = g.Next(p, intArg, g.fitted[intArg]);
		if (nx == 'None' && g.comes[intArg] != 'None') nx = g.Next(p, intArg, 'None');      // a section goes round and is never empty
		return (nx != 'None' || g.comes[intArg] == 'None') && g.Mounted(p, intArg, nx) ? 1 : 0;
	}
}
