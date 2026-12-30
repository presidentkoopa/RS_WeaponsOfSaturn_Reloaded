// THE FREE HAND while one of this set's guns is out: open, closed, or with a magazine or shells in it. Put into the off hand only when that
// hand is empty (or holds the RSQ sets' own empty hand), and the hand it found is given back when the gun goes away.
// THE ONE HAND (forge2/onehand.py). Every grip of every gun of the set is a named clip in one small model, and the engine moves the fingers
// from one to the next at the headset's own rate. A model's clip belongs to an actor, not to a layer, so the hand on the gun is an actor of
// its own that its layer is drawn for. Each grip has its own picture of the same hand: the gun's shadow is painted in it.
class WOSF_Hand : Inventory
{
	const REGRIP = 7; const PULL = 2;                      // tics: from one grip to another, and for the trigger finger
	Name grip; int at; Name worn;
	Default { Inventory.MaxAmount 1; +DECOUPLEDANIMATIONS +INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE }
	static WOSF_Hand Of(PlayerPawn p, class<WOSF_Hand> c)
	{
		if (!p.FindInventory(c)) p.GiveInventory(c, 1);
		return WOSF_Hand(p.FindInventory(c));
	}
	Name held; int suitNow;
	String fit, fitPath, fitNow;                           // RSQ Avatar's outfit for this hand, "" none
	// tics: how long the fingers take to a frame of the clip they are in already
	void Hold(int suit, Name g, int frame = 0, bool smooth = true, int tics = PULL)
	{
		if (suit != suitNow || !(fit == fitNow)) { suitNow = suit; fitNow = fit; Skin(self, suit, self is "WOSF_HandLeft", fitPath, fit); grip = 'None'; worn = 'None'; held = 'None'; }
		[grip, at, worn] = Pose(self, g, frame, smooth, grip, at, worn, suit, tics);
	}
	void Bring(Name m, String pic) { held = Carry(self, m, pic, held); }
	// WHOSE HAND IT IS: the glove, or the avatar's own (forge2/fingers.py): another model on the same bones with the same clips in the same order
	static void Skin(Actor a, int suit, bool left, String fPath = "", String fPic = "")
	{
		static const String SUITS[] = { "rsqav.png", "rsqav_blue.png", "rsqav_dg.png", "rsqav_dg_blue.png" };
		String m = left ? "hand_left.iqm" : "hand_right.iqm", pic = "open_hand.png";
		if (suit) { m = left ? "wosf_bones_left.iqm" : "wosf_bones_right.iqm"; pic = WOSF_At.Own() ? "wosf_skin.png" : SUITS[clamp(suit - 1, 0, 3)]; }
		bool fits = suit && fPic != ""; if (fits) pic = fPic;
		Name mn = m, pn = pic;
		a.A_ChangeModel("", 0, suit ? "models/rsqav" : "models/wosf", mn, 0, fits ? fPath : suit ? "models/rsqav" : "models/wosf", pn, CMDL_USESURFACESKIN);
		a.A_ChangeModel("", 1, flags: CMDL_HIDEMODEL);
	}
	// a thing in that hand, or none. It is on the palm's bone, so it goes where the palm goes
	static Name Carry(Actor a, Name m, String pic, Name was)
	{
		if (m == was) return was;
		if (m == 'None') a.A_ChangeModel("", 1, flags: CMDL_HIDEMODEL);
		else { Name k = pic; a.A_ChangeModel("", 1, "models/wosf", m, 0, "models/wosf", k, CMDL_USESURFACESKIN); }
		return m;
	}
	// any actor made of the hand: a grip, how far through it, and what it was doing before
	static Name, int, Name Pose(Actor a, Name g, int frame, bool smooth, Name was, int wasAt, Name wore, int suit = 0, int tics = PULL)
	{
		// each grip's picture has its own shadows painted in it. Put on as the fingers set off, a closing hand is black inside while it is still open:
		// so it changes half way, when nothing can be told apart; an opening hand changes at once. (The avatar's hand has one picture.)
		if (was != g) a.special2 = level.maptime;
		bool due = !smooth || was == 'None' || wore == 'None' || wore == 'away' || g == 'open' || level.maptime < a.special2 || level.maptime - a.special2 >= REGRIP / 2 + 1;
		if (!suit && wore != g && g != 'away' && due)
		{
			String pic = Shaded(g) .. "_hand.png"; Name n = pic;
			a.A_ChangeModel("", 0, "", "", 0, "models/wosf", n, CMDL_USESURFACESKIN);
			wore = g;
		}
		if (was != g || wasAt != frame) a.SetAnimation(g, 0, frame, interpolateTics: was == g ? tics : REGRIP, flags: smooth && was != 'None' ? 0 : SAF_INSTANT);
		return g, frame, wore;
	}
	// a movement has no picture of its own: it wears that of the grip it is nearest to
	static String Shaded(String g)
	{
		if (g == "rest" || g == "palm" || g == "pinch") return "open";
		int i = g.IndexOf("_near"); if (i > 0) return "open";
		i = g.IndexOf("_lend"); if (i > 0) return g.Left(i) .. "_carry";
		i = g.IndexOf("_auto"); if (i > 0) return "open";
		return g;
	}
	States { Spawn: TNT1 A -1; Stop; Show: WFXH A -1; Stop; }
}
class WOSF_HandRight : WOSF_Hand { }
class WOSF_HandLeft : WOSF_Hand { }

