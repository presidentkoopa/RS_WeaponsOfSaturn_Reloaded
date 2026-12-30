// THE UNDERBARREL LAUNCHER, LOADED BY HAND. The owner, 2026-12-29: "the rifle needs to function like bd22 reloaded, underbarrel launcher i mean", "like exactly like it", and
// "ensure underbarrel reload is gesture friendly as well, for our alt reload methods". The rules and the numbers are BD22 VR Reloaded's (zscript/rsr/rsr_m203.zs), told in this gun's own places:
//   alt fire shoots it; empty, a dry click.
//   the off hand steadies the gun: its TRIGGER is the latch. Hold it, push the hand forward: the tube goes with it and opens at the front. The spent case falls out.
//   let go, take a round away from the gun (what takes ammo is the menu's row), nose along the bore, push it home: one round of the ammo is taken then.
//   take the tube (trigger, or steady the gun) and pull it back: it locks shut, loaded.
//   the reload gestures load it too: a flick down, the trigger with the gun at the floor, the Reload button. An open tube is finished and shut by them. With a gun in each hand they are the only way.
//   put away with a round in the open tube, that round goes back to the pocket.
// A part has one when it says so (parts: `under=<tube's rear> <its front> <the frame's front> <a round's length> <seat> <travel> <the bore's height>`, cm from the joint, beside `fires=` and `ammo=`).
// Its picture has three more frames: L the tube, M the round, N nothing.
extend class WOSF_Gun
{
	const L_UTUBE = 2560; const L_UROUND = 2561;                 // and the other hand's 30 on
	const U_NEAR = 9.0; const U_LEAVE = 13.0; const U_OPEN = 0.92; const U_SHUT = 0.06; const U_RELOCK = 0.6; const U_POUCH = 20.0;
	const U_IN = 5.0; const U_OUT = 7.5; const U_ANGLE = 40.0; const U_SEAT = 0.6;
	const U_CARRY = 1; const U_INSERT = 2;
	bool fUnder; double uBack, uFront, uFrame, uSpan, uSeat, uTravel, uHigh;      // what the part says
	bool uLoaded, uFired;                                         // a round in the shut tube; its spent case
	double uPull, uPullWas, uGrab, uRear, uRearWas;               // how far the tube is out; where the hand took it; the round's rear on its way in
	bool uFree, uHeld, uOpen, uIn, uTrig, uTake;                  // the latch is off; the hand has the tube; it stands open; a round is home in it; the two buttons last tic
	int uHand; Vector3 uAt, uAtWas, uNose, uNoseWas, uSide, uSideWas;      // the hand's: nothing, a round, a round in the breech. Where that round is and how it lies, on the gun

	void UnderSays(String a)
	{
		String s = WOSF_Parts.Get(a, "under");
		Array<String> n; s.Split(n, " ");
		fUnder = n.Size() >= 7;
		if (!fUnder) return;
		uBack = n[0].ToDouble(); uFront = n[1].ToDouble(); uFrame = n[2].ToDouble(); uSpan = n[3].ToDouble(); uSeat = n[4].ToDouble(); uTravel = n[5].ToDouble(); uHigh = n[6].ToDouble();
	}
	bool HasUnder() { return fUnder && fLaunch != 'None'; }
	clearscope Vector3 UnderAt(double x) { Vector3 v = Place(FRONT); return (v.x + x, v.y, v.z + uHigh); }
	bool UnderAmmo(PlayerPawn p) { class<Inventory> k = fAmmo; return Endless() || !k || p.CountInv(k) >= max(1, fUse); }
	void UnderPay(PlayerPawn p, int way) { class<Inventory> k = fAmmo; if (!k || Endless()) return; if (way > 0) p.TakeInventory(k, max(1, fUse)); else p.GiveInventory(k, max(1, fUse)); }
	// by hand: this gun reloads by hand and both hands are there. Else a round goes in by itself
	bool UnderByHand(PlayerPawn p) { return !classic && WOSF_At.Opt(p, "reload", 0) == 0 && WOSF_At.Opt(p, "rl_" .. grip, 1) && WOSF_At.Good(p, side) && WOSF_At.Good(p, 1 - side); }
	bool UnderWants(PlayerPawn p) { return HasUnder() && (uOpen || (!uLoaded && UnderAmmo(p))); }
	// the quick ways: an open tube is finished and shut, an empty one is loaded
	bool UnderQuick(PlayerPawn p)
	{
		if (!HasUnder() || (uLoaded && !uOpen && uPull <= 0)) return false;
		bool stood = uOpen || uPull > 0;
		if (!uIn && !uLoaded)
		{
			if (!UnderAmmo(p)) return false;
			UnderPay(p, 1); uIn = true;
			Say3(p, "load");
		}
		if (uFired) { if (stood) uFired = false; else UnderCase(p); }      // (an open one has let it fall already)
		uLoaded = true; uIn = false; uHand = 0; uOpen = false; uHeld = false; uFree = false; uPull = 0; uPullWas = 0;
		if (stood) Say3(p, "close");
		WOSF_At.Buzz(p, side, 0.6, 3);
		return true;
	}
	void Say3(PlayerPawn p, String what) { Sound s = "wosf/under/" .. what; p.A_StartSound(s, CHAN_AUTO, CHANF_OVERLAP); }
	void UnderCase(PlayerPawn p)
	{
		uFired = false;
		Name n = "WOSF_UnderCase"; class<Actor> c = n;
		if (!c || !WOSF_At.Good(p, side)) return;
		let a = Actor.Spawn(c, WOSF_At.At(p, side, UnderAt(uFrame + 3) - (0, 0, 1)), ALLOW_REPLACE);
		if (!a) return;
		Vector3 d = WOSF_At.Way(p, side, (1, 0, 0)), o = WOSF_At.Way(p, side, (0, -0.53, -0.85));
		a.angle = atan2(d.y, d.x); a.pitch = -asin(clamp(d.z, -1, 1)); a.target = p; a.vel = p.vel + o * 2.0;
	}
	// a hand that is taken away takes nothing with it: what was home in the tube is paid back
	void UnderDrop(PlayerPawn p)
	{
		if (uIn && p) UnderPay(p, -1);
		uIn = false; uHand = 0; uOpen = false; uHeld = false; uFree = false; uPull = 0; uPullWas = 0; uTrig = true; uTake = true;
	}
	void UnderOff(PlayerPawn p) { if (p && p.player) { p.player.SetPsprite(L_UTUBE + side * 30, null); p.player.SetPsprite(L_UROUND + side * 30, null); } }

	// true: that hand is busy here, and nothing else hears it
	bool Under(PlayerPawn p, bool byHand, bool take, Vector3 hand)
	{
		uPullWas = uPull; uRearWas = uRear; uAtWas = uAt; uNoseWas = uNose; uSideWas = uSide;
		bool trg = (p.player.cmd.buttons & (side ? BT_ATTACK : BT_OFFHANDATTACK)) != 0, trgNow = trg && !uTrig, takeNow = take && !uTake;
		uTrig = trg; uTake = take;
		if (!HasUnder()) { if (uPull > 0 || uIn) UnderDrop(p); return false; }
		if (!byHand || modding || partIn != 'None' || racking || (phase != IDLE && phase != EMPTY)) { uHeld = false; uHand = 0; return false; }      // (a magazine has the hand)
		if (phase == EMPTY && loading == MAGAZINE && uHand == 0) { uHeld = false; if (!uOpen) { uPull = 0; uFree = false; } return false; }      // the magazine is out: the hand is for the magazine, whatever the tube does
		double by = assist / 1.5;                                 // Reload Assist, as everywhere; at its own setting these are BD22 Reloaded's own numbers
		// the latch
		if (braced && trgNow && uPull <= 0 && !uFree && uHand == 0) { uFree = true; Say3(p, "latch"); WOSF_At.Buzz(p, 1 - side, 0.4, 2); }
		// the tube
		Vector3 bore = UnderAt(0);
		double along = clamp(hand.x, bore.x + uBack + uPull, bore.x + uFront + uPull);
		bool on = (hand - (along, bore.y, bore.z)).Length() < (uHeld ? U_LEAVE : U_NEAR) * by;
		bool wants = uOpen ? uHand == 0 && on && (trg || braced) : braced && uHand == 0 && (uFree || uPull > 0);
		if (uHeld && !wants) uHeld = false;
		else if (!uHeld && wants) { uHeld = true; uGrab = hand.x - uPull; }
		if (uHeld)
		{
			double n = hand.x - uGrab;
			if (n < 0) { uGrab = hand.x; n = 0; }
			else if (n > uTravel) { uGrab = hand.x - uTravel; n = uTravel; }
			uPull = n;
		}
		if (!uOpen && uPull >= U_OPEN * uTravel)
		{
			uOpen = true;
			Say3(p, "open"); WOSF_At.Buzz(p, 1 - side, 0.7, 3); WOSF_At.Buzz(p, side, 0.3, 2);
			if (uFired) UnderCase(p);
		}
		if (uOpen && uPull <= U_SHUT * uTravel)
		{
			uPull = 0; uOpen = false; uHeld = false; uFree = false;
			if (uIn) { uIn = false; uLoaded = true; }
			Say3(p, "close"); WOSF_At.Buzz(p, 1 - side, 0.8, 3); WOSF_At.Buzz(p, side, 0.4, 2);
		}
		// let go before it has opened: it goes home and locks, however far it was out. (It locked only within 6 mm of home; pulled out further and let go it stayed loose, and every press of that hand was the launcher's from then
		// on: the magazine could be dropped and none taken. The owner, 2026-12-30: "can drop mag but cannot get one")
		if (!uOpen && !trg && !uHeld) { uPull = max(0, uPull - 1.5); if (uPull <= 0) uFree = false; }
		// the round: it stands in the fist, nose up the grip
		Vector3 nose = (InMe(p, WOSF_At.At(p, 1 - side, (-1.5, 0, 5.8))) - hand).Unit(), left = (InMe(p, WOSF_At.At(p, 1 - side, (-1.5, 10, -4.2))) - hand).Unit();
		uNose = nose; uSide = left; uAt = hand;
		double home = bore.x + uBack + uPull + uSeat, rear = hand.x - nose.x * uSpan / 2, aside = (hand.y - bore.y, hand.z - bore.z).Length();
		if (uHand == 0)
		{
			if (takeNow && uOpen && !uHeld && !uIn && !uLoaded && !braced && (hand - (bore.x + (uFrame + uBack + uPull + uSeat) / 2, bore.y, bore.z)).Length() >= U_POUCH
				&& (WOSF_At.Opt(p, "pouch", 0) == 0 || (side ? p.AttackPos.z : p.OffhandPos.z) < Brow(p) - 0.4 * WOSF_At.HisOwn(p, 'vr_vunits_per_meter', 34) / WOSF_At.PS()))
			{
				if (UnderAmmo(p)) { uHand = U_CARRY; uAtWas = uAt; uNoseWas = uNose; uSideWas = uSide; Say(p, "magup", 0.8); WOSF_At.Buzz(p, 1 - side, 0.4, 2); }
				else { Say(p, "dry"); WOSF_At.Buzz(p, 1 - side, 0.5, 3); }
			}
		}
		else if (uHand == U_CARRY)
		{
			if (!take || !uOpen) uHand = 0;                       // back in the pocket: nothing was taken yet
			else if (aside < U_IN * by && nose.x > cos(U_ANGLE) && hand.x > bore.x + uFrame - 4 && hand.x < home + uSpan / 2 + 2)
			{
				uHand = U_INSERT; uRear = clamp(rear, bore.x + uFrame - uSpan, home); uRearWas = uRear;
				WOSF_At.Buzz(p, 1 - side, 0.4, 2);
			}
		}
		else
		{
			uRear = clamp(rear, bore.x + uFrame - uSpan, home);
			if (uRear >= home - U_SEAT || (!take && uRear >= home - uSpan / 2))      // (let go half in: it slides home)
			{
				uHand = 0;
				if (UnderAmmo(p)) { UnderPay(p, 1); uIn = true; Say3(p, "load"); WOSF_At.Buzz(p, 1 - side, 0.8, 3); WOSF_At.Buzz(p, side, 0.3, 2); }
			}
			else if (!take || !uOpen) uHand = 0;
			else if (aside > U_OUT * by || hand.x < bore.x + uFrame - 10) uHand = U_CARRY;
		}
		return uHeld || uHand > 0 || (uFree && braced) || (uOpen && on);      // only while that hand is at it. An open tube and a hand elsewhere: the magazine may have it
	}

	// ---- what is drawn: the tube and the round, each where it is
	void UnderLayers(PlayerPawn p)
	{
		bool on = HasUnder() && fitted[FRONT] != 'None';
		Part(p, L_UTUBE, fitted[FRONT], fitLook[FRONT], on, 11);
		Part(p, L_UROUND, fitted[FRONT], fitLook[FRONT], on && (uHand > 0 || uIn || (uLoaded && uPull > 0)), 12);
	}
	clearscope double UnderPull(double f) { return uPullWas + (uPull - uPullWas) * f; }
	ui Vector3, Vector3 UnderLay(Vector3 t, Vector3 r, int layer, double f)
	{
		[t, r] = Placed(t, r, PSP_WEAPON, f);
		Vector3 base = Place(FRONT);
		if (layer == L_UTUBE || uHand == 0) return t + Off(base + (UnderPull(f), 0, 0)), r;
		if (uHand == U_INSERT) return t + Off(base + (uRearWas + (uRear - uRearWas) * f - base.x - uBack - uSeat, 0, 0)), r;
		// in the fist: its middle in the palm, its nose up the grip, whatever the gun does. The same sum as Swayed's (sways.zs)
		double w = WOSF_At.HisOwn(PlayerPawn(owner), 'vr_weaponScale', 1);
		Vector3 sx = (uNoseWas + (uNose - uNoseWas) * f).Unit(), sy = uSideWas + (uSide - uSideWas) * f, m = (uBack + uSeat + uSpan / 2, 0, uHigh);
		sy = (sy - sx * (sy dot sx)).Unit();
		Vector3 sz = sx cross sy, b = uAtWas + (uAt - uAtWas) * f - sx * m.x - sy * m.y - sz * m.z;
		Vector3 cx = (sy.y, sy.z, -sy.x), cy = (sz.y, sz.z, -sz.x), cz = -(sx.y, sx.z, -sx.x), pv = Pivot(), d = (b.y, b.z, -b.x) * w - pv;
		return pv + (cx dot d, cy dot d, cz dot d), Angles(cx, cy, cz);
	}
}
// What falls out of it is the set's own actor, WOSF_UnderCase (a WOSF_Casing), found by its name; what it shoots is what the part says (`fires=`).
