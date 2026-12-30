// WHAT FEEDS IT, AND HOW A HAND WORKS IT (docs/WORK_ORDER_NEW_WEAPONS.md, job 5; his "write all jobs", 2026-12-24 14:55). Written, never run.
//
// WORKED BY HAND, after the owner's Venturous weapons (weaps.zip, rjsv_bolt, _action, _clip, _device). They all go through the pump's way of being due, by hand or by themselves, so the Shotgun Pump and
// One-Hand Action settings hold for them too. Gun(works='pump', action=...):
//   bolt    take the handle, turn it up, draw it back: the empty flies out. Push it home and turn it down. Let go half way and it stays where it is
//   lever   flick the gun up: it goes right round the fingers in its loop and comes back loaded. With both hands on it the lever works by itself. rack is then degrees, hinge the pin it turns on
//   draw    take the string and haul it back to the claw: it stays there till the shot. limbs= bend with it
//   crank   (with a handle) after the magazine goes in, take the knob and turn it right round: that loads the first round. Works from either side and with either hand; each click is felt. Let go half way and it
//           stays where it is, to be gone on with. It does not turn back past its last click. Nobody to turn it (a gun in each hand, the reload button, a flick): it goes round by itself. Stock: no turning at all
//   slam    (with a pump) hold the trigger while you pump, and it goes off as it shuts
// AND: strip   cartridges on a clip: stand it over the open action and press down, each with its click
//      bound   two magazines back to back: pull it out, and what goes back in is the other one
//      mixed   kinds of shell in one tube, in the order they went in: Shot(on='shell'); the switch says which one the hand takes next
//      build   hold the trigger, and it gathers; let go, and it goes with what it has. full= is what it shoots when it has all of it
//      hotShots, coolTics   it runs hot, and stops till it has cooled. The reload button lets the steam off
//      shares  so many shots out of one round of ammo
//      fuseAt  a touch-hole: the trigger lights it, or the other hand does, and it goes off when the fuse is down (with `charge`)
extend class WOSF_Gun
{
	// it fills itself, and is quiet enough to. Two of a kind drink from one pocket: while the one in the main hand fills it, the other does not, or it would go twice as fast as with one
	clearscope bool Refills() const { return refillBy > 0 && loading == BELT && holding == 0 && sinceShot > refillEach; }
	bool Mains(PlayerPawn p) const { let o = WOSF_Gun(p.player.ReadyWeapon); return o && o != self && o.feed == feed && o.Refills(); }
	const ACT_PUMP = 0; const ACT_BOLT = 1; const ACT_LEVER = 2; const ACT_DRAW = 3; const ACT_CRANK = 4;
	const CLICK = 30.0;                                         // degrees from one click of a crank to the next
	int crankWay; double crankSeen, crankTo;                             // 1: the knob goes from ahead of the axle up over it and back; -1: from ahead down under it. rack is degrees
	const L_LIMB = 2492; const LIFTED = 0.85; const LAID = 0.15;
	int acts; double liftDeg, lift, liftWas, liftFrom, limbCm; bool slamFire, strip, bound, mixed, selfWork, strung, half0;
	int half, stripIn; bool pressOn;                                          // rounds in the magazine that is bound to the one in the gun; how many of a clip are in
	Array<int> order; int chamberIs; bool chamberHad;           // which kind each shell in the tube is, the last one in at the end; and the one in the chamber
	bool kShell[SHOTKINDS];
	int buildOf[WHOSE]; double leastOf[WHOSE]; Name fullOf[WHOSE]; int holding, holdKind; double power; bool letFly;
	int hotShots, coolTics; double heatNow; bool tooHot, venting; int coolFor; int shares, shareN; Vector3 fuseAt;
	int lever;                                                  // tics of its turn round the hand

	bool Stays() { return acts == ACT_CRANK || (acts == ACT_BOLT && !selfWork) || (acts == ACT_DRAW && strung); }
	double BoreAngle(Vector3 h) { return atan2(h.z - muzzleAt.z, h.y - muzzleAt.y); }          // the angle of a place about the bore
	Vector3 KnobNow() { return KnobBy(rack, lift); }
	clearscope Vector3 KnobBy(double ra, double li)             // and between two tics, for the hand that is drawn on it
	{
		if (acts == ACT_CRANK) return CrankAt(ra);
		if (acts != ACT_BOLT) return knobAt - (ra, 0, 0);
		double a = -liftDeg * li, s = sin(a), c = cos(a);
		Vector3 d = knobAt - (0, muzzleAt.y, muzzleAt.z);
		return (d.x - ra, muzzleAt.y + d.y * c - d.z * s, muzzleAt.z + d.y * s + d.z * c);
	}
	// A CRANK. Its axle goes across the gun, through hingeAt
	double CrankAngle(Vector3 h) { return atan2(h.z - hingeAt.z, h.x - hingeAt.x); }
	clearscope Vector3 CrankAt(double turned)                    // where its knob is
	{
		double a = turned * crankWay, s = sin(a), c = cos(a); Vector3 d = knobAt - hingeAt;
		return hingeAt + (d.x * c - d.z * s, d.y, d.x * s + d.z * c);
	}
	bool CrankDue() { return !chamber && magIn && rounds > 0; }
	// WOUND FOR EVERY SHOT, and not only for a new magazine ("OH DO I WIND IT BETWEEN SHOTS?!?!", "Yes and yes and yesssss", 2026-12-26): the gun says how it starts (Gun(winds=)), the menu row Wind It has the last word
	bool windsShot;
	bool WindEach() { let p = PlayerPawn(owner); return acts == ACT_CRANK && p && WOSF_At.Opt(p, "wind_" .. grip, windsShot) != 0; }
	// the reload button on a gun that only wants its turn: it goes round by itself. (It was treated as a slide that stands open, and was ready with no turn at all; half turned, its magazine dropped. Read, 2026-12-26)
	bool WindSelf()
	{
		if (acts != ACT_CRANK || Direct() || !CrankDue() || phase != IDLE || racking || kick > 0.3 || low > 0) return false;
		phase = BYSELF; clock = 32; return true;
	}
	bool LostCrank(Vector3 hand) { return (hand - KnobNow()).Length() > max(16, GRAB * assist + 6); }
	void CrankHand(PlayerPawn p, Vector3 hand)
	{
		if (((hand.x, hand.z) - (hingeAt.x, hingeAt.z)).Length() < 1.5) return;      // right on the axle: it points nowhere, and the angle would jump
		double now = CrankAngle(hand), go = clamp(Actor.DeltaAngle(crankSeen, now), -75, 75) * crankWay;
		crankSeen = now;
		int was = int(rack / CLICK);
		// a ratchet: back to the last click, and no further. Where the HAND is goes on being counted, up to a click and a half behind it: else every twitch forward was kept and every one back forgotten, and a hand that
		// only held it and shook wound it up (reckoned before it ever ran, tests/crank_sums.py)
		crankTo = max(crankTo + go, was * CLICK - CLICK * 1.5);
		rack = max(crankTo, was * CLICK);
		if (rack >= rackCm - CLICK * 0.5) { CrankDone(p); return; }
		if (int(rack / CLICK) > was) { Say(p, "tick", 0.6); WOSF_At.Buzz(p, 1 - side, 0.45, 2); }
	}
	void CrankDone(PlayerPawn p)
	{
		rackWas -= rackCm;                                         // (drawn on from there, and not all the way back in one tic)
		rack = 0; racking = false; pulled = false; locked = false;
		Feed1(); Say(p, "rack"); Say(p, "close", 0.8);
		WOSF_At.Buzz(p, 1 - side, 0.9, 4); WOSF_At.Buzz(p, side, 0.5, 3);
	}
	// the hand on a bolt's handle: round first, then back
	void TakeBolt(Vector3 hand) { liftFrom = Actor.DeltaAngle(BoreAngle(KnobNow()), BoreAngle(hand)); grabAt = hand.x + rack; }
	bool LostBolt(Vector3 hand) { return (hand - KnobNow()).Length() > max(24, GRAB * assist + 9); }
	void BoltHand(PlayerPawn p, Vector3 hand)
	{
		double q = clamp(-Actor.DeltaAngle(BoreAngle(knobAt), BoreAngle(hand) - liftFrom) / max(1, liftDeg), 0, 1), was = lift;
		if (rack < 0.4) lift = q; else lift = 1;
		if (lift > LIFTED) { if (rack == 0) grabAt = max(grabAt, hand.x); grabAt = clamp(grabAt, hand.x, hand.x + rackCm); rack = clamp(grabAt - hand.x, 0, rackCm); }      // the hand has it from up to 16 cm off, and goes on to the knob: it does not owe that way (the pump has this line too)
		else rack = 0;
		if ((was > LIFTED) != (lift > LIFTED)) { Say(p, "tick", 0.5); WOSF_At.Buzz(p, 1 - side, 0.4, 2); }
	}
	// ---- every tic, after the loading (Tend)
	void ActionTick(PlayerPawn p, bool byHand, bool press, bool relPress, Vector3 hand)
	{
		liftWas = lift;
		if (bound && !half0 && !Direct()) { half0 = true; half = Take(clipSize); }
		if (acts == ACT_CRANK && rack > 0 && !racking && !CrankDue()) rack = max(0, rack - 20);      // the magazine was taken out half way through: it runs back, and the next one wants a whole turn
		if (acts == ACT_BOLT && !racking)
		{
			if (!byHand && (rack > 0 || lift > 0) && phase != BYSELF) selfWork = true;       // nobody to shut it: it shuts itself
			if (selfWork || phase == BYSELF || Direct()) lift = rack > 0.2 || (phase == BYSELF && clock > 32) ? min(1, lift + 0.34) : max(0, lift - 0.34);
			if (selfWork && rack == 0 && lift == 0) selfWork = false;
		}
		if (acts == ACT_BOLT && pulled && rack < 0.4 && lift < LAID) { rack = 0; pulled = false; locked = false; Feed1(); Say(p, "close", 0.9); WOSF_At.Buzz(p, 1 - side, 0.8, 3); WOSF_At.Buzz(p, side, 0.5, 2); }
		if (acts == ACT_DRAW && !Direct())
		{
			if (pulled && rack > rackCm * RACKED && !strung) { strung = true; racking = false; pulled = false; spent = false; rack = rackCm; Feed1(); Say(p, "close", 0.9); WOSF_At.Buzz(p, 1 - side, 0.8, 3); WOSF_At.Buzz(p, side, 0.6, 3); if (phase == BYSELF) phase = IDLE; }
			if (strung && !chamber) { strung = false; if (rounds > 0 || spent) spent = true; }
			if (strung) rack = rackCm;
			else if (!racking && phase != BYSELF && rack > 0) rack = max(0, rack - rackCm / 2);
		}
		if (acts == ACT_LEVER)
		{
			bool due = pulled || spent || (!chamber && rounds > 0);
			if (lever > 0)
			{
				lever--;
				double q = 1 - lever / 13.0;
				twirl = lever == 0 ? 0 : 360 * (q * q * (3 - 2 * q)); if (lever == 0) twirlWas = 0;
				rack = rackCm * clamp(sin(180 * clamp((q - 0.08) / 0.8, 0, 1)) * 1.25, 0, 1);
				if (!pulled && rack > rackCm * RACKED) { pulled = true; Say(p, "rack"); WOSF_At.Buzz(p, side, 0.7, 3); Eject(p); }
				if (lever == 0) { rack = 0; if (pulled) { pulled = false; Feed1(); Say(p, "close", 0.9); WOSF_At.Buzz(p, side, 0.9, 3); } }
			}
			else if (due && !Direct() && !opened && kick < 0.4 && (phase == IDLE || phase == EMPTY) && rounds + spent > 0)
			{
				if (!braced && nod > 7 && nod < 60 && cantLeft == 0 && WOSF_At.Good(p, side)) { lever = 13; tricks++; Say(p, "twirl", 0.7); }
				else if (braced && kick < 0.15 && rounds > 0 && rack == 0) { phase = BYSELF; clock = 32; }
			}
		}
		Sorted(p);
		if (Refills() && level.maptime % refillEach == 0 && !Endless() && !(side && Mains(p)))
		{
			let a = feed ? Ammo(p.FindInventory(feed)) : null; int room = a ? a.MaxAmount - a.Amount : 0;
			if (!a && feed) GiveBack(refillBy); else if (room > 0) GiveBack(min(refillBy, room));
		}
		// ---- heat
		if (hotShots > 0)
		{
			if (relPress && heatNow > 0.25 && !venting) { venting = true; Say(p, "hot", 0.9); WOSF_At.Buzz(p, side, 0.5, 8); }
			if (++coolFor > 14 || tooHot || venting) heatNow = max(0, heatNow - (venting ? 3.5 : 1.0) / max(1, coolTics));
			if (heatNow >= 1 && !tooHot) { tooHot = true; Say(p, "hot"); WOSF_At.Buzz(p, side, 1.0, 12); p.A_Print("Too hot"); }
			if (tooHot && heatNow < 0.35) { tooHot = false; Say(p, "tick", 0.8); WOSF_At.Buzz(p, side, 0.6, 2); }
			if (venting && heatNow <= 0.02) venting = false;
			if (heatNow > 0.35)
			{
				let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
				Vector3 m = WOSF_At.At(p, side, Nose()), d = m - p.pos;
				if (air && air.fx) { air.Wisp(m, int(60 * heatNow)); if (tooHot || venting) air.Later(m, WOSF_At.Way(p, side, (0, 0, 1)), p.vel, 1, 6, 0.3, 0xD8D4CE); }
				else if (level.maptime % (tooHot || venting ? 2 : 5) == 0) p.A_SpawnParticle(0xB0ACA6, 0, 30, 2.4, 0, d.x, d.y, d.z, frandom[Trick](-0.2, 0.2), frandom[Trick](-0.2, 0.2), 0.5, 0, 0, 0.01, 0.35, -1, 0.14);
			}
			heat = max(heat, heatNow); heatWas = heat;
		}
		// ---- a touch-hole
		if (fuseAt.Length() > 0)
		{
			if (building > 0) for (int i = 0; i < 3; i++)
			{
				let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
				if (air) air.Speck(WOSF_At.At(p, side, fuseAt), (frandom[Trick](-1.2, 1.2), frandom[Trick](-1.2, 1.2), frandom[Trick](0.4, 2.2)) + p.vel, 9, frandom[Trick](0.5, 1.3), i ? 0xFFC860 : 0xFFFFFF, 1, (0, 0, -0.2));
			}
			else if (byHand && press && chargeTics > 0 && CanShoot() && (hand - fuseAt).Length() < 7 * assist) { WOSF_At.Buzz(p, 1 - side, 0.6, 5); p.player.SetPsprite(Psp(), FindState("Build")); }
		}
	}
	// ---- MIXED SHELLS. Nothing that loads or feeds has to know: it is read off what changed since the last tic
	int NextShell() { return sel >= 2 && sel - 2 < kindN && kShell[sel - 2] ? sel - 1 : 0; }
	void Sorted(PlayerPawn p)
	{
		if (!mixed) return;
		int next = NextShell();
		if (chamber && (!chamberHad || rounds < order.Size()))
		{
			if (rounds < order.Size() && order.Size() > 0) { chamberIs = order[order.Size() - 1]; order.Pop(); } else chamberIs = next;
		}
		chamberHad = chamber;
		while (order.Size() < rounds) order.Push(next);
		while (order.Size() > rounds) order.Pop();
	}
	// which kind goes now
	int InChamber() { int k = chamberIs; return k > 0 && KindHere(k - 1) ? k : 0; }

	// ---- HOLD AND LET GO. In place of the shot (A_Shoot): the hand has to let go of the trigger first
	bool Gathers(PlayerPawn p, int k)
	{
		if (buildOf[k] <= 0) return false;
		if (letFly) { letFly = false; holding = 0; return false; }
		holding = 0; holdKind = k; power = 0;
		p.player.SetPsprite(Psp(), FindState("Gather"));
		return true;
	}
	action void A_Gather()
	{
		let w = invoker; let p = PlayerPawn(self);
		int all = max(1, w.buildOf[w.holdKind]), b = w.holdKind > 0 && w.kAlt[w.holdKind - 1] ? w.Alts() : w.Fires();
		w.holding++;
		double was = w.power; w.power = min(1.0, double(w.holding) / all);
		if (int(was * 4) != int(w.power * 4)) { w.Say(p, "tick", 0.4 + 0.5 * w.power); WOSF_At.Buzz(p, w.side, 0.3 + 0.6 * w.power, w.power >= 1 ? 8 : 3); }
		else if (w.holding % 6 == 0) WOSF_At.Buzz(p, w.side, 0.1 + 0.3 * w.power, 3);
		w.heat = w.power; w.shake = 0.10 + 0.25 * w.power;
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (air)                                                // light drawn in to the mouth
		{
			Vector3 m = WOSF_At.At(p, w.side, w.Nose()); Color c = w.glowOf[w.holdKind];
			for (int i = 0; i < 1 + int(3 * w.power); i++) { Vector3 o = air.Any() * (8 + 14 * w.power); air.Speck(m + o, p.vel - o * 0.12, 8, 1.3, c, 0.9); }
			air.Speck(m, p.vel, 2, 3 + 9 * w.power, c, 0.8); air.Speck(m, p.vel, 2, 1 + 4 * w.power, 0xFFFFFF, 1);
		}
		if (player.cmd.buttons & b) return;
		w.shake = 0; w.letFly = true;
		if (w.holdKind > 0 && w.kAlt[w.holdKind - 1]) w.altAsk = w.holdKind;
		player.SetPsprite(w.Psp(), w.FindState("Shoot"));
	}
	double Share01(int k) { return buildOf[k] > 0 ? leastOf[k] + (1 - leastOf[k]) * power : 1; }
	// one shot more on the barrel
	void Warms() { if (hotShots > 0) { heatNow += 1.0 / hotShots; venting = false; coolFor = 0; } }

	// ---- A CLIP, pressed down into the gun (LoadShells)
	bool ActionOpen() { return acts != ACT_BOLT || rack > rackCm * 0.8; }
	bool Pressing(PlayerPawn p, bool off, bool byHand, Vector3 hand)
	{
		if (!strip) return false;
		if (phase == CARRY && !pressOn && byHand && off && ActionOpen() && away && HeldNear(p, wellAt) < PORT_NEAR * assist)
		{
			pressOn = true; stripIn = 0; pullFrom = Up(hand);
			Say(p, "magslap", 0.5); WOSF_At.Buzz(p, 1 - side, 0.5, 2);
			return true;
		}
		if (!pressOn) return false;
		if (stripIn == 0 && off && byHand)                      // none of it is in yet: a hand that comes up past the gun takes the clip along, and the press counts from its highest place. Out of reach it is carried again, not lost
		{
			pullFrom = min(pullFrom, Up(hand));
			if (HeldNear(p, wellAt) > PORT_AWAY * assist) { pressOn = false; return true; }
		}
		double down = (Up(hand) - pullFrom) * 2;                // the rounds go twice as far as the hand
		if (!off || !byHand || down < -10) { if (clock > 0) GiveBack(clock); clock = 0; phase = IDLE; pressOn = false; if (!hasRack) Feed1(); return true; }
		int n = clamp(int(down / 0.95), 0, 40);
		if (n > stripIn && clock > 0)
		{
			stripIn++; rounds++; clock--;
			Say(p, "tick", 0.7); WOSF_At.Buzz(p, 1 - side, 0.5, 1); WOSF_At.Buzz(p, side, 0.2, 1);
			if (clock == 0 || rounds >= Cap()) { Say(p, "magin"); WOSF_At.Buzz(p, 1 - side, 1.0, 4); if (clock > 0) GiveBack(clock); clock = 0; phase = IDLE; pressOn = false; if (!hasRack) Feed1(); }
		}
		return true;
	}
	void WorkOff()                                             // put away
	{
		holding = 0; power = 0; letFly = false; lever = 0; venting = false; pressOn = false; selfWork = false;
		if (acts == ACT_BOLT) { if (pulled) { pulled = false; spent = false; Feed1(); } lift = 0; liftWas = 0; }
	}
}