// the hand that is not on the gun: open, closed, or with a magazine or shells in it. Two ways to draw it: the one hand's clips, or, with the
// avatar's body on, that body's own gauntlet, which is a model a pose (forge2/suit.py)
class WOSF_FreeHand : Weapon
{
	int looks, step; WOSF_Gun gun;                               // as the gun last asked
	bool dressed;                                               // it has worn an outfit's picture (avatar/bridge/avatar.zs, Dress)
	Name thing;                                                 // a lantern, a knife: what it holds while nothing is asked of it (kit/things.zs; none in most sets)
	bool Lent() { return lentAt > 0 && level.maptime + 1 - lentAt >= 0 && level.maptime + 1 - lentAt <= 1; }
	bool keeps;                                                 // a thing it holds for a moment, a lighter: closed round it is no other work
	bool Idle() { return !Lent() && (looks == 0 || looks >= PALM || (keeps && looks == 1)); }
	// what it does: 0 at rest, 1 closed, 2 with a magazine or shells, 3 to 6 not here (it is drawn on the gun), 7 on its way to a thing (step: how near), 8 a flat palm, 9 just let go
	const NEARBY = 7; const PALM = 8; const LETGO = 9; const POINT = 10; const PINCH = 11;      // 10 the first finger out, 11 thumb and first finger together
	int clenchAt;                                                // and swung, with RSQ Melee there: a fist, and quickly
	int lentAt, spreadAt;                                        // level.maptime + 1 another mod last drew this hand itself, or asked for its fingers spread (RSQ Avatar's gestures)
	// EVERY POSE IS A FRAME OF A SPRITE, NOT A CLIP (forge2/freehand.py; MODELDEF.wosffree). With DECOUPLEDANIMATIONS, or a model or a skin put on by
	// A_ChangeModel, the engine drew this hand once more for every layer another mod hangs on the off hand (a watch card, a laser), in that layer's colour.
	const POSES = 99; const RESTS = 4; const NEAR = 8; const CARRY = 88;
	bool up, placed; int going, was, suitNow;                            // the pose it is in or on its way to, the one it came from, and whose hand
	Default
	{
		Tag "Free Hand";
		Weapon.AmmoUse 0; Weapon.SelectionOrder 9999; Weapon.BobStyle "InverseSmooth";
		+WEAPON.OFFHANDWEAPON +WEAPON.NOALERT +WEAPON.NOAUTOFIRE +WEAPON.WIMPY_WEAPON +WEAPON.NOAUTOSWITCHTO +WEAPON.CHEATNOTWEAPON +INVENTORY.UNDROPPABLE
	}
	void Show(PlayerPawn p, int look, WOSF_Gun g, int s = 0) { looks = look; gun = g; step = s; Wear(p); }
	action void A_Dress(bool ready = false) { let p = PlayerPawn(self); if (!(player.ReadyWeapon is "WOSF_Gun")) { invoker.looks = 0; invoker.gun = null; } invoker.up = ready; invoker.Wear(p); }
	action void A_HandReady() { A_WeaponReady(WRF_NOFIRE); A_Dress(true); }
	static int Kind(String g)
	{
		static const String HOLDS[] = { "beretta", "colt", "schmeisser", "riot", "coach", "maschine", "rotary", "saturnv", "nova", "titan" };
		for (int i = 0; i < HOLDS.Size(); i++) if (HOLDS[i] == g) return i;
		return -1;
	}
	// which pose, or -1 for none: this hand is drawn on the gun
	int Pose_()
	{
		if (looks >= 3 && looks < NEARBY) return -1;
		if (lentAt > 0 && level.maptime + 1 - lentAt >= 0 && level.maptime + 1 - lentAt <= 1 && looks != 2) return -1;
		if (thing != 'None' && Idle()) { String s = thing; s = s.MakeLower(); int k = Kind(s); if (k >= 0) return CARRY + k; }
		if (spreadAt > 0 && level.maptime + 1 - spreadAt >= 0 && level.maptime + 1 - spreadAt <= 1 && looks == 0) return 5;
		if (Clenched() && (looks == 0 || looks >= PALM)) return 4;
		int k = gun ? Kind(gun.Held()) : -1;
		if (looks == 2 && gun && gun.InHandful() > 0 && FindState("More")) return POSES + gun.InHandful() - 1;      // several rounds, or a whole cylinder (gun.zs, InHandful)
		if (looks == 2 && k >= 0) return CARRY + k;
		if (looks == NEARBY && k >= 0) return NEAR + k * 8 + clamp(step, 0, 7);
		// at rest it is never quite still: every few seconds the fingers settle another way
		return looks == 1 ? 4 : looks == PALM ? 5 : looks == LETGO ? 7 : looks == POINT ? POSES - 1 : looks == PINCH ? 6 : (level.maptime / 85) % 4;
	}
	static int, int Pic(int suit, int pose)
	{
		static const String WHO[] = { "N", "P", "Q", "R", "T" };
		String s = String.Format("WF%s%c", WHO[suit], 65 + pose / 26); Name n = s;
		return Actor.GetSpriteIndex(n), pose % 26;
	}
	// two states a pose (going there, and there), in runs: every pose in 7 tics, every pose in 3, the rests in 26
	State To(int suit, int pose, int tics)
	{
		if (pose >= POSES) return FindState("More") + (suit * 4 + pose - POSES) * 2;
		int n = suit * (POSES * 2 + RESTS) + (tics > 7 ? POSES * 2 : tics < 7 ? POSES : 0) + pose;
		return FindState("Poses") + n * 2;
	}
	bool Clenched() { return clenchAt > 0 && level.maptime + 1 - clenchAt >= 0 && level.maptime + 1 - clenchAt <= 1; }
	void Wear(PlayerPawn p)
	{
		let ps = p && p.player ? p.player.FindPSprite(PSP_OFFHANDWEAPON) : null;
		if (!ps || ps.Caller != self) return;
		int suit = WOSF_At.Suit(p), want = Pose_(), sp, fr;
		if (want < 0)                                           // not here
		{
			if (up && !(placed && going == -1)) { going = -1; placed = true; suitNow = suit; ps.SetState(To(suit, 0, 7) + 1); }
			else { ps.Sprite = GetSpriteIndex('TNT1'); ps.Frame = 0; going = -1; }
			return;
		}
		if (!up) { placed = false; [sp, fr] = Pic(suit, want); ps.Sprite = sp; ps.Frame = fr; going = want; was = want; suitNow = suit; return; }      // on its way up or down
		bool here = placed && going >= 0 && suit == suitNow;
		if (here && going == want) return;
		if (going >= POSES) here = false;                       // what went into the gun is out of the hand at once
		if (!here) { going = want; was = want; suitNow = suit; placed = true; ps.SetState(To(suit, want, 7) + 1); return; }            // at once
		// from the nearer of the two it is between, if it is on its way still
		int from = ps.CurState.Tics > 1 && ps.Tics * 2 > ps.CurState.Tics ? was : going;
		int tics = want == 4 && Clenched() ? 3 : want < RESTS && going < RESTS ? 26 : want >= NEAR && want < CARRY && going >= NEAR && going < CARRY ? 3 : 7;
		was = from; going = want;
		ps.SetState(To(suit, want, tics));
		[sp, fr] = Pic(suit, from); ps.Sprite = sp; ps.Frame = fr;
	}
	// the engine asks the off hand's weapon where the layers of the hand on the gun are, because that hand is not the gun's own: they kick with it
	ui int asked; ui double askedAt;                             // the engine asks the second question wrongly: gun.zs, ModifyBobLayer3D
	ui WOSF_LayerGuest guest; ui bool guestAsked;
	override Vector3, Vector3 ModifyBobLayer3D(Vector3 t, Vector3 r, int layer, double f)
	{
		asked = layer; askedAt = f;
		if (layer >= WOSF_LayerGuest.FROM && layer != PSP_OFFHANDWEAPON)                        // a guest's layer (below): RSQ Avatar's arms
		{
			if (!guestAsked) { guestAsked = true; guest = WOSF_LayerGuest.Find(); }
			if (guest && guest.Has(layer)) [t, r] = guest.Place(self, layer, f);
			return t, r;
		}
		let g = owner && owner.player ? WOSF_Gun(owner.player.ReadyWeapon) : null;
		if (g && (layer == WOSF_Gun.L_HAND || layer == WOSF_Gun.L_OFF || (layer >= WOSF_Gun.L_PARTS && layer <= WOSF_Gun.L_PART))) { [t, r] = g.ModifyBobLayer3D(t, r, layer, f); }
		return t, r;
	}
	override Vector3 ModifyBobPivotLayer3D(int layer, double f)
	{
		layer = asked; f = askedAt;
		let g = owner && owner.player ? WOSF_Gun(owner.player.ReadyWeapon) : null;
		return g && (layer == WOSF_Gun.L_HAND || layer == WOSF_Gun.L_OFF || (layer >= WOSF_Gun.L_PARTS && layer <= WOSF_Gun.L_PART)) ? g.ModifyBobPivotLayer3D(layer, f) : BobPivot3D;
	}
	States
	{
	Spawn: TNT1 A -1; Stop;
	Select: WFXF A 1 { A_Raise(24); A_Dress(); } Loop;          // (XF has a real picture: a weapon whose Ready has none cannot be picked up)
	Deselect: WFXF A 1 { invoker.looks = 0; invoker.gun = null; A_Dress(); A_Lower(24); } Loop;
	Ready: WFXF A 1 A_HandReady(); Loop;
	Fire: AltFire: Goto Ready;
	Held: TNT1 A -1; Stop;
	Face: TNT1 A -1 Bright; Stop;                                // a changing picture on what it holds (things.zs): which one is put on by its sprite
	Names: WFXF B 0; WFXG ABCDEFGHIJKLMNOP 0; Stop;
	More:                                                         // two, three, four rockets, a whole cylinder
		WFND V 7 A_HandReady(); WFND V 1 A_HandReady(); Wait;
		WFND W 7 A_HandReady(); WFND W 1 A_HandReady(); Wait;
		WFND X 7 A_HandReady(); WFND X 1 A_HandReady(); Wait;
		WFND Y 7 A_HandReady(); WFND Y 1 A_HandReady(); Wait;
		WFPD V 7 A_HandReady(); WFPD V 1 A_HandReady(); Wait;
		WFPD W 7 A_HandReady(); WFPD W 1 A_HandReady(); Wait;
		WFPD X 7 A_HandReady(); WFPD X 1 A_HandReady(); Wait;
		WFPD Y 7 A_HandReady(); WFPD Y 1 A_HandReady(); Wait;
		WFQD V 7 A_HandReady(); WFQD V 1 A_HandReady(); Wait;
		WFQD W 7 A_HandReady(); WFQD W 1 A_HandReady(); Wait;
		WFQD X 7 A_HandReady(); WFQD X 1 A_HandReady(); Wait;
		WFQD Y 7 A_HandReady(); WFQD Y 1 A_HandReady(); Wait;
		WFRD V 7 A_HandReady(); WFRD V 1 A_HandReady(); Wait;
		WFRD W 7 A_HandReady(); WFRD W 1 A_HandReady(); Wait;
		WFRD X 7 A_HandReady(); WFRD X 1 A_HandReady(); Wait;
		WFRD Y 7 A_HandReady(); WFRD Y 1 A_HandReady(); Wait;
		WFTD V 7 A_HandReady(); WFTD V 1 A_HandReady(); Wait;
		WFTD W 7 A_HandReady(); WFTD W 1 A_HandReady(); Wait;
		WFTD X 7 A_HandReady(); WFTD X 1 A_HandReady(); Wait;
		WFTD Y 7 A_HandReady(); WFTD Y 1 A_HandReady(); Wait;
	Poses:                                                        // written by forge2/freehand.py
		WFNA A 7 A_HandReady(); WFNA A 1 A_HandReady(); Wait;
		WFNA B 7 A_HandReady(); WFNA B 1 A_HandReady(); Wait;
		WFNA C 7 A_HandReady(); WFNA C 1 A_HandReady(); Wait;
		WFNA D 7 A_HandReady(); WFNA D 1 A_HandReady(); Wait;
		WFNA E 7 A_HandReady(); WFNA E 1 A_HandReady(); Wait;
		WFNA F 7 A_HandReady(); WFNA F 1 A_HandReady(); Wait;
		WFNA G 7 A_HandReady(); WFNA G 1 A_HandReady(); Wait;
		WFNA H 7 A_HandReady(); WFNA H 1 A_HandReady(); Wait;
		WFNA I 7 A_HandReady(); WFNA I 1 A_HandReady(); Wait;
		WFNA J 7 A_HandReady(); WFNA J 1 A_HandReady(); Wait;
		WFNA K 7 A_HandReady(); WFNA K 1 A_HandReady(); Wait;
		WFNA L 7 A_HandReady(); WFNA L 1 A_HandReady(); Wait;
		WFNA M 7 A_HandReady(); WFNA M 1 A_HandReady(); Wait;
		WFNA N 7 A_HandReady(); WFNA N 1 A_HandReady(); Wait;
		WFNA O 7 A_HandReady(); WFNA O 1 A_HandReady(); Wait;
		WFNA P 7 A_HandReady(); WFNA P 1 A_HandReady(); Wait;
		WFNA Q 7 A_HandReady(); WFNA Q 1 A_HandReady(); Wait;
		WFNA R 7 A_HandReady(); WFNA R 1 A_HandReady(); Wait;
		WFNA S 7 A_HandReady(); WFNA S 1 A_HandReady(); Wait;
		WFNA T 7 A_HandReady(); WFNA T 1 A_HandReady(); Wait;
		WFNA U 7 A_HandReady(); WFNA U 1 A_HandReady(); Wait;
		WFNA V 7 A_HandReady(); WFNA V 1 A_HandReady(); Wait;
		WFNA W 7 A_HandReady(); WFNA W 1 A_HandReady(); Wait;
		WFNA X 7 A_HandReady(); WFNA X 1 A_HandReady(); Wait;
		WFNA Y 7 A_HandReady(); WFNA Y 1 A_HandReady(); Wait;
		WFNA Z 7 A_HandReady(); WFNA Z 1 A_HandReady(); Wait;
		WFNB A 7 A_HandReady(); WFNB A 1 A_HandReady(); Wait;
		WFNB B 7 A_HandReady(); WFNB B 1 A_HandReady(); Wait;
		WFNB C 7 A_HandReady(); WFNB C 1 A_HandReady(); Wait;
		WFNB D 7 A_HandReady(); WFNB D 1 A_HandReady(); Wait;
		WFNB E 7 A_HandReady(); WFNB E 1 A_HandReady(); Wait;
		WFNB F 7 A_HandReady(); WFNB F 1 A_HandReady(); Wait;
		WFNB G 7 A_HandReady(); WFNB G 1 A_HandReady(); Wait;
		WFNB H 7 A_HandReady(); WFNB H 1 A_HandReady(); Wait;
		WFNB I 7 A_HandReady(); WFNB I 1 A_HandReady(); Wait;
		WFNB J 7 A_HandReady(); WFNB J 1 A_HandReady(); Wait;
		WFNB K 7 A_HandReady(); WFNB K 1 A_HandReady(); Wait;
		WFNB L 7 A_HandReady(); WFNB L 1 A_HandReady(); Wait;
		WFNB M 7 A_HandReady(); WFNB M 1 A_HandReady(); Wait;
		WFNB N 7 A_HandReady(); WFNB N 1 A_HandReady(); Wait;
		WFNB O 7 A_HandReady(); WFNB O 1 A_HandReady(); Wait;
		WFNB P 7 A_HandReady(); WFNB P 1 A_HandReady(); Wait;
		WFNB Q 7 A_HandReady(); WFNB Q 1 A_HandReady(); Wait;
		WFNB R 7 A_HandReady(); WFNB R 1 A_HandReady(); Wait;
		WFNB S 7 A_HandReady(); WFNB S 1 A_HandReady(); Wait;
		WFNB T 7 A_HandReady(); WFNB T 1 A_HandReady(); Wait;
		WFNB U 7 A_HandReady(); WFNB U 1 A_HandReady(); Wait;
		WFNB V 7 A_HandReady(); WFNB V 1 A_HandReady(); Wait;
		WFNB W 7 A_HandReady(); WFNB W 1 A_HandReady(); Wait;
		WFNB X 7 A_HandReady(); WFNB X 1 A_HandReady(); Wait;
		WFNB Y 7 A_HandReady(); WFNB Y 1 A_HandReady(); Wait;
		WFNB Z 7 A_HandReady(); WFNB Z 1 A_HandReady(); Wait;
		WFNC A 7 A_HandReady(); WFNC A 1 A_HandReady(); Wait;
		WFNC B 7 A_HandReady(); WFNC B 1 A_HandReady(); Wait;
		WFNC C 7 A_HandReady(); WFNC C 1 A_HandReady(); Wait;
		WFNC D 7 A_HandReady(); WFNC D 1 A_HandReady(); Wait;
		WFNC E 7 A_HandReady(); WFNC E 1 A_HandReady(); Wait;
		WFNC F 7 A_HandReady(); WFNC F 1 A_HandReady(); Wait;
		WFNC G 7 A_HandReady(); WFNC G 1 A_HandReady(); Wait;
		WFNC H 7 A_HandReady(); WFNC H 1 A_HandReady(); Wait;
		WFNC I 7 A_HandReady(); WFNC I 1 A_HandReady(); Wait;
		WFNC J 7 A_HandReady(); WFNC J 1 A_HandReady(); Wait;
		WFNC K 7 A_HandReady(); WFNC K 1 A_HandReady(); Wait;
		WFNC L 7 A_HandReady(); WFNC L 1 A_HandReady(); Wait;
		WFNC M 7 A_HandReady(); WFNC M 1 A_HandReady(); Wait;
		WFNC N 7 A_HandReady(); WFNC N 1 A_HandReady(); Wait;
		WFNC O 7 A_HandReady(); WFNC O 1 A_HandReady(); Wait;
		WFNC P 7 A_HandReady(); WFNC P 1 A_HandReady(); Wait;
		WFNC Q 7 A_HandReady(); WFNC Q 1 A_HandReady(); Wait;
		WFNC R 7 A_HandReady(); WFNC R 1 A_HandReady(); Wait;
		WFNC S 7 A_HandReady(); WFNC S 1 A_HandReady(); Wait;
		WFNC T 7 A_HandReady(); WFNC T 1 A_HandReady(); Wait;
		WFNC U 7 A_HandReady(); WFNC U 1 A_HandReady(); Wait;
		WFNC V 7 A_HandReady(); WFNC V 1 A_HandReady(); Wait;
		WFNC W 7 A_HandReady(); WFNC W 1 A_HandReady(); Wait;
		WFNC X 7 A_HandReady(); WFNC X 1 A_HandReady(); Wait;
		WFNC Y 7 A_HandReady(); WFNC Y 1 A_HandReady(); Wait;
		WFNC Z 7 A_HandReady(); WFNC Z 1 A_HandReady(); Wait;
		WFND A 7 A_HandReady(); WFND A 1 A_HandReady(); Wait;
		WFND B 7 A_HandReady(); WFND B 1 A_HandReady(); Wait;
		WFND C 7 A_HandReady(); WFND C 1 A_HandReady(); Wait;
		WFND D 7 A_HandReady(); WFND D 1 A_HandReady(); Wait;
		WFND E 7 A_HandReady(); WFND E 1 A_HandReady(); Wait;
		WFND F 7 A_HandReady(); WFND F 1 A_HandReady(); Wait;
		WFND G 7 A_HandReady(); WFND G 1 A_HandReady(); Wait;
		WFND H 7 A_HandReady(); WFND H 1 A_HandReady(); Wait;
		WFND I 7 A_HandReady(); WFND I 1 A_HandReady(); Wait;
		WFND J 7 A_HandReady(); WFND J 1 A_HandReady(); Wait;
		WFND K 7 A_HandReady(); WFND K 1 A_HandReady(); Wait;
		WFND L 7 A_HandReady(); WFND L 1 A_HandReady(); Wait;
		WFND M 7 A_HandReady(); WFND M 1 A_HandReady(); Wait;
		WFND N 7 A_HandReady(); WFND N 1 A_HandReady(); Wait;
		WFND O 7 A_HandReady(); WFND O 1 A_HandReady(); Wait;
		WFND P 7 A_HandReady(); WFND P 1 A_HandReady(); Wait;
		WFND Q 7 A_HandReady(); WFND Q 1 A_HandReady(); Wait;
		WFND R 7 A_HandReady(); WFND R 1 A_HandReady(); Wait;
		WFND S 7 A_HandReady(); WFND S 1 A_HandReady(); Wait;
		WFND T 7 A_HandReady(); WFND T 1 A_HandReady(); Wait;
		WFND U 7 A_HandReady(); WFND U 1 A_HandReady(); Wait;
		WFNA A 3 A_HandReady(); WFNA A 1 A_HandReady(); Wait;
		WFNA B 3 A_HandReady(); WFNA B 1 A_HandReady(); Wait;
		WFNA C 3 A_HandReady(); WFNA C 1 A_HandReady(); Wait;
		WFNA D 3 A_HandReady(); WFNA D 1 A_HandReady(); Wait;
		WFNA E 3 A_HandReady(); WFNA E 1 A_HandReady(); Wait;
		WFNA F 3 A_HandReady(); WFNA F 1 A_HandReady(); Wait;
		WFNA G 3 A_HandReady(); WFNA G 1 A_HandReady(); Wait;
		WFNA H 3 A_HandReady(); WFNA H 1 A_HandReady(); Wait;
		WFNA I 3 A_HandReady(); WFNA I 1 A_HandReady(); Wait;
		WFNA J 3 A_HandReady(); WFNA J 1 A_HandReady(); Wait;
		WFNA K 3 A_HandReady(); WFNA K 1 A_HandReady(); Wait;
		WFNA L 3 A_HandReady(); WFNA L 1 A_HandReady(); Wait;
		WFNA M 3 A_HandReady(); WFNA M 1 A_HandReady(); Wait;
		WFNA N 3 A_HandReady(); WFNA N 1 A_HandReady(); Wait;
		WFNA O 3 A_HandReady(); WFNA O 1 A_HandReady(); Wait;
		WFNA P 3 A_HandReady(); WFNA P 1 A_HandReady(); Wait;
		WFNA Q 3 A_HandReady(); WFNA Q 1 A_HandReady(); Wait;
		WFNA R 3 A_HandReady(); WFNA R 1 A_HandReady(); Wait;
		WFNA S 3 A_HandReady(); WFNA S 1 A_HandReady(); Wait;
		WFNA T 3 A_HandReady(); WFNA T 1 A_HandReady(); Wait;
		WFNA U 3 A_HandReady(); WFNA U 1 A_HandReady(); Wait;
		WFNA V 3 A_HandReady(); WFNA V 1 A_HandReady(); Wait;
		WFNA W 3 A_HandReady(); WFNA W 1 A_HandReady(); Wait;
		WFNA X 3 A_HandReady(); WFNA X 1 A_HandReady(); Wait;
		WFNA Y 3 A_HandReady(); WFNA Y 1 A_HandReady(); Wait;
		WFNA Z 3 A_HandReady(); WFNA Z 1 A_HandReady(); Wait;
		WFNB A 3 A_HandReady(); WFNB A 1 A_HandReady(); Wait;
		WFNB B 3 A_HandReady(); WFNB B 1 A_HandReady(); Wait;
		WFNB C 3 A_HandReady(); WFNB C 1 A_HandReady(); Wait;
		WFNB D 3 A_HandReady(); WFNB D 1 A_HandReady(); Wait;
		WFNB E 3 A_HandReady(); WFNB E 1 A_HandReady(); Wait;
		WFNB F 3 A_HandReady(); WFNB F 1 A_HandReady(); Wait;
		WFNB G 3 A_HandReady(); WFNB G 1 A_HandReady(); Wait;
		WFNB H 3 A_HandReady(); WFNB H 1 A_HandReady(); Wait;
		WFNB I 3 A_HandReady(); WFNB I 1 A_HandReady(); Wait;
		WFNB J 3 A_HandReady(); WFNB J 1 A_HandReady(); Wait;
		WFNB K 3 A_HandReady(); WFNB K 1 A_HandReady(); Wait;
		WFNB L 3 A_HandReady(); WFNB L 1 A_HandReady(); Wait;
		WFNB M 3 A_HandReady(); WFNB M 1 A_HandReady(); Wait;
		WFNB N 3 A_HandReady(); WFNB N 1 A_HandReady(); Wait;
		WFNB O 3 A_HandReady(); WFNB O 1 A_HandReady(); Wait;
		WFNB P 3 A_HandReady(); WFNB P 1 A_HandReady(); Wait;
		WFNB Q 3 A_HandReady(); WFNB Q 1 A_HandReady(); Wait;
		WFNB R 3 A_HandReady(); WFNB R 1 A_HandReady(); Wait;
		WFNB S 3 A_HandReady(); WFNB S 1 A_HandReady(); Wait;
		WFNB T 3 A_HandReady(); WFNB T 1 A_HandReady(); Wait;
		WFNB U 3 A_HandReady(); WFNB U 1 A_HandReady(); Wait;
		WFNB V 3 A_HandReady(); WFNB V 1 A_HandReady(); Wait;
		WFNB W 3 A_HandReady(); WFNB W 1 A_HandReady(); Wait;
		WFNB X 3 A_HandReady(); WFNB X 1 A_HandReady(); Wait;
		WFNB Y 3 A_HandReady(); WFNB Y 1 A_HandReady(); Wait;
		WFNB Z 3 A_HandReady(); WFNB Z 1 A_HandReady(); Wait;
		WFNC A 3 A_HandReady(); WFNC A 1 A_HandReady(); Wait;
		WFNC B 3 A_HandReady(); WFNC B 1 A_HandReady(); Wait;
		WFNC C 3 A_HandReady(); WFNC C 1 A_HandReady(); Wait;
		WFNC D 3 A_HandReady(); WFNC D 1 A_HandReady(); Wait;
		WFNC E 3 A_HandReady(); WFNC E 1 A_HandReady(); Wait;
		WFNC F 3 A_HandReady(); WFNC F 1 A_HandReady(); Wait;
		WFNC G 3 A_HandReady(); WFNC G 1 A_HandReady(); Wait;
		WFNC H 3 A_HandReady(); WFNC H 1 A_HandReady(); Wait;
		WFNC I 3 A_HandReady(); WFNC I 1 A_HandReady(); Wait;
		WFNC J 3 A_HandReady(); WFNC J 1 A_HandReady(); Wait;
		WFNC K 3 A_HandReady(); WFNC K 1 A_HandReady(); Wait;
		WFNC L 3 A_HandReady(); WFNC L 1 A_HandReady(); Wait;
		WFNC M 3 A_HandReady(); WFNC M 1 A_HandReady(); Wait;
		WFNC N 3 A_HandReady(); WFNC N 1 A_HandReady(); Wait;
		WFNC O 3 A_HandReady(); WFNC O 1 A_HandReady(); Wait;
		WFNC P 3 A_HandReady(); WFNC P 1 A_HandReady(); Wait;
		WFNC Q 3 A_HandReady(); WFNC Q 1 A_HandReady(); Wait;
		WFNC R 3 A_HandReady(); WFNC R 1 A_HandReady(); Wait;
		WFNC S 3 A_HandReady(); WFNC S 1 A_HandReady(); Wait;
		WFNC T 3 A_HandReady(); WFNC T 1 A_HandReady(); Wait;
		WFNC U 3 A_HandReady(); WFNC U 1 A_HandReady(); Wait;
		WFNC V 3 A_HandReady(); WFNC V 1 A_HandReady(); Wait;
		WFNC W 3 A_HandReady(); WFNC W 1 A_HandReady(); Wait;
		WFNC X 3 A_HandReady(); WFNC X 1 A_HandReady(); Wait;
		WFNC Y 3 A_HandReady(); WFNC Y 1 A_HandReady(); Wait;
		WFNC Z 3 A_HandReady(); WFNC Z 1 A_HandReady(); Wait;
		WFND A 3 A_HandReady(); WFND A 1 A_HandReady(); Wait;
		WFND B 3 A_HandReady(); WFND B 1 A_HandReady(); Wait;
		WFND C 3 A_HandReady(); WFND C 1 A_HandReady(); Wait;
		WFND D 3 A_HandReady(); WFND D 1 A_HandReady(); Wait;
		WFND E 3 A_HandReady(); WFND E 1 A_HandReady(); Wait;
		WFND F 3 A_HandReady(); WFND F 1 A_HandReady(); Wait;
		WFND G 3 A_HandReady(); WFND G 1 A_HandReady(); Wait;
		WFND H 3 A_HandReady(); WFND H 1 A_HandReady(); Wait;
		WFND I 3 A_HandReady(); WFND I 1 A_HandReady(); Wait;
		WFND J 3 A_HandReady(); WFND J 1 A_HandReady(); Wait;
		WFND K 3 A_HandReady(); WFND K 1 A_HandReady(); Wait;
		WFND L 3 A_HandReady(); WFND L 1 A_HandReady(); Wait;
		WFND M 3 A_HandReady(); WFND M 1 A_HandReady(); Wait;
		WFND N 3 A_HandReady(); WFND N 1 A_HandReady(); Wait;
		WFND O 3 A_HandReady(); WFND O 1 A_HandReady(); Wait;
		WFND P 3 A_HandReady(); WFND P 1 A_HandReady(); Wait;
		WFND Q 3 A_HandReady(); WFND Q 1 A_HandReady(); Wait;
		WFND R 3 A_HandReady(); WFND R 1 A_HandReady(); Wait;
		WFND S 3 A_HandReady(); WFND S 1 A_HandReady(); Wait;
		WFND T 3 A_HandReady(); WFND T 1 A_HandReady(); Wait;
		WFND U 3 A_HandReady(); WFND U 1 A_HandReady(); Wait;
		WFNA A 26 A_HandReady(); WFNA A 1 A_HandReady(); Wait;
		WFNA B 26 A_HandReady(); WFNA B 1 A_HandReady(); Wait;
		WFNA C 26 A_HandReady(); WFNA C 1 A_HandReady(); Wait;
		WFNA D 26 A_HandReady(); WFNA D 1 A_HandReady(); Wait;
		WFPA A 7 A_HandReady(); WFPA A 1 A_HandReady(); Wait;
		WFPA B 7 A_HandReady(); WFPA B 1 A_HandReady(); Wait;
		WFPA C 7 A_HandReady(); WFPA C 1 A_HandReady(); Wait;
		WFPA D 7 A_HandReady(); WFPA D 1 A_HandReady(); Wait;
		WFPA E 7 A_HandReady(); WFPA E 1 A_HandReady(); Wait;
		WFPA F 7 A_HandReady(); WFPA F 1 A_HandReady(); Wait;
		WFPA G 7 A_HandReady(); WFPA G 1 A_HandReady(); Wait;
		WFPA H 7 A_HandReady(); WFPA H 1 A_HandReady(); Wait;
		WFPA I 7 A_HandReady(); WFPA I 1 A_HandReady(); Wait;
		WFPA J 7 A_HandReady(); WFPA J 1 A_HandReady(); Wait;
		WFPA K 7 A_HandReady(); WFPA K 1 A_HandReady(); Wait;
		WFPA L 7 A_HandReady(); WFPA L 1 A_HandReady(); Wait;
		WFPA M 7 A_HandReady(); WFPA M 1 A_HandReady(); Wait;
		WFPA N 7 A_HandReady(); WFPA N 1 A_HandReady(); Wait;
		WFPA O 7 A_HandReady(); WFPA O 1 A_HandReady(); Wait;
		WFPA P 7 A_HandReady(); WFPA P 1 A_HandReady(); Wait;
		WFPA Q 7 A_HandReady(); WFPA Q 1 A_HandReady(); Wait;
		WFPA R 7 A_HandReady(); WFPA R 1 A_HandReady(); Wait;
		WFPA S 7 A_HandReady(); WFPA S 1 A_HandReady(); Wait;
		WFPA T 7 A_HandReady(); WFPA T 1 A_HandReady(); Wait;
		WFPA U 7 A_HandReady(); WFPA U 1 A_HandReady(); Wait;
		WFPA V 7 A_HandReady(); WFPA V 1 A_HandReady(); Wait;
		WFPA W 7 A_HandReady(); WFPA W 1 A_HandReady(); Wait;
		WFPA X 7 A_HandReady(); WFPA X 1 A_HandReady(); Wait;
		WFPA Y 7 A_HandReady(); WFPA Y 1 A_HandReady(); Wait;
		WFPA Z 7 A_HandReady(); WFPA Z 1 A_HandReady(); Wait;
		WFPB A 7 A_HandReady(); WFPB A 1 A_HandReady(); Wait;
		WFPB B 7 A_HandReady(); WFPB B 1 A_HandReady(); Wait;
		WFPB C 7 A_HandReady(); WFPB C 1 A_HandReady(); Wait;
		WFPB D 7 A_HandReady(); WFPB D 1 A_HandReady(); Wait;
		WFPB E 7 A_HandReady(); WFPB E 1 A_HandReady(); Wait;
		WFPB F 7 A_HandReady(); WFPB F 1 A_HandReady(); Wait;
		WFPB G 7 A_HandReady(); WFPB G 1 A_HandReady(); Wait;
		WFPB H 7 A_HandReady(); WFPB H 1 A_HandReady(); Wait;
		WFPB I 7 A_HandReady(); WFPB I 1 A_HandReady(); Wait;
		WFPB J 7 A_HandReady(); WFPB J 1 A_HandReady(); Wait;
		WFPB K 7 A_HandReady(); WFPB K 1 A_HandReady(); Wait;
		WFPB L 7 A_HandReady(); WFPB L 1 A_HandReady(); Wait;
		WFPB M 7 A_HandReady(); WFPB M 1 A_HandReady(); Wait;
		WFPB N 7 A_HandReady(); WFPB N 1 A_HandReady(); Wait;
		WFPB O 7 A_HandReady(); WFPB O 1 A_HandReady(); Wait;
		WFPB P 7 A_HandReady(); WFPB P 1 A_HandReady(); Wait;
		WFPB Q 7 A_HandReady(); WFPB Q 1 A_HandReady(); Wait;
		WFPB R 7 A_HandReady(); WFPB R 1 A_HandReady(); Wait;
		WFPB S 7 A_HandReady(); WFPB S 1 A_HandReady(); Wait;
		WFPB T 7 A_HandReady(); WFPB T 1 A_HandReady(); Wait;
		WFPB U 7 A_HandReady(); WFPB U 1 A_HandReady(); Wait;
		WFPB V 7 A_HandReady(); WFPB V 1 A_HandReady(); Wait;
		WFPB W 7 A_HandReady(); WFPB W 1 A_HandReady(); Wait;
		WFPB X 7 A_HandReady(); WFPB X 1 A_HandReady(); Wait;
		WFPB Y 7 A_HandReady(); WFPB Y 1 A_HandReady(); Wait;
		WFPB Z 7 A_HandReady(); WFPB Z 1 A_HandReady(); Wait;
		WFPC A 7 A_HandReady(); WFPC A 1 A_HandReady(); Wait;
		WFPC B 7 A_HandReady(); WFPC B 1 A_HandReady(); Wait;
		WFPC C 7 A_HandReady(); WFPC C 1 A_HandReady(); Wait;
		WFPC D 7 A_HandReady(); WFPC D 1 A_HandReady(); Wait;
		WFPC E 7 A_HandReady(); WFPC E 1 A_HandReady(); Wait;
		WFPC F 7 A_HandReady(); WFPC F 1 A_HandReady(); Wait;
		WFPC G 7 A_HandReady(); WFPC G 1 A_HandReady(); Wait;
		WFPC H 7 A_HandReady(); WFPC H 1 A_HandReady(); Wait;
		WFPC I 7 A_HandReady(); WFPC I 1 A_HandReady(); Wait;
		WFPC J 7 A_HandReady(); WFPC J 1 A_HandReady(); Wait;
		WFPC K 7 A_HandReady(); WFPC K 1 A_HandReady(); Wait;
		WFPC L 7 A_HandReady(); WFPC L 1 A_HandReady(); Wait;
		WFPC M 7 A_HandReady(); WFPC M 1 A_HandReady(); Wait;
		WFPC N 7 A_HandReady(); WFPC N 1 A_HandReady(); Wait;
		WFPC O 7 A_HandReady(); WFPC O 1 A_HandReady(); Wait;
		WFPC P 7 A_HandReady(); WFPC P 1 A_HandReady(); Wait;
		WFPC Q 7 A_HandReady(); WFPC Q 1 A_HandReady(); Wait;
		WFPC R 7 A_HandReady(); WFPC R 1 A_HandReady(); Wait;
		WFPC S 7 A_HandReady(); WFPC S 1 A_HandReady(); Wait;
		WFPC T 7 A_HandReady(); WFPC T 1 A_HandReady(); Wait;
		WFPC U 7 A_HandReady(); WFPC U 1 A_HandReady(); Wait;
		WFPC V 7 A_HandReady(); WFPC V 1 A_HandReady(); Wait;
		WFPC W 7 A_HandReady(); WFPC W 1 A_HandReady(); Wait;
		WFPC X 7 A_HandReady(); WFPC X 1 A_HandReady(); Wait;
		WFPC Y 7 A_HandReady(); WFPC Y 1 A_HandReady(); Wait;
		WFPC Z 7 A_HandReady(); WFPC Z 1 A_HandReady(); Wait;
		WFPD A 7 A_HandReady(); WFPD A 1 A_HandReady(); Wait;
		WFPD B 7 A_HandReady(); WFPD B 1 A_HandReady(); Wait;
		WFPD C 7 A_HandReady(); WFPD C 1 A_HandReady(); Wait;
		WFPD D 7 A_HandReady(); WFPD D 1 A_HandReady(); Wait;
		WFPD E 7 A_HandReady(); WFPD E 1 A_HandReady(); Wait;
		WFPD F 7 A_HandReady(); WFPD F 1 A_HandReady(); Wait;
		WFPD G 7 A_HandReady(); WFPD G 1 A_HandReady(); Wait;
		WFPD H 7 A_HandReady(); WFPD H 1 A_HandReady(); Wait;
		WFPD I 7 A_HandReady(); WFPD I 1 A_HandReady(); Wait;
		WFPD J 7 A_HandReady(); WFPD J 1 A_HandReady(); Wait;
		WFPD K 7 A_HandReady(); WFPD K 1 A_HandReady(); Wait;
		WFPD L 7 A_HandReady(); WFPD L 1 A_HandReady(); Wait;
		WFPD M 7 A_HandReady(); WFPD M 1 A_HandReady(); Wait;
		WFPD N 7 A_HandReady(); WFPD N 1 A_HandReady(); Wait;
		WFPD O 7 A_HandReady(); WFPD O 1 A_HandReady(); Wait;
		WFPD P 7 A_HandReady(); WFPD P 1 A_HandReady(); Wait;
		WFPD Q 7 A_HandReady(); WFPD Q 1 A_HandReady(); Wait;
		WFPD R 7 A_HandReady(); WFPD R 1 A_HandReady(); Wait;
		WFPD S 7 A_HandReady(); WFPD S 1 A_HandReady(); Wait;
		WFPD T 7 A_HandReady(); WFPD T 1 A_HandReady(); Wait;
		WFPD U 7 A_HandReady(); WFPD U 1 A_HandReady(); Wait;
		WFPA A 3 A_HandReady(); WFPA A 1 A_HandReady(); Wait;
		WFPA B 3 A_HandReady(); WFPA B 1 A_HandReady(); Wait;
		WFPA C 3 A_HandReady(); WFPA C 1 A_HandReady(); Wait;
		WFPA D 3 A_HandReady(); WFPA D 1 A_HandReady(); Wait;
		WFPA E 3 A_HandReady(); WFPA E 1 A_HandReady(); Wait;
		WFPA F 3 A_HandReady(); WFPA F 1 A_HandReady(); Wait;
		WFPA G 3 A_HandReady(); WFPA G 1 A_HandReady(); Wait;
		WFPA H 3 A_HandReady(); WFPA H 1 A_HandReady(); Wait;
		WFPA I 3 A_HandReady(); WFPA I 1 A_HandReady(); Wait;
		WFPA J 3 A_HandReady(); WFPA J 1 A_HandReady(); Wait;
		WFPA K 3 A_HandReady(); WFPA K 1 A_HandReady(); Wait;
		WFPA L 3 A_HandReady(); WFPA L 1 A_HandReady(); Wait;
		WFPA M 3 A_HandReady(); WFPA M 1 A_HandReady(); Wait;
		WFPA N 3 A_HandReady(); WFPA N 1 A_HandReady(); Wait;
		WFPA O 3 A_HandReady(); WFPA O 1 A_HandReady(); Wait;
		WFPA P 3 A_HandReady(); WFPA P 1 A_HandReady(); Wait;
		WFPA Q 3 A_HandReady(); WFPA Q 1 A_HandReady(); Wait;
		WFPA R 3 A_HandReady(); WFPA R 1 A_HandReady(); Wait;
		WFPA S 3 A_HandReady(); WFPA S 1 A_HandReady(); Wait;
		WFPA T 3 A_HandReady(); WFPA T 1 A_HandReady(); Wait;
		WFPA U 3 A_HandReady(); WFPA U 1 A_HandReady(); Wait;
		WFPA V 3 A_HandReady(); WFPA V 1 A_HandReady(); Wait;
		WFPA W 3 A_HandReady(); WFPA W 1 A_HandReady(); Wait;
		WFPA X 3 A_HandReady(); WFPA X 1 A_HandReady(); Wait;
		WFPA Y 3 A_HandReady(); WFPA Y 1 A_HandReady(); Wait;
		WFPA Z 3 A_HandReady(); WFPA Z 1 A_HandReady(); Wait;
		WFPB A 3 A_HandReady(); WFPB A 1 A_HandReady(); Wait;
		WFPB B 3 A_HandReady(); WFPB B 1 A_HandReady(); Wait;
		WFPB C 3 A_HandReady(); WFPB C 1 A_HandReady(); Wait;
		WFPB D 3 A_HandReady(); WFPB D 1 A_HandReady(); Wait;
		WFPB E 3 A_HandReady(); WFPB E 1 A_HandReady(); Wait;
		WFPB F 3 A_HandReady(); WFPB F 1 A_HandReady(); Wait;
		WFPB G 3 A_HandReady(); WFPB G 1 A_HandReady(); Wait;
		WFPB H 3 A_HandReady(); WFPB H 1 A_HandReady(); Wait;
		WFPB I 3 A_HandReady(); WFPB I 1 A_HandReady(); Wait;
		WFPB J 3 A_HandReady(); WFPB J 1 A_HandReady(); Wait;
		WFPB K 3 A_HandReady(); WFPB K 1 A_HandReady(); Wait;
		WFPB L 3 A_HandReady(); WFPB L 1 A_HandReady(); Wait;
		WFPB M 3 A_HandReady(); WFPB M 1 A_HandReady(); Wait;
		WFPB N 3 A_HandReady(); WFPB N 1 A_HandReady(); Wait;
		WFPB O 3 A_HandReady(); WFPB O 1 A_HandReady(); Wait;
		WFPB P 3 A_HandReady(); WFPB P 1 A_HandReady(); Wait;
		WFPB Q 3 A_HandReady(); WFPB Q 1 A_HandReady(); Wait;
		WFPB R 3 A_HandReady(); WFPB R 1 A_HandReady(); Wait;
		WFPB S 3 A_HandReady(); WFPB S 1 A_HandReady(); Wait;
		WFPB T 3 A_HandReady(); WFPB T 1 A_HandReady(); Wait;
		WFPB U 3 A_HandReady(); WFPB U 1 A_HandReady(); Wait;
		WFPB V 3 A_HandReady(); WFPB V 1 A_HandReady(); Wait;
		WFPB W 3 A_HandReady(); WFPB W 1 A_HandReady(); Wait;
		WFPB X 3 A_HandReady(); WFPB X 1 A_HandReady(); Wait;
		WFPB Y 3 A_HandReady(); WFPB Y 1 A_HandReady(); Wait;
		WFPB Z 3 A_HandReady(); WFPB Z 1 A_HandReady(); Wait;
		WFPC A 3 A_HandReady(); WFPC A 1 A_HandReady(); Wait;
		WFPC B 3 A_HandReady(); WFPC B 1 A_HandReady(); Wait;
		WFPC C 3 A_HandReady(); WFPC C 1 A_HandReady(); Wait;
		WFPC D 3 A_HandReady(); WFPC D 1 A_HandReady(); Wait;
		WFPC E 3 A_HandReady(); WFPC E 1 A_HandReady(); Wait;
		WFPC F 3 A_HandReady(); WFPC F 1 A_HandReady(); Wait;
		WFPC G 3 A_HandReady(); WFPC G 1 A_HandReady(); Wait;
		WFPC H 3 A_HandReady(); WFPC H 1 A_HandReady(); Wait;
		WFPC I 3 A_HandReady(); WFPC I 1 A_HandReady(); Wait;
		WFPC J 3 A_HandReady(); WFPC J 1 A_HandReady(); Wait;
		WFPC K 3 A_HandReady(); WFPC K 1 A_HandReady(); Wait;
		WFPC L 3 A_HandReady(); WFPC L 1 A_HandReady(); Wait;
		WFPC M 3 A_HandReady(); WFPC M 1 A_HandReady(); Wait;
		WFPC N 3 A_HandReady(); WFPC N 1 A_HandReady(); Wait;
		WFPC O 3 A_HandReady(); WFPC O 1 A_HandReady(); Wait;
		WFPC P 3 A_HandReady(); WFPC P 1 A_HandReady(); Wait;
		WFPC Q 3 A_HandReady(); WFPC Q 1 A_HandReady(); Wait;
		WFPC R 3 A_HandReady(); WFPC R 1 A_HandReady(); Wait;
		WFPC S 3 A_HandReady(); WFPC S 1 A_HandReady(); Wait;
		WFPC T 3 A_HandReady(); WFPC T 1 A_HandReady(); Wait;
		WFPC U 3 A_HandReady(); WFPC U 1 A_HandReady(); Wait;
		WFPC V 3 A_HandReady(); WFPC V 1 A_HandReady(); Wait;
		WFPC W 3 A_HandReady(); WFPC W 1 A_HandReady(); Wait;
		WFPC X 3 A_HandReady(); WFPC X 1 A_HandReady(); Wait;
		WFPC Y 3 A_HandReady(); WFPC Y 1 A_HandReady(); Wait;
		WFPC Z 3 A_HandReady(); WFPC Z 1 A_HandReady(); Wait;
		WFPD A 3 A_HandReady(); WFPD A 1 A_HandReady(); Wait;
		WFPD B 3 A_HandReady(); WFPD B 1 A_HandReady(); Wait;
		WFPD C 3 A_HandReady(); WFPD C 1 A_HandReady(); Wait;
		WFPD D 3 A_HandReady(); WFPD D 1 A_HandReady(); Wait;
		WFPD E 3 A_HandReady(); WFPD E 1 A_HandReady(); Wait;
		WFPD F 3 A_HandReady(); WFPD F 1 A_HandReady(); Wait;
		WFPD G 3 A_HandReady(); WFPD G 1 A_HandReady(); Wait;
		WFPD H 3 A_HandReady(); WFPD H 1 A_HandReady(); Wait;
		WFPD I 3 A_HandReady(); WFPD I 1 A_HandReady(); Wait;
		WFPD J 3 A_HandReady(); WFPD J 1 A_HandReady(); Wait;
		WFPD K 3 A_HandReady(); WFPD K 1 A_HandReady(); Wait;
		WFPD L 3 A_HandReady(); WFPD L 1 A_HandReady(); Wait;
		WFPD M 3 A_HandReady(); WFPD M 1 A_HandReady(); Wait;
		WFPD N 3 A_HandReady(); WFPD N 1 A_HandReady(); Wait;
		WFPD O 3 A_HandReady(); WFPD O 1 A_HandReady(); Wait;
		WFPD P 3 A_HandReady(); WFPD P 1 A_HandReady(); Wait;
		WFPD Q 3 A_HandReady(); WFPD Q 1 A_HandReady(); Wait;
		WFPD R 3 A_HandReady(); WFPD R 1 A_HandReady(); Wait;
		WFPD S 3 A_HandReady(); WFPD S 1 A_HandReady(); Wait;
		WFPD T 3 A_HandReady(); WFPD T 1 A_HandReady(); Wait;
		WFPD U 3 A_HandReady(); WFPD U 1 A_HandReady(); Wait;
		WFPA A 26 A_HandReady(); WFPA A 1 A_HandReady(); Wait;
		WFPA B 26 A_HandReady(); WFPA B 1 A_HandReady(); Wait;
		WFPA C 26 A_HandReady(); WFPA C 1 A_HandReady(); Wait;
		WFPA D 26 A_HandReady(); WFPA D 1 A_HandReady(); Wait;
		WFQA A 7 A_HandReady(); WFQA A 1 A_HandReady(); Wait;
		WFQA B 7 A_HandReady(); WFQA B 1 A_HandReady(); Wait;
		WFQA C 7 A_HandReady(); WFQA C 1 A_HandReady(); Wait;
		WFQA D 7 A_HandReady(); WFQA D 1 A_HandReady(); Wait;
		WFQA E 7 A_HandReady(); WFQA E 1 A_HandReady(); Wait;
		WFQA F 7 A_HandReady(); WFQA F 1 A_HandReady(); Wait;
		WFQA G 7 A_HandReady(); WFQA G 1 A_HandReady(); Wait;
		WFQA H 7 A_HandReady(); WFQA H 1 A_HandReady(); Wait;
		WFQA I 7 A_HandReady(); WFQA I 1 A_HandReady(); Wait;
		WFQA J 7 A_HandReady(); WFQA J 1 A_HandReady(); Wait;
		WFQA K 7 A_HandReady(); WFQA K 1 A_HandReady(); Wait;
		WFQA L 7 A_HandReady(); WFQA L 1 A_HandReady(); Wait;
		WFQA M 7 A_HandReady(); WFQA M 1 A_HandReady(); Wait;
		WFQA N 7 A_HandReady(); WFQA N 1 A_HandReady(); Wait;
		WFQA O 7 A_HandReady(); WFQA O 1 A_HandReady(); Wait;
		WFQA P 7 A_HandReady(); WFQA P 1 A_HandReady(); Wait;
		WFQA Q 7 A_HandReady(); WFQA Q 1 A_HandReady(); Wait;
		WFQA R 7 A_HandReady(); WFQA R 1 A_HandReady(); Wait;
		WFQA S 7 A_HandReady(); WFQA S 1 A_HandReady(); Wait;
		WFQA T 7 A_HandReady(); WFQA T 1 A_HandReady(); Wait;
		WFQA U 7 A_HandReady(); WFQA U 1 A_HandReady(); Wait;
		WFQA V 7 A_HandReady(); WFQA V 1 A_HandReady(); Wait;
		WFQA W 7 A_HandReady(); WFQA W 1 A_HandReady(); Wait;
		WFQA X 7 A_HandReady(); WFQA X 1 A_HandReady(); Wait;
		WFQA Y 7 A_HandReady(); WFQA Y 1 A_HandReady(); Wait;
		WFQA Z 7 A_HandReady(); WFQA Z 1 A_HandReady(); Wait;
		WFQB A 7 A_HandReady(); WFQB A 1 A_HandReady(); Wait;
		WFQB B 7 A_HandReady(); WFQB B 1 A_HandReady(); Wait;
		WFQB C 7 A_HandReady(); WFQB C 1 A_HandReady(); Wait;
		WFQB D 7 A_HandReady(); WFQB D 1 A_HandReady(); Wait;
		WFQB E 7 A_HandReady(); WFQB E 1 A_HandReady(); Wait;
		WFQB F 7 A_HandReady(); WFQB F 1 A_HandReady(); Wait;
		WFQB G 7 A_HandReady(); WFQB G 1 A_HandReady(); Wait;
		WFQB H 7 A_HandReady(); WFQB H 1 A_HandReady(); Wait;
		WFQB I 7 A_HandReady(); WFQB I 1 A_HandReady(); Wait;
		WFQB J 7 A_HandReady(); WFQB J 1 A_HandReady(); Wait;
		WFQB K 7 A_HandReady(); WFQB K 1 A_HandReady(); Wait;
		WFQB L 7 A_HandReady(); WFQB L 1 A_HandReady(); Wait;
		WFQB M 7 A_HandReady(); WFQB M 1 A_HandReady(); Wait;
		WFQB N 7 A_HandReady(); WFQB N 1 A_HandReady(); Wait;
		WFQB O 7 A_HandReady(); WFQB O 1 A_HandReady(); Wait;
		WFQB P 7 A_HandReady(); WFQB P 1 A_HandReady(); Wait;
		WFQB Q 7 A_HandReady(); WFQB Q 1 A_HandReady(); Wait;
		WFQB R 7 A_HandReady(); WFQB R 1 A_HandReady(); Wait;
		WFQB S 7 A_HandReady(); WFQB S 1 A_HandReady(); Wait;
		WFQB T 7 A_HandReady(); WFQB T 1 A_HandReady(); Wait;
		WFQB U 7 A_HandReady(); WFQB U 1 A_HandReady(); Wait;
		WFQB V 7 A_HandReady(); WFQB V 1 A_HandReady(); Wait;
		WFQB W 7 A_HandReady(); WFQB W 1 A_HandReady(); Wait;
		WFQB X 7 A_HandReady(); WFQB X 1 A_HandReady(); Wait;
		WFQB Y 7 A_HandReady(); WFQB Y 1 A_HandReady(); Wait;
		WFQB Z 7 A_HandReady(); WFQB Z 1 A_HandReady(); Wait;
		WFQC A 7 A_HandReady(); WFQC A 1 A_HandReady(); Wait;
		WFQC B 7 A_HandReady(); WFQC B 1 A_HandReady(); Wait;
		WFQC C 7 A_HandReady(); WFQC C 1 A_HandReady(); Wait;
		WFQC D 7 A_HandReady(); WFQC D 1 A_HandReady(); Wait;
		WFQC E 7 A_HandReady(); WFQC E 1 A_HandReady(); Wait;
		WFQC F 7 A_HandReady(); WFQC F 1 A_HandReady(); Wait;
		WFQC G 7 A_HandReady(); WFQC G 1 A_HandReady(); Wait;
		WFQC H 7 A_HandReady(); WFQC H 1 A_HandReady(); Wait;
		WFQC I 7 A_HandReady(); WFQC I 1 A_HandReady(); Wait;
		WFQC J 7 A_HandReady(); WFQC J 1 A_HandReady(); Wait;
		WFQC K 7 A_HandReady(); WFQC K 1 A_HandReady(); Wait;
		WFQC L 7 A_HandReady(); WFQC L 1 A_HandReady(); Wait;
		WFQC M 7 A_HandReady(); WFQC M 1 A_HandReady(); Wait;
		WFQC N 7 A_HandReady(); WFQC N 1 A_HandReady(); Wait;
		WFQC O 7 A_HandReady(); WFQC O 1 A_HandReady(); Wait;
		WFQC P 7 A_HandReady(); WFQC P 1 A_HandReady(); Wait;
		WFQC Q 7 A_HandReady(); WFQC Q 1 A_HandReady(); Wait;
		WFQC R 7 A_HandReady(); WFQC R 1 A_HandReady(); Wait;
		WFQC S 7 A_HandReady(); WFQC S 1 A_HandReady(); Wait;
		WFQC T 7 A_HandReady(); WFQC T 1 A_HandReady(); Wait;
		WFQC U 7 A_HandReady(); WFQC U 1 A_HandReady(); Wait;
		WFQC V 7 A_HandReady(); WFQC V 1 A_HandReady(); Wait;
		WFQC W 7 A_HandReady(); WFQC W 1 A_HandReady(); Wait;
		WFQC X 7 A_HandReady(); WFQC X 1 A_HandReady(); Wait;
		WFQC Y 7 A_HandReady(); WFQC Y 1 A_HandReady(); Wait;
		WFQC Z 7 A_HandReady(); WFQC Z 1 A_HandReady(); Wait;
		WFQD A 7 A_HandReady(); WFQD A 1 A_HandReady(); Wait;
		WFQD B 7 A_HandReady(); WFQD B 1 A_HandReady(); Wait;
		WFQD C 7 A_HandReady(); WFQD C 1 A_HandReady(); Wait;
		WFQD D 7 A_HandReady(); WFQD D 1 A_HandReady(); Wait;
		WFQD E 7 A_HandReady(); WFQD E 1 A_HandReady(); Wait;
		WFQD F 7 A_HandReady(); WFQD F 1 A_HandReady(); Wait;
		WFQD G 7 A_HandReady(); WFQD G 1 A_HandReady(); Wait;
		WFQD H 7 A_HandReady(); WFQD H 1 A_HandReady(); Wait;
		WFQD I 7 A_HandReady(); WFQD I 1 A_HandReady(); Wait;
		WFQD J 7 A_HandReady(); WFQD J 1 A_HandReady(); Wait;
		WFQD K 7 A_HandReady(); WFQD K 1 A_HandReady(); Wait;
		WFQD L 7 A_HandReady(); WFQD L 1 A_HandReady(); Wait;
		WFQD M 7 A_HandReady(); WFQD M 1 A_HandReady(); Wait;
		WFQD N 7 A_HandReady(); WFQD N 1 A_HandReady(); Wait;
		WFQD O 7 A_HandReady(); WFQD O 1 A_HandReady(); Wait;
		WFQD P 7 A_HandReady(); WFQD P 1 A_HandReady(); Wait;
		WFQD Q 7 A_HandReady(); WFQD Q 1 A_HandReady(); Wait;
		WFQD R 7 A_HandReady(); WFQD R 1 A_HandReady(); Wait;
		WFQD S 7 A_HandReady(); WFQD S 1 A_HandReady(); Wait;
		WFQD T 7 A_HandReady(); WFQD T 1 A_HandReady(); Wait;
		WFQD U 7 A_HandReady(); WFQD U 1 A_HandReady(); Wait;
		WFQA A 3 A_HandReady(); WFQA A 1 A_HandReady(); Wait;
		WFQA B 3 A_HandReady(); WFQA B 1 A_HandReady(); Wait;
		WFQA C 3 A_HandReady(); WFQA C 1 A_HandReady(); Wait;
		WFQA D 3 A_HandReady(); WFQA D 1 A_HandReady(); Wait;
		WFQA E 3 A_HandReady(); WFQA E 1 A_HandReady(); Wait;
		WFQA F 3 A_HandReady(); WFQA F 1 A_HandReady(); Wait;
		WFQA G 3 A_HandReady(); WFQA G 1 A_HandReady(); Wait;
		WFQA H 3 A_HandReady(); WFQA H 1 A_HandReady(); Wait;
		WFQA I 3 A_HandReady(); WFQA I 1 A_HandReady(); Wait;
		WFQA J 3 A_HandReady(); WFQA J 1 A_HandReady(); Wait;
		WFQA K 3 A_HandReady(); WFQA K 1 A_HandReady(); Wait;
		WFQA L 3 A_HandReady(); WFQA L 1 A_HandReady(); Wait;
		WFQA M 3 A_HandReady(); WFQA M 1 A_HandReady(); Wait;
		WFQA N 3 A_HandReady(); WFQA N 1 A_HandReady(); Wait;
		WFQA O 3 A_HandReady(); WFQA O 1 A_HandReady(); Wait;
		WFQA P 3 A_HandReady(); WFQA P 1 A_HandReady(); Wait;
		WFQA Q 3 A_HandReady(); WFQA Q 1 A_HandReady(); Wait;
		WFQA R 3 A_HandReady(); WFQA R 1 A_HandReady(); Wait;
		WFQA S 3 A_HandReady(); WFQA S 1 A_HandReady(); Wait;
		WFQA T 3 A_HandReady(); WFQA T 1 A_HandReady(); Wait;
		WFQA U 3 A_HandReady(); WFQA U 1 A_HandReady(); Wait;
		WFQA V 3 A_HandReady(); WFQA V 1 A_HandReady(); Wait;
		WFQA W 3 A_HandReady(); WFQA W 1 A_HandReady(); Wait;
		WFQA X 3 A_HandReady(); WFQA X 1 A_HandReady(); Wait;
		WFQA Y 3 A_HandReady(); WFQA Y 1 A_HandReady(); Wait;
		WFQA Z 3 A_HandReady(); WFQA Z 1 A_HandReady(); Wait;
		WFQB A 3 A_HandReady(); WFQB A 1 A_HandReady(); Wait;
		WFQB B 3 A_HandReady(); WFQB B 1 A_HandReady(); Wait;
		WFQB C 3 A_HandReady(); WFQB C 1 A_HandReady(); Wait;
		WFQB D 3 A_HandReady(); WFQB D 1 A_HandReady(); Wait;
		WFQB E 3 A_HandReady(); WFQB E 1 A_HandReady(); Wait;
		WFQB F 3 A_HandReady(); WFQB F 1 A_HandReady(); Wait;
		WFQB G 3 A_HandReady(); WFQB G 1 A_HandReady(); Wait;
		WFQB H 3 A_HandReady(); WFQB H 1 A_HandReady(); Wait;
		WFQB I 3 A_HandReady(); WFQB I 1 A_HandReady(); Wait;
		WFQB J 3 A_HandReady(); WFQB J 1 A_HandReady(); Wait;
		WFQB K 3 A_HandReady(); WFQB K 1 A_HandReady(); Wait;
		WFQB L 3 A_HandReady(); WFQB L 1 A_HandReady(); Wait;
		WFQB M 3 A_HandReady(); WFQB M 1 A_HandReady(); Wait;
		WFQB N 3 A_HandReady(); WFQB N 1 A_HandReady(); Wait;
		WFQB O 3 A_HandReady(); WFQB O 1 A_HandReady(); Wait;
		WFQB P 3 A_HandReady(); WFQB P 1 A_HandReady(); Wait;
		WFQB Q 3 A_HandReady(); WFQB Q 1 A_HandReady(); Wait;
		WFQB R 3 A_HandReady(); WFQB R 1 A_HandReady(); Wait;
		WFQB S 3 A_HandReady(); WFQB S 1 A_HandReady(); Wait;
		WFQB T 3 A_HandReady(); WFQB T 1 A_HandReady(); Wait;
		WFQB U 3 A_HandReady(); WFQB U 1 A_HandReady(); Wait;
		WFQB V 3 A_HandReady(); WFQB V 1 A_HandReady(); Wait;
		WFQB W 3 A_HandReady(); WFQB W 1 A_HandReady(); Wait;
		WFQB X 3 A_HandReady(); WFQB X 1 A_HandReady(); Wait;
		WFQB Y 3 A_HandReady(); WFQB Y 1 A_HandReady(); Wait;
		WFQB Z 3 A_HandReady(); WFQB Z 1 A_HandReady(); Wait;
		WFQC A 3 A_HandReady(); WFQC A 1 A_HandReady(); Wait;
		WFQC B 3 A_HandReady(); WFQC B 1 A_HandReady(); Wait;
		WFQC C 3 A_HandReady(); WFQC C 1 A_HandReady(); Wait;
		WFQC D 3 A_HandReady(); WFQC D 1 A_HandReady(); Wait;
		WFQC E 3 A_HandReady(); WFQC E 1 A_HandReady(); Wait;
		WFQC F 3 A_HandReady(); WFQC F 1 A_HandReady(); Wait;
		WFQC G 3 A_HandReady(); WFQC G 1 A_HandReady(); Wait;
		WFQC H 3 A_HandReady(); WFQC H 1 A_HandReady(); Wait;
		WFQC I 3 A_HandReady(); WFQC I 1 A_HandReady(); Wait;
		WFQC J 3 A_HandReady(); WFQC J 1 A_HandReady(); Wait;
		WFQC K 3 A_HandReady(); WFQC K 1 A_HandReady(); Wait;
		WFQC L 3 A_HandReady(); WFQC L 1 A_HandReady(); Wait;
		WFQC M 3 A_HandReady(); WFQC M 1 A_HandReady(); Wait;
		WFQC N 3 A_HandReady(); WFQC N 1 A_HandReady(); Wait;
		WFQC O 3 A_HandReady(); WFQC O 1 A_HandReady(); Wait;
		WFQC P 3 A_HandReady(); WFQC P 1 A_HandReady(); Wait;
		WFQC Q 3 A_HandReady(); WFQC Q 1 A_HandReady(); Wait;
		WFQC R 3 A_HandReady(); WFQC R 1 A_HandReady(); Wait;
		WFQC S 3 A_HandReady(); WFQC S 1 A_HandReady(); Wait;
		WFQC T 3 A_HandReady(); WFQC T 1 A_HandReady(); Wait;
		WFQC U 3 A_HandReady(); WFQC U 1 A_HandReady(); Wait;
		WFQC V 3 A_HandReady(); WFQC V 1 A_HandReady(); Wait;
		WFQC W 3 A_HandReady(); WFQC W 1 A_HandReady(); Wait;
		WFQC X 3 A_HandReady(); WFQC X 1 A_HandReady(); Wait;
		WFQC Y 3 A_HandReady(); WFQC Y 1 A_HandReady(); Wait;
		WFQC Z 3 A_HandReady(); WFQC Z 1 A_HandReady(); Wait;
		WFQD A 3 A_HandReady(); WFQD A 1 A_HandReady(); Wait;
		WFQD B 3 A_HandReady(); WFQD B 1 A_HandReady(); Wait;
		WFQD C 3 A_HandReady(); WFQD C 1 A_HandReady(); Wait;
		WFQD D 3 A_HandReady(); WFQD D 1 A_HandReady(); Wait;
		WFQD E 3 A_HandReady(); WFQD E 1 A_HandReady(); Wait;
		WFQD F 3 A_HandReady(); WFQD F 1 A_HandReady(); Wait;
		WFQD G 3 A_HandReady(); WFQD G 1 A_HandReady(); Wait;
		WFQD H 3 A_HandReady(); WFQD H 1 A_HandReady(); Wait;
		WFQD I 3 A_HandReady(); WFQD I 1 A_HandReady(); Wait;
		WFQD J 3 A_HandReady(); WFQD J 1 A_HandReady(); Wait;
		WFQD K 3 A_HandReady(); WFQD K 1 A_HandReady(); Wait;
		WFQD L 3 A_HandReady(); WFQD L 1 A_HandReady(); Wait;
		WFQD M 3 A_HandReady(); WFQD M 1 A_HandReady(); Wait;
		WFQD N 3 A_HandReady(); WFQD N 1 A_HandReady(); Wait;
		WFQD O 3 A_HandReady(); WFQD O 1 A_HandReady(); Wait;
		WFQD P 3 A_HandReady(); WFQD P 1 A_HandReady(); Wait;
		WFQD Q 3 A_HandReady(); WFQD Q 1 A_HandReady(); Wait;
		WFQD R 3 A_HandReady(); WFQD R 1 A_HandReady(); Wait;
		WFQD S 3 A_HandReady(); WFQD S 1 A_HandReady(); Wait;
		WFQD T 3 A_HandReady(); WFQD T 1 A_HandReady(); Wait;
		WFQD U 3 A_HandReady(); WFQD U 1 A_HandReady(); Wait;
		WFQA A 26 A_HandReady(); WFQA A 1 A_HandReady(); Wait;
		WFQA B 26 A_HandReady(); WFQA B 1 A_HandReady(); Wait;
		WFQA C 26 A_HandReady(); WFQA C 1 A_HandReady(); Wait;
		WFQA D 26 A_HandReady(); WFQA D 1 A_HandReady(); Wait;
		WFRA A 7 A_HandReady(); WFRA A 1 A_HandReady(); Wait;
		WFRA B 7 A_HandReady(); WFRA B 1 A_HandReady(); Wait;
		WFRA C 7 A_HandReady(); WFRA C 1 A_HandReady(); Wait;
		WFRA D 7 A_HandReady(); WFRA D 1 A_HandReady(); Wait;
		WFRA E 7 A_HandReady(); WFRA E 1 A_HandReady(); Wait;
		WFRA F 7 A_HandReady(); WFRA F 1 A_HandReady(); Wait;
		WFRA G 7 A_HandReady(); WFRA G 1 A_HandReady(); Wait;
		WFRA H 7 A_HandReady(); WFRA H 1 A_HandReady(); Wait;
		WFRA I 7 A_HandReady(); WFRA I 1 A_HandReady(); Wait;
		WFRA J 7 A_HandReady(); WFRA J 1 A_HandReady(); Wait;
		WFRA K 7 A_HandReady(); WFRA K 1 A_HandReady(); Wait;
		WFRA L 7 A_HandReady(); WFRA L 1 A_HandReady(); Wait;
		WFRA M 7 A_HandReady(); WFRA M 1 A_HandReady(); Wait;
		WFRA N 7 A_HandReady(); WFRA N 1 A_HandReady(); Wait;
		WFRA O 7 A_HandReady(); WFRA O 1 A_HandReady(); Wait;
		WFRA P 7 A_HandReady(); WFRA P 1 A_HandReady(); Wait;
		WFRA Q 7 A_HandReady(); WFRA Q 1 A_HandReady(); Wait;
		WFRA R 7 A_HandReady(); WFRA R 1 A_HandReady(); Wait;
		WFRA S 7 A_HandReady(); WFRA S 1 A_HandReady(); Wait;
		WFRA T 7 A_HandReady(); WFRA T 1 A_HandReady(); Wait;
		WFRA U 7 A_HandReady(); WFRA U 1 A_HandReady(); Wait;
		WFRA V 7 A_HandReady(); WFRA V 1 A_HandReady(); Wait;
		WFRA W 7 A_HandReady(); WFRA W 1 A_HandReady(); Wait;
		WFRA X 7 A_HandReady(); WFRA X 1 A_HandReady(); Wait;
		WFRA Y 7 A_HandReady(); WFRA Y 1 A_HandReady(); Wait;
		WFRA Z 7 A_HandReady(); WFRA Z 1 A_HandReady(); Wait;
		WFRB A 7 A_HandReady(); WFRB A 1 A_HandReady(); Wait;
		WFRB B 7 A_HandReady(); WFRB B 1 A_HandReady(); Wait;
		WFRB C 7 A_HandReady(); WFRB C 1 A_HandReady(); Wait;
		WFRB D 7 A_HandReady(); WFRB D 1 A_HandReady(); Wait;
		WFRB E 7 A_HandReady(); WFRB E 1 A_HandReady(); Wait;
		WFRB F 7 A_HandReady(); WFRB F 1 A_HandReady(); Wait;
		WFRB G 7 A_HandReady(); WFRB G 1 A_HandReady(); Wait;
		WFRB H 7 A_HandReady(); WFRB H 1 A_HandReady(); Wait;
		WFRB I 7 A_HandReady(); WFRB I 1 A_HandReady(); Wait;
		WFRB J 7 A_HandReady(); WFRB J 1 A_HandReady(); Wait;
		WFRB K 7 A_HandReady(); WFRB K 1 A_HandReady(); Wait;
		WFRB L 7 A_HandReady(); WFRB L 1 A_HandReady(); Wait;
		WFRB M 7 A_HandReady(); WFRB M 1 A_HandReady(); Wait;
		WFRB N 7 A_HandReady(); WFRB N 1 A_HandReady(); Wait;
		WFRB O 7 A_HandReady(); WFRB O 1 A_HandReady(); Wait;
		WFRB P 7 A_HandReady(); WFRB P 1 A_HandReady(); Wait;
		WFRB Q 7 A_HandReady(); WFRB Q 1 A_HandReady(); Wait;
		WFRB R 7 A_HandReady(); WFRB R 1 A_HandReady(); Wait;
		WFRB S 7 A_HandReady(); WFRB S 1 A_HandReady(); Wait;
		WFRB T 7 A_HandReady(); WFRB T 1 A_HandReady(); Wait;
		WFRB U 7 A_HandReady(); WFRB U 1 A_HandReady(); Wait;
		WFRB V 7 A_HandReady(); WFRB V 1 A_HandReady(); Wait;
		WFRB W 7 A_HandReady(); WFRB W 1 A_HandReady(); Wait;
		WFRB X 7 A_HandReady(); WFRB X 1 A_HandReady(); Wait;
		WFRB Y 7 A_HandReady(); WFRB Y 1 A_HandReady(); Wait;
		WFRB Z 7 A_HandReady(); WFRB Z 1 A_HandReady(); Wait;
		WFRC A 7 A_HandReady(); WFRC A 1 A_HandReady(); Wait;
		WFRC B 7 A_HandReady(); WFRC B 1 A_HandReady(); Wait;
		WFRC C 7 A_HandReady(); WFRC C 1 A_HandReady(); Wait;
		WFRC D 7 A_HandReady(); WFRC D 1 A_HandReady(); Wait;
		WFRC E 7 A_HandReady(); WFRC E 1 A_HandReady(); Wait;
		WFRC F 7 A_HandReady(); WFRC F 1 A_HandReady(); Wait;
		WFRC G 7 A_HandReady(); WFRC G 1 A_HandReady(); Wait;
		WFRC H 7 A_HandReady(); WFRC H 1 A_HandReady(); Wait;
		WFRC I 7 A_HandReady(); WFRC I 1 A_HandReady(); Wait;
		WFRC J 7 A_HandReady(); WFRC J 1 A_HandReady(); Wait;
		WFRC K 7 A_HandReady(); WFRC K 1 A_HandReady(); Wait;
		WFRC L 7 A_HandReady(); WFRC L 1 A_HandReady(); Wait;
		WFRC M 7 A_HandReady(); WFRC M 1 A_HandReady(); Wait;
		WFRC N 7 A_HandReady(); WFRC N 1 A_HandReady(); Wait;
		WFRC O 7 A_HandReady(); WFRC O 1 A_HandReady(); Wait;
		WFRC P 7 A_HandReady(); WFRC P 1 A_HandReady(); Wait;
		WFRC Q 7 A_HandReady(); WFRC Q 1 A_HandReady(); Wait;
		WFRC R 7 A_HandReady(); WFRC R 1 A_HandReady(); Wait;
		WFRC S 7 A_HandReady(); WFRC S 1 A_HandReady(); Wait;
		WFRC T 7 A_HandReady(); WFRC T 1 A_HandReady(); Wait;
		WFRC U 7 A_HandReady(); WFRC U 1 A_HandReady(); Wait;
		WFRC V 7 A_HandReady(); WFRC V 1 A_HandReady(); Wait;
		WFRC W 7 A_HandReady(); WFRC W 1 A_HandReady(); Wait;
		WFRC X 7 A_HandReady(); WFRC X 1 A_HandReady(); Wait;
		WFRC Y 7 A_HandReady(); WFRC Y 1 A_HandReady(); Wait;
		WFRC Z 7 A_HandReady(); WFRC Z 1 A_HandReady(); Wait;
		WFRD A 7 A_HandReady(); WFRD A 1 A_HandReady(); Wait;
		WFRD B 7 A_HandReady(); WFRD B 1 A_HandReady(); Wait;
		WFRD C 7 A_HandReady(); WFRD C 1 A_HandReady(); Wait;
		WFRD D 7 A_HandReady(); WFRD D 1 A_HandReady(); Wait;
		WFRD E 7 A_HandReady(); WFRD E 1 A_HandReady(); Wait;
		WFRD F 7 A_HandReady(); WFRD F 1 A_HandReady(); Wait;
		WFRD G 7 A_HandReady(); WFRD G 1 A_HandReady(); Wait;
		WFRD H 7 A_HandReady(); WFRD H 1 A_HandReady(); Wait;
		WFRD I 7 A_HandReady(); WFRD I 1 A_HandReady(); Wait;
		WFRD J 7 A_HandReady(); WFRD J 1 A_HandReady(); Wait;
		WFRD K 7 A_HandReady(); WFRD K 1 A_HandReady(); Wait;
		WFRD L 7 A_HandReady(); WFRD L 1 A_HandReady(); Wait;
		WFRD M 7 A_HandReady(); WFRD M 1 A_HandReady(); Wait;
		WFRD N 7 A_HandReady(); WFRD N 1 A_HandReady(); Wait;
		WFRD O 7 A_HandReady(); WFRD O 1 A_HandReady(); Wait;
		WFRD P 7 A_HandReady(); WFRD P 1 A_HandReady(); Wait;
		WFRD Q 7 A_HandReady(); WFRD Q 1 A_HandReady(); Wait;
		WFRD R 7 A_HandReady(); WFRD R 1 A_HandReady(); Wait;
		WFRD S 7 A_HandReady(); WFRD S 1 A_HandReady(); Wait;
		WFRD T 7 A_HandReady(); WFRD T 1 A_HandReady(); Wait;
		WFRD U 7 A_HandReady(); WFRD U 1 A_HandReady(); Wait;
		WFRA A 3 A_HandReady(); WFRA A 1 A_HandReady(); Wait;
		WFRA B 3 A_HandReady(); WFRA B 1 A_HandReady(); Wait;
		WFRA C 3 A_HandReady(); WFRA C 1 A_HandReady(); Wait;
		WFRA D 3 A_HandReady(); WFRA D 1 A_HandReady(); Wait;
		WFRA E 3 A_HandReady(); WFRA E 1 A_HandReady(); Wait;
		WFRA F 3 A_HandReady(); WFRA F 1 A_HandReady(); Wait;
		WFRA G 3 A_HandReady(); WFRA G 1 A_HandReady(); Wait;
		WFRA H 3 A_HandReady(); WFRA H 1 A_HandReady(); Wait;
		WFRA I 3 A_HandReady(); WFRA I 1 A_HandReady(); Wait;
		WFRA J 3 A_HandReady(); WFRA J 1 A_HandReady(); Wait;
		WFRA K 3 A_HandReady(); WFRA K 1 A_HandReady(); Wait;
		WFRA L 3 A_HandReady(); WFRA L 1 A_HandReady(); Wait;
		WFRA M 3 A_HandReady(); WFRA M 1 A_HandReady(); Wait;
		WFRA N 3 A_HandReady(); WFRA N 1 A_HandReady(); Wait;
		WFRA O 3 A_HandReady(); WFRA O 1 A_HandReady(); Wait;
		WFRA P 3 A_HandReady(); WFRA P 1 A_HandReady(); Wait;
		WFRA Q 3 A_HandReady(); WFRA Q 1 A_HandReady(); Wait;
		WFRA R 3 A_HandReady(); WFRA R 1 A_HandReady(); Wait;
		WFRA S 3 A_HandReady(); WFRA S 1 A_HandReady(); Wait;
		WFRA T 3 A_HandReady(); WFRA T 1 A_HandReady(); Wait;
		WFRA U 3 A_HandReady(); WFRA U 1 A_HandReady(); Wait;
		WFRA V 3 A_HandReady(); WFRA V 1 A_HandReady(); Wait;
		WFRA W 3 A_HandReady(); WFRA W 1 A_HandReady(); Wait;
		WFRA X 3 A_HandReady(); WFRA X 1 A_HandReady(); Wait;
		WFRA Y 3 A_HandReady(); WFRA Y 1 A_HandReady(); Wait;
		WFRA Z 3 A_HandReady(); WFRA Z 1 A_HandReady(); Wait;
		WFRB A 3 A_HandReady(); WFRB A 1 A_HandReady(); Wait;
		WFRB B 3 A_HandReady(); WFRB B 1 A_HandReady(); Wait;
		WFRB C 3 A_HandReady(); WFRB C 1 A_HandReady(); Wait;
		WFRB D 3 A_HandReady(); WFRB D 1 A_HandReady(); Wait;
		WFRB E 3 A_HandReady(); WFRB E 1 A_HandReady(); Wait;
		WFRB F 3 A_HandReady(); WFRB F 1 A_HandReady(); Wait;
		WFRB G 3 A_HandReady(); WFRB G 1 A_HandReady(); Wait;
		WFRB H 3 A_HandReady(); WFRB H 1 A_HandReady(); Wait;
		WFRB I 3 A_HandReady(); WFRB I 1 A_HandReady(); Wait;
		WFRB J 3 A_HandReady(); WFRB J 1 A_HandReady(); Wait;
		WFRB K 3 A_HandReady(); WFRB K 1 A_HandReady(); Wait;
		WFRB L 3 A_HandReady(); WFRB L 1 A_HandReady(); Wait;
		WFRB M 3 A_HandReady(); WFRB M 1 A_HandReady(); Wait;
		WFRB N 3 A_HandReady(); WFRB N 1 A_HandReady(); Wait;
		WFRB O 3 A_HandReady(); WFRB O 1 A_HandReady(); Wait;
		WFRB P 3 A_HandReady(); WFRB P 1 A_HandReady(); Wait;
		WFRB Q 3 A_HandReady(); WFRB Q 1 A_HandReady(); Wait;
		WFRB R 3 A_HandReady(); WFRB R 1 A_HandReady(); Wait;
		WFRB S 3 A_HandReady(); WFRB S 1 A_HandReady(); Wait;
		WFRB T 3 A_HandReady(); WFRB T 1 A_HandReady(); Wait;
		WFRB U 3 A_HandReady(); WFRB U 1 A_HandReady(); Wait;
		WFRB V 3 A_HandReady(); WFRB V 1 A_HandReady(); Wait;
		WFRB W 3 A_HandReady(); WFRB W 1 A_HandReady(); Wait;
		WFRB X 3 A_HandReady(); WFRB X 1 A_HandReady(); Wait;
		WFRB Y 3 A_HandReady(); WFRB Y 1 A_HandReady(); Wait;
		WFRB Z 3 A_HandReady(); WFRB Z 1 A_HandReady(); Wait;
		WFRC A 3 A_HandReady(); WFRC A 1 A_HandReady(); Wait;
		WFRC B 3 A_HandReady(); WFRC B 1 A_HandReady(); Wait;
		WFRC C 3 A_HandReady(); WFRC C 1 A_HandReady(); Wait;
		WFRC D 3 A_HandReady(); WFRC D 1 A_HandReady(); Wait;
		WFRC E 3 A_HandReady(); WFRC E 1 A_HandReady(); Wait;
		WFRC F 3 A_HandReady(); WFRC F 1 A_HandReady(); Wait;
		WFRC G 3 A_HandReady(); WFRC G 1 A_HandReady(); Wait;
		WFRC H 3 A_HandReady(); WFRC H 1 A_HandReady(); Wait;
		WFRC I 3 A_HandReady(); WFRC I 1 A_HandReady(); Wait;
		WFRC J 3 A_HandReady(); WFRC J 1 A_HandReady(); Wait;
		WFRC K 3 A_HandReady(); WFRC K 1 A_HandReady(); Wait;
		WFRC L 3 A_HandReady(); WFRC L 1 A_HandReady(); Wait;
		WFRC M 3 A_HandReady(); WFRC M 1 A_HandReady(); Wait;
		WFRC N 3 A_HandReady(); WFRC N 1 A_HandReady(); Wait;
		WFRC O 3 A_HandReady(); WFRC O 1 A_HandReady(); Wait;
		WFRC P 3 A_HandReady(); WFRC P 1 A_HandReady(); Wait;
		WFRC Q 3 A_HandReady(); WFRC Q 1 A_HandReady(); Wait;
		WFRC R 3 A_HandReady(); WFRC R 1 A_HandReady(); Wait;
		WFRC S 3 A_HandReady(); WFRC S 1 A_HandReady(); Wait;
		WFRC T 3 A_HandReady(); WFRC T 1 A_HandReady(); Wait;
		WFRC U 3 A_HandReady(); WFRC U 1 A_HandReady(); Wait;
		WFRC V 3 A_HandReady(); WFRC V 1 A_HandReady(); Wait;
		WFRC W 3 A_HandReady(); WFRC W 1 A_HandReady(); Wait;
		WFRC X 3 A_HandReady(); WFRC X 1 A_HandReady(); Wait;
		WFRC Y 3 A_HandReady(); WFRC Y 1 A_HandReady(); Wait;
		WFRC Z 3 A_HandReady(); WFRC Z 1 A_HandReady(); Wait;
		WFRD A 3 A_HandReady(); WFRD A 1 A_HandReady(); Wait;
		WFRD B 3 A_HandReady(); WFRD B 1 A_HandReady(); Wait;
		WFRD C 3 A_HandReady(); WFRD C 1 A_HandReady(); Wait;
		WFRD D 3 A_HandReady(); WFRD D 1 A_HandReady(); Wait;
		WFRD E 3 A_HandReady(); WFRD E 1 A_HandReady(); Wait;
		WFRD F 3 A_HandReady(); WFRD F 1 A_HandReady(); Wait;
		WFRD G 3 A_HandReady(); WFRD G 1 A_HandReady(); Wait;
		WFRD H 3 A_HandReady(); WFRD H 1 A_HandReady(); Wait;
		WFRD I 3 A_HandReady(); WFRD I 1 A_HandReady(); Wait;
		WFRD J 3 A_HandReady(); WFRD J 1 A_HandReady(); Wait;
		WFRD K 3 A_HandReady(); WFRD K 1 A_HandReady(); Wait;
		WFRD L 3 A_HandReady(); WFRD L 1 A_HandReady(); Wait;
		WFRD M 3 A_HandReady(); WFRD M 1 A_HandReady(); Wait;
		WFRD N 3 A_HandReady(); WFRD N 1 A_HandReady(); Wait;
		WFRD O 3 A_HandReady(); WFRD O 1 A_HandReady(); Wait;
		WFRD P 3 A_HandReady(); WFRD P 1 A_HandReady(); Wait;
		WFRD Q 3 A_HandReady(); WFRD Q 1 A_HandReady(); Wait;
		WFRD R 3 A_HandReady(); WFRD R 1 A_HandReady(); Wait;
		WFRD S 3 A_HandReady(); WFRD S 1 A_HandReady(); Wait;
		WFRD T 3 A_HandReady(); WFRD T 1 A_HandReady(); Wait;
		WFRD U 3 A_HandReady(); WFRD U 1 A_HandReady(); Wait;
		WFRA A 26 A_HandReady(); WFRA A 1 A_HandReady(); Wait;
		WFRA B 26 A_HandReady(); WFRA B 1 A_HandReady(); Wait;
		WFRA C 26 A_HandReady(); WFRA C 1 A_HandReady(); Wait;
		WFRA D 26 A_HandReady(); WFRA D 1 A_HandReady(); Wait;
		WFTA A 7 A_HandReady(); WFTA A 1 A_HandReady(); Wait;
		WFTA B 7 A_HandReady(); WFTA B 1 A_HandReady(); Wait;
		WFTA C 7 A_HandReady(); WFTA C 1 A_HandReady(); Wait;
		WFTA D 7 A_HandReady(); WFTA D 1 A_HandReady(); Wait;
		WFTA E 7 A_HandReady(); WFTA E 1 A_HandReady(); Wait;
		WFTA F 7 A_HandReady(); WFTA F 1 A_HandReady(); Wait;
		WFTA G 7 A_HandReady(); WFTA G 1 A_HandReady(); Wait;
		WFTA H 7 A_HandReady(); WFTA H 1 A_HandReady(); Wait;
		WFTA I 7 A_HandReady(); WFTA I 1 A_HandReady(); Wait;
		WFTA J 7 A_HandReady(); WFTA J 1 A_HandReady(); Wait;
		WFTA K 7 A_HandReady(); WFTA K 1 A_HandReady(); Wait;
		WFTA L 7 A_HandReady(); WFTA L 1 A_HandReady(); Wait;
		WFTA M 7 A_HandReady(); WFTA M 1 A_HandReady(); Wait;
		WFTA N 7 A_HandReady(); WFTA N 1 A_HandReady(); Wait;
		WFTA O 7 A_HandReady(); WFTA O 1 A_HandReady(); Wait;
		WFTA P 7 A_HandReady(); WFTA P 1 A_HandReady(); Wait;
		WFTA Q 7 A_HandReady(); WFTA Q 1 A_HandReady(); Wait;
		WFTA R 7 A_HandReady(); WFTA R 1 A_HandReady(); Wait;
		WFTA S 7 A_HandReady(); WFTA S 1 A_HandReady(); Wait;
		WFTA T 7 A_HandReady(); WFTA T 1 A_HandReady(); Wait;
		WFTA U 7 A_HandReady(); WFTA U 1 A_HandReady(); Wait;
		WFTA V 7 A_HandReady(); WFTA V 1 A_HandReady(); Wait;
		WFTA W 7 A_HandReady(); WFTA W 1 A_HandReady(); Wait;
		WFTA X 7 A_HandReady(); WFTA X 1 A_HandReady(); Wait;
		WFTA Y 7 A_HandReady(); WFTA Y 1 A_HandReady(); Wait;
		WFTA Z 7 A_HandReady(); WFTA Z 1 A_HandReady(); Wait;
		WFTB A 7 A_HandReady(); WFTB A 1 A_HandReady(); Wait;
		WFTB B 7 A_HandReady(); WFTB B 1 A_HandReady(); Wait;
		WFTB C 7 A_HandReady(); WFTB C 1 A_HandReady(); Wait;
		WFTB D 7 A_HandReady(); WFTB D 1 A_HandReady(); Wait;
		WFTB E 7 A_HandReady(); WFTB E 1 A_HandReady(); Wait;
		WFTB F 7 A_HandReady(); WFTB F 1 A_HandReady(); Wait;
		WFTB G 7 A_HandReady(); WFTB G 1 A_HandReady(); Wait;
		WFTB H 7 A_HandReady(); WFTB H 1 A_HandReady(); Wait;
		WFTB I 7 A_HandReady(); WFTB I 1 A_HandReady(); Wait;
		WFTB J 7 A_HandReady(); WFTB J 1 A_HandReady(); Wait;
		WFTB K 7 A_HandReady(); WFTB K 1 A_HandReady(); Wait;
		WFTB L 7 A_HandReady(); WFTB L 1 A_HandReady(); Wait;
		WFTB M 7 A_HandReady(); WFTB M 1 A_HandReady(); Wait;
		WFTB N 7 A_HandReady(); WFTB N 1 A_HandReady(); Wait;
		WFTB O 7 A_HandReady(); WFTB O 1 A_HandReady(); Wait;
		WFTB P 7 A_HandReady(); WFTB P 1 A_HandReady(); Wait;
		WFTB Q 7 A_HandReady(); WFTB Q 1 A_HandReady(); Wait;
		WFTB R 7 A_HandReady(); WFTB R 1 A_HandReady(); Wait;
		WFTB S 7 A_HandReady(); WFTB S 1 A_HandReady(); Wait;
		WFTB T 7 A_HandReady(); WFTB T 1 A_HandReady(); Wait;
		WFTB U 7 A_HandReady(); WFTB U 1 A_HandReady(); Wait;
		WFTB V 7 A_HandReady(); WFTB V 1 A_HandReady(); Wait;
		WFTB W 7 A_HandReady(); WFTB W 1 A_HandReady(); Wait;
		WFTB X 7 A_HandReady(); WFTB X 1 A_HandReady(); Wait;
		WFTB Y 7 A_HandReady(); WFTB Y 1 A_HandReady(); Wait;
		WFTB Z 7 A_HandReady(); WFTB Z 1 A_HandReady(); Wait;
		WFTC A 7 A_HandReady(); WFTC A 1 A_HandReady(); Wait;
		WFTC B 7 A_HandReady(); WFTC B 1 A_HandReady(); Wait;
		WFTC C 7 A_HandReady(); WFTC C 1 A_HandReady(); Wait;
		WFTC D 7 A_HandReady(); WFTC D 1 A_HandReady(); Wait;
		WFTC E 7 A_HandReady(); WFTC E 1 A_HandReady(); Wait;
		WFTC F 7 A_HandReady(); WFTC F 1 A_HandReady(); Wait;
		WFTC G 7 A_HandReady(); WFTC G 1 A_HandReady(); Wait;
		WFTC H 7 A_HandReady(); WFTC H 1 A_HandReady(); Wait;
		WFTC I 7 A_HandReady(); WFTC I 1 A_HandReady(); Wait;
		WFTC J 7 A_HandReady(); WFTC J 1 A_HandReady(); Wait;
		WFTC K 7 A_HandReady(); WFTC K 1 A_HandReady(); Wait;
		WFTC L 7 A_HandReady(); WFTC L 1 A_HandReady(); Wait;
		WFTC M 7 A_HandReady(); WFTC M 1 A_HandReady(); Wait;
		WFTC N 7 A_HandReady(); WFTC N 1 A_HandReady(); Wait;
		WFTC O 7 A_HandReady(); WFTC O 1 A_HandReady(); Wait;
		WFTC P 7 A_HandReady(); WFTC P 1 A_HandReady(); Wait;
		WFTC Q 7 A_HandReady(); WFTC Q 1 A_HandReady(); Wait;
		WFTC R 7 A_HandReady(); WFTC R 1 A_HandReady(); Wait;
		WFTC S 7 A_HandReady(); WFTC S 1 A_HandReady(); Wait;
		WFTC T 7 A_HandReady(); WFTC T 1 A_HandReady(); Wait;
		WFTC U 7 A_HandReady(); WFTC U 1 A_HandReady(); Wait;
		WFTC V 7 A_HandReady(); WFTC V 1 A_HandReady(); Wait;
		WFTC W 7 A_HandReady(); WFTC W 1 A_HandReady(); Wait;
		WFTC X 7 A_HandReady(); WFTC X 1 A_HandReady(); Wait;
		WFTC Y 7 A_HandReady(); WFTC Y 1 A_HandReady(); Wait;
		WFTC Z 7 A_HandReady(); WFTC Z 1 A_HandReady(); Wait;
		WFTD A 7 A_HandReady(); WFTD A 1 A_HandReady(); Wait;
		WFTD B 7 A_HandReady(); WFTD B 1 A_HandReady(); Wait;
		WFTD C 7 A_HandReady(); WFTD C 1 A_HandReady(); Wait;
		WFTD D 7 A_HandReady(); WFTD D 1 A_HandReady(); Wait;
		WFTD E 7 A_HandReady(); WFTD E 1 A_HandReady(); Wait;
		WFTD F 7 A_HandReady(); WFTD F 1 A_HandReady(); Wait;
		WFTD G 7 A_HandReady(); WFTD G 1 A_HandReady(); Wait;
		WFTD H 7 A_HandReady(); WFTD H 1 A_HandReady(); Wait;
		WFTD I 7 A_HandReady(); WFTD I 1 A_HandReady(); Wait;
		WFTD J 7 A_HandReady(); WFTD J 1 A_HandReady(); Wait;
		WFTD K 7 A_HandReady(); WFTD K 1 A_HandReady(); Wait;
		WFTD L 7 A_HandReady(); WFTD L 1 A_HandReady(); Wait;
		WFTD M 7 A_HandReady(); WFTD M 1 A_HandReady(); Wait;
		WFTD N 7 A_HandReady(); WFTD N 1 A_HandReady(); Wait;
		WFTD O 7 A_HandReady(); WFTD O 1 A_HandReady(); Wait;
		WFTD P 7 A_HandReady(); WFTD P 1 A_HandReady(); Wait;
		WFTD Q 7 A_HandReady(); WFTD Q 1 A_HandReady(); Wait;
		WFTD R 7 A_HandReady(); WFTD R 1 A_HandReady(); Wait;
		WFTD S 7 A_HandReady(); WFTD S 1 A_HandReady(); Wait;
		WFTD T 7 A_HandReady(); WFTD T 1 A_HandReady(); Wait;
		WFTD U 7 A_HandReady(); WFTD U 1 A_HandReady(); Wait;
		WFTA A 3 A_HandReady(); WFTA A 1 A_HandReady(); Wait;
		WFTA B 3 A_HandReady(); WFTA B 1 A_HandReady(); Wait;
		WFTA C 3 A_HandReady(); WFTA C 1 A_HandReady(); Wait;
		WFTA D 3 A_HandReady(); WFTA D 1 A_HandReady(); Wait;
		WFTA E 3 A_HandReady(); WFTA E 1 A_HandReady(); Wait;
		WFTA F 3 A_HandReady(); WFTA F 1 A_HandReady(); Wait;
		WFTA G 3 A_HandReady(); WFTA G 1 A_HandReady(); Wait;
		WFTA H 3 A_HandReady(); WFTA H 1 A_HandReady(); Wait;
		WFTA I 3 A_HandReady(); WFTA I 1 A_HandReady(); Wait;
		WFTA J 3 A_HandReady(); WFTA J 1 A_HandReady(); Wait;
		WFTA K 3 A_HandReady(); WFTA K 1 A_HandReady(); Wait;
		WFTA L 3 A_HandReady(); WFTA L 1 A_HandReady(); Wait;
		WFTA M 3 A_HandReady(); WFTA M 1 A_HandReady(); Wait;
		WFTA N 3 A_HandReady(); WFTA N 1 A_HandReady(); Wait;
		WFTA O 3 A_HandReady(); WFTA O 1 A_HandReady(); Wait;
		WFTA P 3 A_HandReady(); WFTA P 1 A_HandReady(); Wait;
		WFTA Q 3 A_HandReady(); WFTA Q 1 A_HandReady(); Wait;
		WFTA R 3 A_HandReady(); WFTA R 1 A_HandReady(); Wait;
		WFTA S 3 A_HandReady(); WFTA S 1 A_HandReady(); Wait;
		WFTA T 3 A_HandReady(); WFTA T 1 A_HandReady(); Wait;
		WFTA U 3 A_HandReady(); WFTA U 1 A_HandReady(); Wait;
		WFTA V 3 A_HandReady(); WFTA V 1 A_HandReady(); Wait;
		WFTA W 3 A_HandReady(); WFTA W 1 A_HandReady(); Wait;
		WFTA X 3 A_HandReady(); WFTA X 1 A_HandReady(); Wait;
		WFTA Y 3 A_HandReady(); WFTA Y 1 A_HandReady(); Wait;
		WFTA Z 3 A_HandReady(); WFTA Z 1 A_HandReady(); Wait;
		WFTB A 3 A_HandReady(); WFTB A 1 A_HandReady(); Wait;
		WFTB B 3 A_HandReady(); WFTB B 1 A_HandReady(); Wait;
		WFTB C 3 A_HandReady(); WFTB C 1 A_HandReady(); Wait;
		WFTB D 3 A_HandReady(); WFTB D 1 A_HandReady(); Wait;
		WFTB E 3 A_HandReady(); WFTB E 1 A_HandReady(); Wait;
		WFTB F 3 A_HandReady(); WFTB F 1 A_HandReady(); Wait;
		WFTB G 3 A_HandReady(); WFTB G 1 A_HandReady(); Wait;
		WFTB H 3 A_HandReady(); WFTB H 1 A_HandReady(); Wait;
		WFTB I 3 A_HandReady(); WFTB I 1 A_HandReady(); Wait;
		WFTB J 3 A_HandReady(); WFTB J 1 A_HandReady(); Wait;
		WFTB K 3 A_HandReady(); WFTB K 1 A_HandReady(); Wait;
		WFTB L 3 A_HandReady(); WFTB L 1 A_HandReady(); Wait;
		WFTB M 3 A_HandReady(); WFTB M 1 A_HandReady(); Wait;
		WFTB N 3 A_HandReady(); WFTB N 1 A_HandReady(); Wait;
		WFTB O 3 A_HandReady(); WFTB O 1 A_HandReady(); Wait;
		WFTB P 3 A_HandReady(); WFTB P 1 A_HandReady(); Wait;
		WFTB Q 3 A_HandReady(); WFTB Q 1 A_HandReady(); Wait;
		WFTB R 3 A_HandReady(); WFTB R 1 A_HandReady(); Wait;
		WFTB S 3 A_HandReady(); WFTB S 1 A_HandReady(); Wait;
		WFTB T 3 A_HandReady(); WFTB T 1 A_HandReady(); Wait;
		WFTB U 3 A_HandReady(); WFTB U 1 A_HandReady(); Wait;
		WFTB V 3 A_HandReady(); WFTB V 1 A_HandReady(); Wait;
		WFTB W 3 A_HandReady(); WFTB W 1 A_HandReady(); Wait;
		WFTB X 3 A_HandReady(); WFTB X 1 A_HandReady(); Wait;
		WFTB Y 3 A_HandReady(); WFTB Y 1 A_HandReady(); Wait;
		WFTB Z 3 A_HandReady(); WFTB Z 1 A_HandReady(); Wait;
		WFTC A 3 A_HandReady(); WFTC A 1 A_HandReady(); Wait;
		WFTC B 3 A_HandReady(); WFTC B 1 A_HandReady(); Wait;
		WFTC C 3 A_HandReady(); WFTC C 1 A_HandReady(); Wait;
		WFTC D 3 A_HandReady(); WFTC D 1 A_HandReady(); Wait;
		WFTC E 3 A_HandReady(); WFTC E 1 A_HandReady(); Wait;
		WFTC F 3 A_HandReady(); WFTC F 1 A_HandReady(); Wait;
		WFTC G 3 A_HandReady(); WFTC G 1 A_HandReady(); Wait;
		WFTC H 3 A_HandReady(); WFTC H 1 A_HandReady(); Wait;
		WFTC I 3 A_HandReady(); WFTC I 1 A_HandReady(); Wait;
		WFTC J 3 A_HandReady(); WFTC J 1 A_HandReady(); Wait;
		WFTC K 3 A_HandReady(); WFTC K 1 A_HandReady(); Wait;
		WFTC L 3 A_HandReady(); WFTC L 1 A_HandReady(); Wait;
		WFTC M 3 A_HandReady(); WFTC M 1 A_HandReady(); Wait;
		WFTC N 3 A_HandReady(); WFTC N 1 A_HandReady(); Wait;
		WFTC O 3 A_HandReady(); WFTC O 1 A_HandReady(); Wait;
		WFTC P 3 A_HandReady(); WFTC P 1 A_HandReady(); Wait;
		WFTC Q 3 A_HandReady(); WFTC Q 1 A_HandReady(); Wait;
		WFTC R 3 A_HandReady(); WFTC R 1 A_HandReady(); Wait;
		WFTC S 3 A_HandReady(); WFTC S 1 A_HandReady(); Wait;
		WFTC T 3 A_HandReady(); WFTC T 1 A_HandReady(); Wait;
		WFTC U 3 A_HandReady(); WFTC U 1 A_HandReady(); Wait;
		WFTC V 3 A_HandReady(); WFTC V 1 A_HandReady(); Wait;
		WFTC W 3 A_HandReady(); WFTC W 1 A_HandReady(); Wait;
		WFTC X 3 A_HandReady(); WFTC X 1 A_HandReady(); Wait;
		WFTC Y 3 A_HandReady(); WFTC Y 1 A_HandReady(); Wait;
		WFTC Z 3 A_HandReady(); WFTC Z 1 A_HandReady(); Wait;
		WFTD A 3 A_HandReady(); WFTD A 1 A_HandReady(); Wait;
		WFTD B 3 A_HandReady(); WFTD B 1 A_HandReady(); Wait;
		WFTD C 3 A_HandReady(); WFTD C 1 A_HandReady(); Wait;
		WFTD D 3 A_HandReady(); WFTD D 1 A_HandReady(); Wait;
		WFTD E 3 A_HandReady(); WFTD E 1 A_HandReady(); Wait;
		WFTD F 3 A_HandReady(); WFTD F 1 A_HandReady(); Wait;
		WFTD G 3 A_HandReady(); WFTD G 1 A_HandReady(); Wait;
		WFTD H 3 A_HandReady(); WFTD H 1 A_HandReady(); Wait;
		WFTD I 3 A_HandReady(); WFTD I 1 A_HandReady(); Wait;
		WFTD J 3 A_HandReady(); WFTD J 1 A_HandReady(); Wait;
		WFTD K 3 A_HandReady(); WFTD K 1 A_HandReady(); Wait;
		WFTD L 3 A_HandReady(); WFTD L 1 A_HandReady(); Wait;
		WFTD M 3 A_HandReady(); WFTD M 1 A_HandReady(); Wait;
		WFTD N 3 A_HandReady(); WFTD N 1 A_HandReady(); Wait;
		WFTD O 3 A_HandReady(); WFTD O 1 A_HandReady(); Wait;
		WFTD P 3 A_HandReady(); WFTD P 1 A_HandReady(); Wait;
		WFTD Q 3 A_HandReady(); WFTD Q 1 A_HandReady(); Wait;
		WFTD R 3 A_HandReady(); WFTD R 1 A_HandReady(); Wait;
		WFTD S 3 A_HandReady(); WFTD S 1 A_HandReady(); Wait;
		WFTD T 3 A_HandReady(); WFTD T 1 A_HandReady(); Wait;
		WFTD U 3 A_HandReady(); WFTD U 1 A_HandReady(); Wait;
		WFTA A 26 A_HandReady(); WFTA A 1 A_HandReady(); Wait;
		WFTA B 26 A_HandReady(); WFTA B 1 A_HandReady(); Wait;
		WFTA C 26 A_HandReady(); WFTA C 1 A_HandReady(); Wait;
		WFTA D 26 A_HandReady(); WFTA D 1 A_HandReady(); Wait;
	}
}

