// THIS SET ANSWERS A BODY. RSQ Avatar (and any other body) asks whatever set is loaded where its hands are, and this set answers: by a service, found by a part of its name, so that neither pack names a class of the
// other and they load in any order, two packs and nothing between them. The owner, 2026-12-29: "NO FUCKING JOINING FILE", "TEACH RSQ AVATAR ABOUT WEAPONS OF SATURN AND VANILLA DOOM GUNS".
// The asking half is RSQ Avatar's zscript/rsqav/sets.zs. A set with no body beside it is never asked.

// THE ARMS DRAWN WITH THE GUNS. The body's forearm and upper arm are layers, and the engine asks the weapon in the OTHER hand where a layer goes, every frame: this set's free hand, or its second gun. They ask their guest
// (WOSF_LayerGuest), and this is the guest: it hands the question back to the body.
class WOSF_AvatarArms : WOSF_LayerGuest
{
	const FIRST = 71270; const LAST = 71274;                    // RSQ Avatar's armlayer.zs, RSQAV_ArmNow
	Service body; bool looked;
	override bool Has(int layer)
	{
		if (layer < FIRST || layer > LAST) return false;
		if (!looked) { looked = true; let it = ServiceIterator.Find("RSQAV_ArmsService"); body = it.Next(); }
		return body != null;
	}
	override Vector3, Vector3 Place(Weapon w, int layer, double f)
	{
		if (!body || body.GetIntUI("solve", "", layer, f, w) == 0) return (0, 0, 0), (0, 0, 0);
		return (body.GetDoubleUI("t", "", 0), body.GetDoubleUI("t", "", 1), body.GetDoubleUI("t", "", 2)), (body.GetDoubleUI("r", "", 0), body.GetDoubleUI("r", "", 1), body.GetDoubleUI("r", "", 2));
	}
}

// what a body asks, and the answers. objectArg: his pawn (landed: whom he hit); intArg: the hand, 0 the gun's and 1 the other
class WOSF_RSQAV_BodyService : Service
{
	private WOSF_BodyHands h;
	private play WOSF_BodyHands Hands() { if (!h) h = new("WOSF_BodyHands"); return h; }
	override String GetString(String request, String stringArg, int intArg, double doubleArg, Object objectArg, Name nameArg)
	{
		let mo = PlayerPawn(objectArg);
		if (!mo || !mo.player) return "";
		if (request == "wrist")
		{
			int how; Vector3 w;
			[how, w] = Hands().Wrist(mo.player, intArg);
			return how ? String.Format("%d %.3f %.3f %.3f", how, w.x, w.y, w.z) : "";
		}
		if (request == "skin") return Hands().HandSkin(mo.player);
		if (request == "dress") { int c = stringArg.IndexOf("|"); if (c >= 0) Hands().Dress(mo.player, stringArg.Left(c), stringArg.Mid(c + 1)); }
		return "";
	}
	override int GetInt(String request, String stringArg, int intArg, double doubleArg, Object objectArg, Name nameArg)
	{
		if (request == "landed") { int n = int(doubleArg); if (n >= 0 && n < MAXPLAYERS && playeringame[n]) Hands().Landed(players[n], intArg, Actor(objectArg)); return 0; }
		let mo = PlayerPawn(objectArg);
		if (!mo || !mo.player) return request == "kept" || request == "held" || request == "sign" ? -1 : 0;
		let p = mo.player;
		if (request == "arms") { let o = p.OffhandWeapon; return o is "WOSF_FreeHand" || o is "WOSF_Gun" || (o && o.GetClassName() == "SSQ_ShieldSaw" && mo.FindInventory("WOSF_FreeHand")) ? 1 : 0; }      // (the shield hands the question on to the free hand it pushed out)
		if (request == "own") return Hands().OwnHands(p) ? 1 : 0;
		if (request == "kept") return Hands().KeptHand(p);
		if (request == "held") return Hands().HeldHand(p);
		if (request == "sign") return Hands().SignHand(p);
		if (request == "bare") return Hands().Bare(p, intArg) ? 1 : 0;
		if (request == "shut") return Hands().Shut(p, intArg) ? 1 : 0;
		if (request == "punches") return Hands().Punches(p, intArg);
		if (request == "borrow") Hands().Borrow(p, intArg);
		else if (request == "spread") Hands().Spread(p, intArg);
		else if (request == "clench") Hands().Clench(p, intArg);
		return 0;
	}
}