// A GUEST ON THESE HANDS. The engine asks the weapon in the OTHER hand, every frame, where a layer goes that is not the ready gun's
// (hw_weapon.cpp, GetWeaponPosition3D), and that weapon is always one of this set's: the free hand, or the second of a pair. So a pack that wants
// layers of its own drawn with these guns, moved every frame as they are, makes a class of this one, and the set finds it by itself. RSQ Avatar's
// arms are such layers: without this they stand in the world, move 35 times a second, and the guns are drawn over them.
// The set starts without any guest too. (From the RSQ Avatar session, avatar-armlayer-vanilla-not-tested, 2026-12-22.)
class WOSF_LayerGuest ui
{
	const FROM = 3000;                                          // this set's own layers are all below it, but for the other hand's own (PSP_OFFHANDWEAPON)
	virtual bool Has(int layer) { return false; }
	virtual Vector3, Vector3 Place(Weapon w, int layer, double f) { return (0, 0, 0), (0, 0, 0); }
	static WOSF_LayerGuest Find()
	{
		for (int i = 0; i < AllClasses.Size(); i++)
		{
			let c = (class<WOSF_LayerGuest>)(AllClasses[i]);
			if (c && c != "WOSF_LayerGuest") return WOSF_LayerGuest(new(c));
		}
		return null;
	}
}

// WHAT FALLS OUT OF A GUN lies ON the floor: its middle is `thick` cm above it (half as thick as it is). It lay in it to the waist.
class WOSF_Dropped : Actor
{
	double thick;
	Default { +MISSILE +NOBLOCKMAP +DROPOFF +THRUACTORS +NOTELEPORT BounceType "Doom"; }
	void Settle() { pitch = 0; roll = 0; vel = (0, 0, 0); bNoInteraction = true; OnTop(); A_StartSound(BounceSound); }
	void OnTop() { SetZ(floorz + thick * 0.36 * Scale.y + 0.2); }          // (nothing moves it from here: left to the engine, it is put back into the floor)
}
// A magazine. With "ammo stays in" (a setting) it keeps its rounds: a ring lies under it on the floor (fx.zs, ClipRing), green when full to red for the last one, and none when
// it is empty. Take it by hand, or walk back over it.
class WOSF_DroppedMag : WOSF_Dropped
{
	int left, full, lying; class<Ammo> kind; bool been, taken; Actor ring;      // taken: its rounds went into a pocket: it goes, and its ring (the owner, 2026-12-30). One that fell empty lies there for a while, as it did
	Default { Radius 4; Height 4; Mass 10; BounceFactor 0.35; WallBounceFactor 0.4; Gravity 0.7; }
	static Color Tint(double f) { f = clamp(f, 0, 1); return Color(int(255 * min(1, 2 - 2 * f)), int(255 * min(1, 2 * f)), 20); }
	state Lie()
	{
		if (taken) { if (ring) ring.Destroy(); Destroy(); return ResolveState(null); }
		if (lying == 0) Settle(); else OnTop();
		lying += 4;
		if (left <= 0) return lying > 350 ? ResolveState("Gone") : ResolveState(null);
		if (!ring) { class<Actor> c = "WOSF_ClipRing"; ring = c ? Spawn(c, (pos.xy, floorz + 0.5), NO_REPLACE) : null; if (ring) ring.master = self; }      // (a set without effects has none)
		if (ring) ring.SetShade(Tint(full > 1 ? (left - 1) / double(full - 1) : 1));
		for (int i = 0; i < MAXPLAYERS; i++)
		{
			let p = playeringame[i] ? players[i].mo : null;
			if (!p || p.Health <= 0) continue;
			double far = (p.pos.xy - pos.xy).Length();
			if (far > 48) { if (p == target) been = true; continue; }      // the one who dropped it has to have left it first
			if (far > 26 || abs(p.pos.z - pos.z) > 40 || (p == target && !been)) continue;
			Pocket(p);
			break;
		}
		return ResolveState(null);
	}
	void Pocket(PlayerPawn p)
	{
		let a = kind ? Ammo(p.FindInventory(kind)) : null;
		int n = a ? min(left, max(0, a.MaxAmount - a.Amount)) : 0;
		if (n <= 0) return;
		a.Amount += n; left -= n; lying = 4;
		if (left <= 0) { taken = true; bInvisible = true; if (ring) ring.Destroy(); }
		p.A_StartSound("misc/i_pkup", CHAN_ITEM); if (p.player) p.player.bonuscount = 6;
	}
	States { Spawn: "####" "#" 1 { pitch += 19; } Loop; Death: "####" "#" 1; Rest: "####" "#" 4 { return Lie(); } Loop; Gone: "####" "#" 1 A_FadeOut(0.05); Wait; }
}
class WOSF_Casing : WOSF_Dropped
{
	Default { Radius 1; Height 1; Mass 1; BounceFactor 0.45; WallBounceFactor 0.5; Gravity 0.6; }
	States { Spawn: "####" A 1 { pitch += 47; angle += 31; } Loop; Death: "####" A 1; "####" A 0 { Settle(); } "####" A 210; "####" A 1 A_FadeOut(0.05); Wait; }
}
class WOSF_FlashLight : Actor
{
	Color tint; int age;
	Default { +NOINTERACTION +NOBLOCKMAP +NOGRAVITY }
	override void Tick() { if (age == 0) A_AttachLight('f', DynamicLight.PointLight, tint, 120, 0, DYNAMICLIGHT.LF_ATTENUATE); if (++age > 3) Destroy(); }
	States { Spawn: TNT1 A -1; Stop; }
}