// the guns as they hang on the body: RSQTRFIT names this class, and MODELDEF has its models. (They were models of a class of the body's, and a set stopped on it without one)
class WOSF_Hung : Actor
{
	States { Spawn: RQHG ABCDEFGHIJKLMNOPQRSTUVWXYZ -1; RQHH ABCDEFGHIJKLMNOPQRSTUVWXYZ -1; RQHI ABCDEFGHIJKLMNOPQRSTUVWXYZ -1; Stop; }
}

// THE OTHER HAND, WHEN THE GUN HAS IT. With the grip held near a gun, or working its pump, slide or magazine, this set draws the other hand ON the
// gun (WOSF_Gun, offLook 3 and up). The arm goes there: where that hand's wrist is on each gun is WOSF_AvatarWrists' table, read out of the pack's
// own models (forge2/avatar/off_wrists.py), and it moves as WOSF_Gun.ModifyBobLayer3D moves that hand: back with the pump or the slide, out with the
// magazine, down with barrels that break open. Not followed: the kick, a spin, a toss (a few tics each).
// The gloves' wrists on the guns are not in the table: with those the arm stays on your real hand, and no second hand is put beside the set's (4).
class WOSF_BodyHands play
{
	Vector3 was; int wasLook, since;                            // from one place on the gun to the next the hand takes a few tics (WOSF_Hand.REGRIP): so does the arm
	int, Vector3 Wrist(PlayerInfo p, int role)
	{
		// a hand that is loading the OTHER gun with its own still on its finger: where the hand that carries is
		let mine = WOSF_Gun(role ? p.OffhandWeapon : p.ReadyWeapon);
		if (mine && mine.lend > 0 && WOSF_At.Suit(p.mo)) { let to = mine.Other(PlayerPawn(p.mo)); if (to) return 1, to.fistAt; }
		int how; Vector3 w;
		[how, w] = OnGun(p, role);
		if (role == 1 && how == 0 && WOSF_At.Suit(p.mo)) { [how, w] = Holding(WOSF_FreeHand(p.OffhandWeapon)); if (how) return how, w; }
		if (role == 1)
		{
			let g = WOSF_Gun(p.ReadyWeapon);
			int look = how == 2 && g ? g.offLook : 0;
			if (look != wasLook) { since = look && wasLook ? WOSF_Hand.REGRIP : 0; wasLook = look; }
			if (since > 0) { since--; w = was + (w - was) * (1.0 / (since + 1)); }
			was = w;
		}
		return how, w;
	}
	// THE FREE HAND WITH SOMETHING IN IT (2026-12-24, the owner: "the hand closes around the shell, ok, but the wrist of the hand detaches and moves outward, as if
	// the pivot point is in the palm"). It turns about the palm as it closes, 60 degrees on the super shotgun, and its wrist goes 2 to 12 cm; the arm stayed
	// at the open hand's. Each gun has where that wrist is (fistAt). The arm goes there as the fingers do (WOSF_FreeHand.Wear: 7 tics), round the palm.
	const HAND_X = -8.21; const HAND_Y = -5.86; const HAND_Z = -2.77;      // the open hand's wrist (RSQAVHND, FreeHand off): the one gauntlet, in every set
	Vector3 restAt, goAt; int going; WOSF_Gun heldFor;
	int, Vector3 Holding(WOSF_FreeHand h)
	{
		Vector3 open = (HAND_X, HAND_Y, HAND_Z), palm = (-1.5, 0, -4.2);
		let g = h && h.looks == 2 ? h.gun : null;
		if (!h || (!g && !heldFor && going <= 0)) { goAt = open; return 0, (0, 0, 0); }
		if (g != heldFor) { restAt = goAt; heldFor = g; going = WOSF_Hand.REGRIP - 1; }      // (a tic on: the fingers have begun)
		Vector3 to = g ? g.fistAt : open;
		if (going > 0) going--;
		double k = 1.0 - double(going) / WOSF_Hand.REGRIP;
		Vector3 a = restAt - palm, b = to - palm, c = a + (b - a) * k;
		double l = c.Length();
		goAt = l > 0.5 && going > 0 ? palm + c / l * (a.Length() + (b.Length() - a.Length()) * k) : to;
		return 1, goAt;
	}
	// a blade in both hands is turned round, and the hand that holds it with it (kit/gun.zs, TurnedAt): the wrist RSQAVHND has for it is on the other side then
	class<Weapon> lineOf; Vector3 lineAt; bool lineHas;
	bool, Vector3 Line(Weapon w)
	{
		if (lineOf != w.GetClass())
		{
			lineOf = w.GetClass(); lineHas = false; String c = w.GetClassName(); c = c.MakeLower();
			for (int l = -1; (l = Wads.FindLump("RSQAVHND", l + 1, Wads.AnyNamespace)) >= 0;)
			{
				Array<String> rows; String t = Wads.ReadLump(l); t.Split(rows, "\n");
				for (int i = 0; i < rows.Size(); i++)
				{
					Array<String> q; rows[i].Split(q, " ", TOK_SKIPEMPTY);
					if (q.Size() < 5 || q[1] != "main") continue;
					String n = q[0]; n = n.MakeLower();
					if (n == c) { lineAt = (q[2].ToDouble(), q[3].ToDouble(), q[4].ToDouble()); lineHas = true; }
				}
			}
		}
		return lineHas, lineAt;
	}
	int, Vector3 OnGun(PlayerInfo p, int role)
	{
		let two = WOSF_Gun(p.ReadyWeapon);
		if (role == 0 && two && two.turnedBack && WOSF_At.Suit(p.mo)) { bool has; Vector3 at; [has, at] = Line(two); if (has) return 1, two.TurnedAt(at); }
		let g = role == 1 ? WOSF_Gun(p.ReadyWeapon) : null;
		if (!g || g.offLook < 3 || g.offLook > 6) return 0, (0, 0, 0);
		bool ok; Vector3 w;
		if (g.offLook == 6)                                     // the reload that runs by itself: the hand is somewhere else every tic
		{
			if (!WOSF_At.Suit(p.mo)) return 4, (0, 0, 0);
			w = g.AutoWrist(g.ghost - 1) + g.ghostOff * g.GhostNear();
			if (g.works == WOSF_Gun.BREAKS) w = g.Swung(w); else if (g.works == WOSF_Gun.PUMP) w.x -= g.rack;
			return 2, w;
		}
		if (WOSF_At.Suit(p.mo)) [ok, w] = WOSF_AvatarWrists.Of(g, g.offLook == 4 && g.fHands > 0 ? 40 + g.fHands : g.offLook);
		if (!ok) return 4, (0, 0, 0);
		if (g.offLook == 3) { if (g.phase == WOSF_Gun.OUTHAND || g.phase == WOSF_Gun.INSERT) w += g.magWay * g.magOut; }
		else if (g.works == WOSF_Gun.BREAKS) w = g.Swung(w);
		else if (g.works == WOSF_Gun.PUMP || g.offLook == 5) w.x -= g.rack;
		w = g.TurnedAt(w);
		return 2, w;
	}
	// This set has the body's own gauntlets on every gun, the first body's and Doomguy's (WOSF_At.Suit): the arm goes to their wrists.
	bool OwnHands(PlayerInfo p) { return WOSF_At.Suit(p.mo) != 0; }
	// A gun steadied with both hands that has no place for the other one (the pistol): the free hand's gauntlet stays where it was, open or closed.
	// Its pictures are the free hand's own (RSQ Avatar's MODELDEF.rsqavsets). The gloves have bones and are an actor's: not them.
	int KeptHand(PlayerInfo p)
	{
		let f = WOSF_FreeHand(p.OffhandWeapon);
		int suit = WOSF_At.Suit(p.mo);
		int look = f && (f.looks == WOSF_FreeHand.POINT || f.looks == WOSF_FreeHand.PINCH) ? 1 : f ? f.looks : WOSF_Gun(p.OffhandWeapon) ? 1 : -1;      // (its two pictures: open, closed)
		if (!suit || look < 0 || look > 1) return -1;
		return look + WOSF_At.SuitFrame(p.mo, suit);
	}
	// THE FREE HAND FOR RSQ AVATAR'S GESTURES (its gestures.zs, 2026-12-24): empty, up, on no gun and with nothing of one. Not the gloves: those are not the body's hands.
	WOSF_FreeHand Free(PlayerInfo p, int role)
	{
		let f = role == 1 ? WOSF_FreeHand(p.OffhandWeapon) : null;
		if (!f || !f.up || !WOSF_At.Suit(p.mo) || (p.WeaponState & WF_TWOHANDSTABILIZED)) return null;
		if (f.thing != 'None') return null;                      // a tracker, a lantern, an injector is in it: that is no empty hand, and no gesture takes it out of the picture (28 December 2026)
		return f.looks == 0 || f.looks == 1 || f.looks >= WOSF_FreeHand.NEARBY ? f : null;      // (7 and up: fingers opening, closing, pointing; the hand is empty)
	}
	// what a holstered gun leaves in the hands: this set's fists, a weapon each. Up, and not hitting anything: as good as an empty hand
	WOSF_Gun Fist(PlayerInfo p, int role)
	{
		let g = WOSF_Gun(role ? p.OffhandWeapon : p.ReadyWeapon);
		return g && g.bareFist && WOSF_At.Suit(p.mo) && g.low <= 0 && g.kick < 0.05 && !(p.cmd.buttons & g.Fires()) ? g : null;
	}
	bool Bare(PlayerInfo p, int role) { return Free(p, role) != null || Fist(p, role) != null; }
	bool Shut(PlayerInfo p, int role) { return Fist(p, role) != null; }
	void Borrow(PlayerInfo p, int role)
	{
		let f = Free(p, role); if (f) f.lentAt = level.maptime + 1;
		let g = Fist(p, role); if (g) g.lentAt = level.maptime + 1;
	}
	void Spread(PlayerInfo p, int role) { let f = Free(p, role); if (f) f.spreadAt = level.maptime + 1; }
	// RSQ MELEE (12-24, his word: baked in with the avatar). What it may punch with: the fists, and the free hand while no gun has anything for it to do
	void Clench(PlayerInfo p, int role) { let f = Free(p, role); if (f) f.clenchAt = level.maptime + 1; }
	int Punches(PlayerInfo p, int role)
	{
		let g = WOSF_Gun(role ? p.OffhandWeapon : p.ReadyWeapon);
		let bk = WOSF_BladeKind(g);
		if (bk && bk.throws && bk.Hidden()) return 2;             // thrown: that hand is empty, and can hit
		if (g && !g.bareFist && (g.fBlade > 0 || (role && (bk || g is "WOSF_SawKind" || g is "WOSF_ShieldKind")))) return -1;      // it cuts by itself: no shove, no headlock on top of it (docs/MELEE.md)
		if (g) return g.bareFist && g.low <= 0 ? 1 : 0;
		let f = role ? WOSF_FreeHand(p.OffhandWeapon) : null;
		if (!f) return 0;
		// near the gun it is the gun's: loading, racking, steadying (2026-12-24: with a monster close, Melee's headlock took the grip a reload needed)
		let m = WOSF_Gun(p.ReadyWeapon);
		if (m && !m.bareFist && (p.mo.AttackPos - p.mo.OffhandPos).Length() < 45.0 * WOSF_At.CmToMap(p.mo)) return -1;
		return f.up && !(p.WeaponState & WF_TWOHANDSTABILIZED) && (f.looks < 2 || f.looks >= WOSF_FreeHand.PALM) ? 2 : -1;
	}
	void Landed(PlayerInfo p, int role, Actor who) { let k = WOSF_FistKind(role ? p.OffhandWeapon : p.ReadyWeapon); if (k) k.Bloody(who); }
	// the finger and the thumb, in his colours (MODELDEF.xwosfav, written by forge2/avatar/hold.py)
	// the hand on the ShieldSaw, his too
	String HandSkin(PlayerInfo p) { int s = WOSF_At.Suit(p.mo); return s == 4 ? "rsqav_dgh_blue" : s == 3 ? "rsqav_dgh" : s == 2 ? "rsqav_blue" : s == 1 ? "rsqav" : ""; }
	// HIS OUTFIT ON THIS SET'S HANDS (RSQ Avatar's skins.zs HandNow; 2026-12-24). The boned hands on a gun put it on themselves (WOSF_Hand.Hold); a gun's own hand pictures
	// have a model slot to themselves (forge2/avatar/hold.py slots), and the free hand is nothing but a hand
	const FIT_SLOT = 7;
	Weapon fitOn[2]; String fitWore[2];
	void Dress(PlayerInfo p, String path, String pic)
	{
		if (WOSF_At.Suit(p.mo) == 0) { path = ""; pic = ""; }
		for (int h = 0; h < 2; h++)
		{
			class<Inventory> c = h ? "WOSF_HandLeft" : "WOSF_HandRight";
			let hd = WOSF_Hand(p.mo.FindInventory(c));
			if (hd) { hd.fitPath = path; hd.fit = pic; }
			Weapon w = h ? p.OffhandWeapon : p.ReadyWeapon;
			if (!w || (fitOn[h] == w && fitWore[h] == pic)) continue;
			bool free = w is "WOSF_FreeHand";
			if (!free && !(w is "WOSF_Gun")) { fitOn[h] = null; continue; }
			fitOn[h] = w; fitWore[h] = pic;
			// THE FREE HAND WEARS NOTHING ON RS ENGINE, and nowhere is it told so when it wore nothing before. One A_ChangeModel, even one that changes nothing, gives a weapon model data for good (and in a saved game), and with that
			// RS Engine takes the hand's bones out of a store for the second eye and forgets that what is IN the hand hangs on them (models.cpp, RenderModelFrame, evaluatedSingle): a new magazine, a tracker, a lantern was gone or twisted in
			// one eye (Eradication, 28 December 2026). vr_support_mode is a setting only that engine has. The day it is mended there, this line can go
			let fh = WOSF_FreeHand(w);
			if (fh) { if (CVar.FindCVar("vr_support_mode") || (pic == "" && !fh.dressed)) continue; fh.dressed = true; }
			Name n = 'None'; if (pic != "") n = pic;
			w.A_ChangeModel('None', 0, "", 'None', free ? 0 : FIT_SLOT, path, n);
		}
	}
	int SignHand(PlayerInfo p) { return WOSF_At.Suit(p.mo) == 4 ? 18 : 16; }
	// A hand that holds something for another mod (a paddle, a cue: RSQ Avatar's Hold). Doomguy's own hand has no fingers and is a third the
	// width of his sleeve; on the guns he wears the first body's gauntlets in his colours, so he wears that body's hand here too, in the same
	// colours: WFXH, its eight poses in green and then in blue (RSQ Avatar's MODELDEF.rsqavsets held). The first body shows its own.
	int HeldHand(PlayerInfo p)
	{
		int suit = WOSF_At.Suit(p.mo);
		if (suit < 3) return -1;
		return suit == 4 ? 8 : 0;
	}
}