// gives the guns at the start of a game (a setting) and looks after the free hand
class WOSF_Game : EventHandler
{
	Weapon before[MAXPLAYERS], lastMain[MAXPLAYERS], lastOff[MAXPLAYERS]; Name wanted[MAXPLAYERS];         // wanted: what the Dual button asked for
	// no more than so many empties about at once: the oldest goes when there is one too many
	const EMPTIES = 90; Array<Actor> empty;
	void Lies(Actor c) { empty.Push(c); while (empty.Size() > EMPTIES) { let old = empty[0]; empty.Delete(0); if (old) old.Destroy(); } }
	// THE DUAL BUTTON (+user3), RSQ_BrutalDoom_Reloaded's rsq/dual.zs Toggle: read once a tic, whatever is in either hand and whatever a gun is doing (it was read by the main gun
	// itself, so a gun coming up missed it). A gun in the other hand: that hand is emptied, whichever gun the main hand has changed to since. None there: the main gun's second one,
	// in place of whatever that hand holds (but the ShieldSaw: it keeps the hand till its own key puts it away, with BD too). And as RSQ Tactical Rig has it with BD (dualkey.zs, his word 2026-11-09: "if I have an off-hand weapon and an empty
	// main hand and I press BD Dual, I want the main-hand equivalent"): with bare knuckles in the main hand it is the main hand that gets the gun, and the other keeps its own
	bool dualWas[MAXPLAYERS];
	void Dual(PlayerPawn p, int i)
	{
		let pl = p.player;
		if (pl.OffhandWeapon && pl.OffhandWeapon.GetClassName() == 'SSQ_ShieldSaw') return;
		let r = WOSF_Gun(pl.PendingWeapon != WP_NOCHANGE && pl.PendingWeapon && !pl.PendingWeapon.bOffhandWeapon ? pl.PendingWeapon : pl.ReadyWeapon), o = WOSF_Gun(pl.OffhandWeapon);
		if (o && o.side && !o.bareFist)
		{
			if (r && r.bareFist && r == pl.ReadyWeapon && pl.PendingWeapon == WP_NOCHANGE)
			{
				let k = Kin(p, o);
				if (k) { k.bOffhandWeapon = false; pl.PendingWeapon = k; WOSF_At.Buzz(p, 0, 0.5, 4); return; }
			}
			wanted[i] = 'WOSF_FreeHand';
		}
		else if (!r || r.bareFist || r.twinKind == 'None') return;
		else if (!r.CanTwo(p)) { p.A_Print(String.Format("Dual %s is off on the Dual Wield page", r.GetTag())); return; }
		else wanted[i] = r.twinKind;
		WOSF_At.Buzz(p, 1, 0.5, 4);
	}
	bool grips[MAXPLAYERS];
	PlayerPawn body[MAXPLAYERS]; int since[MAXPLAYERS];         // who has just come into the game, or back from the dead
	// BACK TO A LEVEL HE HAS BEEN IN (a hub). The engine gives that level back as he left it, and this handler with it: its counts stood where they were, so nothing that waits for a level's first tics came (the parts mode
	// walked in with him; Golden Souls' lane, 2026-12-26). So it begins again as on a new level, but nobody is given guns a second time. What is told by the clock on a gun he carries has to mind that the clock jumps, both ways
	bool back[MAXPLAYERS];
	override void WorldLoaded(WorldEvent e)
	{
		if (!e.IsReopen) return;
		for (int i = 0; i < MAXPLAYERS; i++)
		{
			back[i] = true; body[i] = null; since[i] = 0; before[i] = null; lastMain[i] = null; lastOff[i] = null; wanted[i] = 'None'; dualWas[i] = false; grips[i] = false;
		}
		// what was still in the air, or burning, when he left was the doing of the one who left
		ails.Clear(); hunters.Clear(); hadIt.Clear();
		shotActor.Clear(); shotGun.Clear(); shotKind.Clear(); shotDead.Clear(); shotX.Clear(); shotY.Clear(); shotZ.Clear();
	}
	// what a player starts with is not replaced by the game, only what lies on the floor: so it is changed here, bullet for bullet
	void Swap(PlayerPawn p)
	{
		Array<Weapon> old;
		for (let i = p.Inv; i; i = i.Inv) { let w = Weapon(i); if (w && !(w is "WOSF_Gun") && Actor.GetReplacement(w.GetClass()) is "WOSF_Gun") old.Push(w); }
		let pl = p.player;
		for (int k = 0; k < old.Size(); k++)
		{
			if (!old[k]) continue;                                      // gone with the one before it (a gun and its sister)
			class<Actor> r = Actor.GetReplacement(old[k].GetClass());
			class<Weapon> c = r.GetClassName();
			if (!c) continue;
			let kind = GetDefaultByType(c).AmmoType2 ? GetDefaultByType(c).AmmoType2 : GetDefaultByType(c).AmmoType1;      // (with a pair the first is what is in it: own.zs)
			let a = kind ? Ammo(p.FindInventory(kind)) : null;
			int had = a ? a.Amount : 0;
			bool held = pl.ReadyWeapon == old[k] || pl.PendingWeapon == old[k];
			if (!p.FindInventory(c)) p.GiveInventory(c, 1);
			let g = WOSF_Gun(p.FindInventory(c));
			if (!g) continue;
			a = kind ? Ammo(p.FindInventory(kind)) : null;
			if (a) a.Amount = max(0, had - g.rounds - (g.chamber ? 1 : 0));
			if (held) { pl.ReadyWeapon = null; pl.SetPsprite(PSP_WEAPON, null); pl.PendingWeapon = g; }
			old[k].Destroy();
			if (held) p.BringUpWeapon();
		}
		WeaponSlots.SetupWeaponSlots(p);
	}
	// WHERE THE HANDS ARE FROM THE BODY, measured in the frame that drew them. The engine writes a hand's place while it draws, against where the eye
	// was then; read a tic later, against where the body has walked to, a still hand jumps by a whole step (40 cm at a run). That threw punches and
	// magazines. As RSVR_HandSync in PresidentKoopa's BD22 VR has it: a PC hangs the hands on the frame's own eye, a Quest on the body.
	Vector3 hands[MAXPLAYERS * 2]; int handsAt[MAXPLAYERS];
	ui int sentA, sentB, sentTic;
	override void RenderOverlay(RenderEvent e)
	{
		let mo = players[consoleplayer].mo;
		if (!mo || !mo.OverrideAttackPosDir || mo.AttackPos == mo.OffhandPos || !(mo.player.ReadyWeapon is "WOSF_Gun")) return;
		bool pc = WOSF_At.F('vr_mode', 0) == 10;
		Vector3 from = (pc ? e.ViewPos.xy : mo.pos.xy, e.ViewPos.z);
		int a = Pack(WOSF_At.Round(mo.AttackPos - from, -mo.angle)), b = Pack(WOSF_At.Round(mo.OffhandPos - from, -mo.angle));
		if (a == sentA && b == sentB && level.maptime < sentTic + 3 && level.maptime >= sentTic) return;
		sentA = a; sentB = b; sentTic = level.maptime;
		SendNetworkEvent("wosf_hands", a, b);
	}
	static clearscope int Pack(Vector3 v) { return (clamp(int(round(v.x * 8)), -511, 511) & 0x3FF) | ((clamp(int(round(v.y * 8)), -511, 511) & 0x3FF) << 10) | ((clamp(int(round(v.z * 8)), -511, 511) & 0x3FF) << 20); }
	static clearscope double Third(int a, int n) { int x = (a >> n) & 0x3FF; return (x > 511 ? x - 1024 : x) / 8.0; }
	// a hand's place from the body: x and y from its middle, z from its eyes. In the room's directions, map units
	static Vector3 HandFrom(PlayerPawn p, int hand)
	{
		let g = WOSF_Game(EventHandler.Find("WOSF_Game"));
		int i = p.PlayerNumber();
		if (g && g.handsAt[i] > 0 && level.maptime + 1 - g.handsAt[i] <= 6) return WOSF_At.Round(g.hands[i * 2 + hand], p.angle);
		Vector3 at = hand ? p.OffhandPos : p.AttackPos;
		return (at.xy - p.pos.xy, at.z - p.player.viewz);
	}
	static bool Grip(PlayerPawn p) { let g = WOSF_Game(EventHandler.Find("WOSF_Game")); return g && p.player && g.grips[p.PlayerNumber()]; }
	// THE MAIN MENU'S BUTTON IS THE MAIN MENU'S (Backspace; the main grip and B in QuestZDoom). A key given to a set's own Change Parts Key is kept in a section of its own in the settings file, and wins over the
	// same key in the general list: with the parts key on this button the main menu had no button left ("THE MENU DOES NOT OPEN", 2026-12-25). Here it opens the menu all the same; the parts have the gun to the face
	ui bool MainMenuKey()
	{
		if (Menu.GetCurrentMenu() || !(Bindings.GetBinding(14) ~== "netevent wosf_parts")) return false;
		Menu.MenuSound("menu/activate");
		Menu.SetMenu('MainMenu', -1);
		return true;
	}
	// the off hand's grip, by its key codes in QuestZDoom (443; 436 while the main grip is held)
	override bool InputProcess(InputEvent e)
	{
		if ((e.Type == InputEvent.Type_KeyDown || e.Type == InputEvent.Type_KeyUp) && (e.KeyScan == 443 || e.KeyScan == 436)) SendNetworkEvent("wosf_grip", e.Type == InputEvent.Type_KeyDown);
		if (e.Type == InputEvent.Type_KeyDown && e.KeyScan == 14) return MainMenuKey();
		return false;
	}
	// a page can only be opened from the screen's side: the gun asks, and this opens it, once
	ui int pageOpened;
	override void UiTick()
	{
		let g = WOSF_Gun(players[consoleplayer].ReadyWeapon);
		if (!g || g.pageAsked == 0 || g.pageAsked == pageOpened) return;
		pageOpened = g.pageAsked;
		if (level.time + 1 - g.pageAsked > 35) return;            // (asked for in a game that was saved: not now)
		OptionMenuItemWOSF_PartsNow.Open('WOSF_Parts');
	}
	override void NetworkProcess(ConsoleEvent e)
	{
		if (e.Name ~== "wosf_hands" && e.Player >= 0 && e.Player < MAXPLAYERS)
		{
			for (int h = 0; h < 2; h++) hands[e.Player * 2 + h] = (Third(e.Args[h], 0), Third(e.Args[h], 10), Third(e.Args[h], 20));
			handsAt[e.Player] = level.maptime + 1;
		}
		else if (e.Name ~== "wosf_parts" && e.Player >= 0 && e.Player < MAXPLAYERS && players[e.Player].mo)      // the key: the page of this gun's parts (parts.zs, FaceTend)
		{
			let g = WOSF_Gun(players[e.Player].ReadyWeapon);
			if (g && !g.side) g.pageAsked = level.time + 1;
		}
		else if (e.Name ~== "wosf_grip" && e.Player >= 0 && e.Player < MAXPLAYERS) grips[e.Player] = e.Args[0];
	}
	// ONE GUN, TWO VERSIONS, as in BD22 VR Reloaded (RSQ_Dual.Hands): whatever puts a gun in the other hand (the weapon wheel, a holster, the engine's own switch), it is the other
	// hand's version there, and the main one in the main hand. What was loaded goes with it.
	static WOSF_Gun Kin(PlayerPawn p, WOSF_Gun g)
	{
		Name n = g.twinKind;
		if (g.side) { n = g.mainKind; if (n == '' || n == 'None') { String c = g.GetClassName(); n = c.Left(c.Length() - 4); } }
		class<Inventory> k = n;
		if (n == 'None' || !k) return null;
		if (!p.FindInventory(k)) p.GiveInventory(k, 1);
		return WOSF_Gun(p.FindInventory(k));
	}
	static void Trade(WOSF_Gun a, WOSF_Gun b)
	{
		if (a.Sectioned() && b.Sectioned())                      // and what is on it. (Rounds aside first: a smaller magazine hands back what does not fit)
		{
			int ra = a.rounds, rb = b.rounds; a.rounds = 0; b.rounds = 0;
			for (int i = 0; i < a.PLACES; i++) { Name f = a.fitted[i]; a.fitted[i] = b.fitted[i]; b.fitted[i] = f; }
			a.Refit(); b.Refit();
			a.rounds = ra; b.rounds = rb; a.kept = true; b.kept = true;
		}
		if (a.kindN > 0 && a.kindN == b.kindN) { int s = a.sel; a.SetSel(b.sel); b.SetSel(s); }
		int n = a.rounds; a.rounds = b.rounds; b.rounds = n;
		n = a.empties; a.empties = b.empties; b.empties = n;
		bool c = a.chamber; a.chamber = b.chamber; b.chamber = c;
		c = a.magIn; a.magIn = b.magIn; b.magIn = c;
		c = a.spent; a.spent = b.spent; b.spent = c;
		c = a.locked; a.locked = b.locked; b.locked = c;
		c = a.classic; a.classic = b.classic; b.classic = c;
		a.phase = a.magIn ? WOSF_Gun.IDLE : WOSF_Gun.EMPTY; b.phase = b.magIn ? WOSF_Gun.IDLE : WOSF_Gun.EMPTY;
	}
	// ITS DUAL SWITCH IS OFF: that gun is in one hand at a time. The hand that just took it keeps it, with the rounds, and the other one is emptied
	bool OneAtATime(PlayerPawn p, int i)
	{
		let pl = p.player;
		let m = WOSF_Gun(pl.ReadyWeapon), o = WOSF_Gun(pl.OffhandWeapon);
		bool newMain = lastMain[i] != pl.ReadyWeapon, newOff = lastOff[i] != pl.OffhandWeapon;
		lastMain[i] = pl.ReadyWeapon; lastOff[i] = pl.OffhandWeapon;
		if (!m || !o || !o.side || m.bareFist || m.twinKind != o.GetClassName() || m.CanTwo(p) || newMain == newOff) return false;
		if (newOff)
		{
			class<Inventory> f = Actor.GetReplacement("Fist").GetClassName();
			let w = f ? Weapon(p.FindInventory(f)) : null;
			if (w) { pl.PendingWeapon = w; return false; }
		}
		Trade(m, o);
		return true;                                            // the other hand is emptied (WorldTick)
	}
	void OffHandRule(PlayerPawn p)
	{
		let pl = p.player;
		let g = pl.PendingWeapon != WP_NOCHANGE ? WOSF_Gun(pl.PendingWeapon) : null;
		if (g && g.bOffhandWeapon != (g.side == 1))              // on its way into the wrong hand
		{
			let w = Kin(p, g);
			if (w)
			{
				Trade(g, w);
				g.bOffhandWeapon = g.side == 1; w.bOffhandWeapon = w.side == 1;
				if ((w.side ? pl.OffhandWeapon : pl.ReadyWeapon) == w) pl.PendingWeapon = WP_NOCHANGE; else pl.PendingWeapon = w;
			}
		}
		for (int h = 0; h < 2; h++)                              // and there already
		{
			g = WOSF_Gun(h ? pl.OffhandWeapon : pl.ReadyWeapon);
			if (!g || g.side == h) continue;
			let w = Kin(p, g);
			if (!w) continue;
			g.PutAway(p);
			Trade(g, w);
			g.bOffhandWeapon = g.side == 1; w.bOffhandWeapon = w.side == 1;
			if (h) { pl.OffhandWeapon = w; if (pl.ReadyWeapon == w) pl.ReadyWeapon = null; }
			else { pl.ReadyWeapon = w; if (pl.OffhandWeapon == w) pl.OffhandWeapon = null; }
			pl.SetPsprite(h ? PSP_OFFHANDWEAPON : PSP_WEAPON, w.GetUpState(), false, w);
			if (pl.PendingWeapon == w) pl.PendingWeapon = WP_NOCHANGE;
		}
	}
	override void WorldTick()
	{
		FxTick();
		Fly();
		ShotsTick(); HuntTick();
		for (int i = 0; i < MAXPLAYERS; i++)
		{
			let p = playeringame[i] ? players[i].mo : null;
			if (!p || p.Health <= 0 || players[i].playerstate != PST_LIVE) continue;
			if (body[i] != p) { if (body[i]) back[i] = false; body[i] = p; since[i] = 0; }
			if (++since[i] == 1) Swap(p);
			if (since[i] == 1) { let g = WOSF_Gun(players[i].ReadyWeapon); if (g && g.modding) g.ModSet(p, false); }      // a new level (a loaded game is not new): the parts mode does not walk through the exit with him
			if (since[i] < 5) continue;
			let cv = CVar.GetCVar("wosf_begin_test", players[i]);
			int with = cv && !back[i] ? cv.GetInt() : 0;
			if (since[i] == 5 && with == 1)                         // the shotgun, whoever's it is by now, full, with what came with it in his pocket
			{
				class<Actor> c = Actor.GetReplacement("Shotgun"); class<Inventory> n = (class<Inventory>)(c);
				if (n && !p.FindInventory(n)) { p.GiveInventory(n, 1); let g = WOSF_Gun(p.FindInventory(n)); if (g && g.AmmoType1) { g.TopUp(); let a = Ammo(p.FindInventory(g.AmmoType1)); if (a) a.Amount = max(a.Amount, 8); } WeaponSlots.SetupWeaponSlots(p); }
			}
			if (since[i] == 5 && with == 2)
			{
				static const String GUNS[] = { "WOSF_Knuckles", "WOSF_Saw", "WOSF_Beretta", "WOSF_Colt", "WOSF_Schmeisser", "WOSF_Riot", "WOSF_Coach", "WOSF_Maschine", "WOSF_Rotary", "WOSF_SaturnV", "WOSF_Nova", "WOSF_Titan" };
				for (int k = 0; k < 12; k++) { Name n = GUNS[k]; class<Inventory> c = n; if (c && !p.FindInventory(c) && !(WOSF_Gun.Doom1() && Actor.GetReplacement("SuperShotgun") == c)) p.GiveInventory(c, 1); }
				// every gun and nothing to put in them is no fun: as much as he can carry of all four, and every gun loaded besides
				static const String KINDS[] = { "Clip", "Shell", "RocketAmmo", "Cell" };
				for (int k = 0; k < 4; k++) { Name n = KINDS[k]; class<Ammo> c = n; if (!c) continue; if (!p.FindInventory(c)) p.GiveInventory(c, 1); let a = Ammo(p.FindInventory(c)); if (a) a.Amount = max(a.Amount, a.MaxAmount); }
				for (let q = p.Inv; q; q = q.Inv) { let g = WOSF_Gun(q); if (g && !g.Direct() && g.AmmoType1) g.TopUp(); }
				WeaponSlots.SetupWeaponSlots(p);
			}
			let pl = players[i];
			bool dualNow = pl.cmd.buttons & BT_USER3;
			if (dualNow && !dualWas[i]) Dual(p, i);
			dualWas[i] = dualNow;
			bool up = pl.ReadyWeapon is "WOSF_Gun";
			let o = pl.OffhandWeapon;
			OffHandRule(p);
			o = pl.OffhandWeapon;
			if (pl.PendingWeapon != WP_NOCHANGE) continue;
			// THE OTHER HAND KEEPS WHAT IT HAS, whatever the main hand changes to (BD22 VR Reloaded's way): only the Dual button, or a gun put there or taken
			// from it, changes it. An empty one is this set's free hand; with the knuckles on, it has knuckles on too
			let mg = WOSF_Gun(pl.ReadyWeapon), og = WOSF_Gun(o); Name want = 'WOSF_FreeHand';
			if (mg && since[i] == 5 && with == 3) wanted[i] = mg.twinKind;
			bool one = OneAtATime(p, i);
			if (pl.PendingWeapon != WP_NOCHANGE) continue;
			if (og && og.side && !og.bareFist && !one) want = og.GetClassName();
			else if (mg && mg.bareFist && mg.twinKind != 'None') want = mg.twinKind;
			bool asked = wanted[i] != 'None';
			if (asked) { want = wanted[i]; if (want == 'WOSF_FreeHand' && mg && mg.bareFist && mg.twinKind != 'None') want = mg.twinKind; wanted[i] = 'None'; }
			if ((up || asked) && !(o is want) && (asked || !o || o is "WOSF_FreeHand" || o is "WOSF_Gun" || o.GetClassName() == 'RSQ_Hands'))
			{
				if (!asked && !(o is "WOSF_FreeHand") && !(o is "WOSF_Gun")) before[i] = o;
				class<Inventory> wc = want;
				if (!p.FindInventory(wc)) p.GiveInventory(wc, 1);
				let f = Weapon(p.FindInventory(wc));
				if (f) { f.bOffhandWeapon = true; pl.PendingWeapon = f; if (!o) p.BringUpWeapon(); }
			}
			else if (!up && (o is "WOSF_FreeHand" || (og && og.bareFist)))
			{
				if (before[i] && before[i].owner == p) pl.PendingWeapon = before[i];
				else { pl.SetPsprite(PSP_OFFHANDWEAPON, null); pl.OffhandWeapon = null; }
				before[i] = null;
			}
		}
	}
}

// WHICH GUN IS THE OTHER HAND'S VERSION OF WHICH, for the RSQ series' weapon wheel and holsters: they ask any service whose name has RSQ_BD22OffhandService in it, and it answers as BD22 VR
// Reloaded's does (rsq/dual.zs): "main.of", "off.of", "is.off", and "equip" (0 the main hand, 1 the other).
class WOSF_RSQ_BD22OffhandService : Service
{
	static clearscope bool Ours(String c) { class<Actor> k = c; return k && k is "WOSF_Gun"; }
	static clearscope bool IsOff(String c) { return Ours(c) && c.Length() > 4 && c.Mid(c.Length() - 4) ~== "Twin"; }
	static clearscope String Answer(String request, String c)
	{
		static const String KIN[] = { "", "" };                  // a gun and the other hand's own, where they are two different guns
		for (int k = 0; k < 2; k += 2)
		{
			if (KIN[k] == "") continue;
			if (request ~== "main.of" && c ~== KIN[k + 1]) return KIN[k];
			if (request ~== "off.of" && c ~== KIN[k]) return KIN[k + 1];
		}
		if (request ~== "main.of") return IsOff(c) ? c.Left(c.Length() - 4) : c;
		if (request ~== "off.of" && Ours(c) && !IsOff(c)) { String t = c .. "Twin"; return Ours(t) ? t : ""; }
		return "";
	}
	override String GetString(String request, String stringArg, int intArg, double doubleArg, Object objectArg, Name nameArg) { return Answer(request, stringArg); }
	override String GetStringUI(String request, String stringArg, int intArg, double doubleArg, Object objectArg, Name nameArg) { return Answer(request, stringArg); }
	override int GetIntUI(String request, String stringArg, int intArg, double doubleArg, Object objectArg, Name nameArg) { return request ~== "is.off" && IsOff(stringArg) ? 1 : 0; }
	override int GetInt(String request, String stringArg, int intArg, double doubleArg, Object objectArg, Name nameArg)
	{
		if (request ~== "is.off") return IsOff(stringArg) ? 1 : 0;
		let p = PlayerPawn(objectArg);
		if (!(request ~== "equip") || !Ours(stringArg) || !p || !p.player || p.health <= 0) return 0;
		String c = intArg == 1 ? (IsOff(stringArg) ? stringArg : Answer("off.of", stringArg)) : Answer("main.of", stringArg);
		if (c == "") return 0;
		class<Inventory> k = c;
		if (k && !p.FindInventory(k)) p.GiveInventory(k, 1);
		let w = k ? Weapon(p.FindInventory(k)) : null;
		if (!w) return 0;
		if ((intArg == 1 ? p.player.OffhandWeapon : p.player.ReadyWeapon) == w) return 1;
		w.bOffhandWeapon = intArg == 1;
		p.player.PendingWeapon = w;
		return 1;
	}
}
