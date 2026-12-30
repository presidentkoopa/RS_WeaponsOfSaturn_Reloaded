// WEAPONS THAT ARE NOT GUNS (docs/WORK_ORDER_NEW_WEAPONS.md, job 6; his "write all jobs", 2026-12-24 14:55). Written, never run. Each is a gun all the same: the same hands, layers, menu, slots, wheel.
//
//   works='blade'    it cuts by being swung, by BD22 VR Reloaded's rules (docs/MELEE.md: his word, 2026-12-24 17:15). long: a sword, that needs a real swing and takes two hands. Its trigger does nothing
//                    unless he says so in the menu, or has no hand to swing with. Where it also has a shot of its own (missile=, comes=): hold the
//                    trigger and swing, and what is in it goes the way the blade went; a beam, a flame or a stream just pours while the trigger is held (rjsv_rite.zs)
//   works='throw'    hold the trigger, swing, let go: it goes where the hand threw it. The throw is the RSQ series' own (throw.zs, whole). It sticks, lies there to be taken, comes back, or goes off.
//                    With a fuse: it is lit by the trigger, or the other hand's trigger at the end of the fuse; held too long, it goes off there (rjsv_thrown.zs). With an edge, it cuts too
//   works='place'    hold the trigger and a ring of light stands on the floor, green where it fits and red where it does not; let go, and it is there (RSQ Gadgets)
//   works='shield'   stops their shots and not yours. Their missiles fall at it, or go back
class WOSF_BladeKind : WOSF_Gun abstract
{
	Name hurtKind;                                              // what kind of hurt its edge does, by the parent's word (Coltello); none: Melee
	double edge;                                                // the damage of a cut; 0: it does not cut
	int againTics; Vector3 lowAt;                               // where the blade begins (muzzleAt: its tip)
	bool throws, returns, lays; double weighs; int fuseTics;    // thrown, and then: comes back; lies there to be taken. kg. A fuse
	double swingBy; bool longOne, faced; Vector3 faceAt;        // how hard it has to be swung (axe 3, sword 3.5); a sword; the way its one edge looks (none: any side will do)
	int whoosh, chopping, castWait, scrape; bool inWall, bracedWas;
	double tipFast, cutPower;                                   // the tip: metres a second; and as a share of what cuts
	transient WOSF_ThrowRelease thrower; bool aiming; int goneFor, lit; WOSF_Charge flying;
	// A BLADE THAT HITS AS ITS PARENT'S DOES (Gun(blow=, hard=, pause=)): so many eyes of a die times a number for a quick blow, a number of its own for a hard one, and a rest after each as long as the parent's
	// takes. One body a blow, as a punch of Doom's has it, and Berserk adds what the parent adds: nothing. How hard is his arm: from 1.6 times what a swing needs it is a hard one
	int dieLo, dieHi, dieBy, hardHit, pauseQuick, pauseHard, blowTill; const HARD = 1.6;
	bool Resting() { return dieBy > 0 && level.maptime < blowTill && blowTill - level.maptime <= max(pauseQuick, pauseHard); }      // (a level begun anew counts from nought)
	int Blow_(bool hard_) { return hard_ && hardHit > 0 ? hardHit : random[Trick](dieLo, dieHi) * dieBy; }
	String heldKinds; Name burstKind;                          // itself, with a fuse: the parent's actors by how long it has burned in the hand, one behind the other; and what is there when it was held too long
	Name HeldKind()
	{
		if (heldKinds == "" || fuseTics < 1) return 'None';
		Array<String> k; heldKinds.Split(k, ","); if (k.Size() < 1) return 'None';
		return k[clamp(int(ceil(double(max(0, lit - lightsFor)) * (k.Size() - 1) / fuseTics)), 0, k.Size() - 1)];
	}
	int lightsFor; bool owes;                                   // the parent takes so long to light it, and none leaves the hand before (Ashes: 38 tics); owes: let go of too soon with no hand to read, it goes when it burns
	bool Lighting() { return itself && lit > 0 && lit <= lightsFor; }
	Name helpLit, helpLaid;                                     // (gun.zs, Helper)
	override Name Helper() { return Hidden() ? 'None' : Lighting() ? helpLit : laying ? helpLaid : 'None'; }
	void Helped(PlayerPawn p)                                   // (the class is only in a set that has things, so it is looked up by its name)
	{
		if (side || Helper() == 'None') return;
		String s = "WOSF_Things"; class<Inventory> k = s; if (k && !p.FindInventory(k)) p.GiveInventory(k, 1);
	}
	bool itself, second; Name otherKind;                        // what is thrown is the parent's OWN actor, with its own fuse and its own blast, and nothing of ours round it (Gun(itself=True)); alt fire throws another (other=)
	Default { +WEAPON.MELEEWEAPON }
	override bool Remote() { return edge <= 0 && Super.Remote(); }        // (alt fire throws an axe; it does not set off those that stick in a wall)
	const LEAST = 2.4;                                          // metres a second at the tip: what lets a shot out of a blade that has one
	bool Casts() { return missileKind != 'None' || lineOf[0] != LN_NONE; }
	override bool Hidden() { return throws && (goneFor > 0 || flying || (!returns && (!Any() || !Mine2()))); }
	// ONE OF A COUNT IN EACH HAND: the count is what he HAS, those in his hands with it. With one left, the hand that threw last has none (BD22 VR Reloaded's axes)
	int threwAt;
	bool Mine2()
	{
		let p = PlayerPawn(owner);
		if (!p || !p.player || Endless() || Spare() > 1) return true;
		let o = WOSF_BladeKind(side ? p.player.ReadyWeapon : p.player.OffhandWeapon);
		if (!o || o == self || !o.throws || o.returns || o.feed != feed || o.goneFor > 0) return true;
		return threwAt != o.threwAt ? threwAt < o.threwAt : side == 0;
	}
	override bool Swing(PlayerPawn p)                           // the trigger
	{
		if (Hidden()) return true;
		if (throws) { aiming = true; second = false; return true; }
		bool ok = WOSF_At.Good(p, side);
		if (Casts() && ok) return true;                         // (Extra has it: it goes with the swing)
		if (edge > 0 && chopping == 0 && (!ok || WOSF_At.Opt(p, "bladetrig", 0))) { chopping = 9; struck.Clear(); Say(p, "swing", 0.8); }
		return true;
	}

	// ---- HOW THE BLADE HAS MOVED since it was last seen, FROM THE BODY: walking is no swing. The hand is the one of the frame that was drawn (HandFrom), not the pawn's: they are a tic apart, and that
	// difference is a cut at a run. A snap turn is taken out by the series' own guard (throw.zs), a slow one by asking whether the hand has just not been drawn since. A hand that comes late is spread over its tics
	Vector3 handWas, tipWas, lowWas2, offWas; double yawWas; bool had; int late; WOSF_ThrowTurnGuard guard;
	Vector3 goHand, goTip, goLow; int gap;                      // the way each has come, over `gap` tics; ahead, left, up of the body, map units
	bool Reads(PlayerPawn p, Vector3 a, Vector3 b)              // false: nothing new was seen
	{
		if (!guard) guard = new("WOSF_ThrowTurnGuard");
		guard.Note(p.angle);
		Vector3 at = side ? p.OffhandPos : p.AttackPos, h = WOSF_At.Round(WOSF_Game.HandFrom(p, side), -p.angle), o = WOSF_At.Round(WOSF_Game.HandFrom(p, 1 - side), -p.angle);
		Vector3 hb = WOSF_At.Round(b - at, -p.angle), ha = WOSF_At.Round(a - at, -p.angle), b0 = tipWas - handWas, a0 = lowWas2 - handWas, h0 = handWas;
		double turn = Actor.deltaangle(yawWas, p.angle);
		yawWas = p.angle; goHand = (0, 0, 0); goTip = (0, 0, 0); goLow = (0, 0, 0); gap = 1;
		if (!had) { handWas = h; tipWas = h + hb; lowWas2 = h + ha; offWas = o; had = true; late = 0; return false; }
		if (!guard.Active()) { double r = WOSF_ThrowTurnGuard.Rigid(h0, h, offWas, o); if (r != 0) { guard.Add(r); guard.Add(-r); } }
		double th = guard.Fit(h0, h), tw = guard.Fit(b0, hb);
		if (th != 0) h0 = WOSF_ThrowTurnGuard.TurnBy(h0, th);
		if (tw != 0) { b0 = WOSF_ThrowTurnGuard.TurnBy(b0, tw); a0 = WOSF_ThrowTurnGuard.TurnBy(a0, tw); }
		if (th == 0 && tw == 0 && abs(turn) > 0.01)
		{
			Vector3 h1 = WOSF_At.Round(h0, -turn), b1 = WOSF_At.Round(b0, -turn);
			if ((h + hb - h1 - b1).Length() < (h + hb - h0 - b0).Length()) { h0 = h1; b0 = b1; a0 = WOSF_At.Round(a0, -turn); }
		}
		Vector3 dh = h - h0, db = h + hb - h0 - b0, da = h + ha - h0 - a0;
		if (dh.Length() < 0.02 && db.Length() < 0.05 && late < 3) { late++; return false; }
		gap = late + 1; late = 0;
		handWas = h; tipWas = h + hb; lowWas2 = h + ha; offWas = o;
		if (db.Length() > 2.0 * WOSF_At.HisOwn(p, 'vr_vunits_per_meter', 34)) return false;       // a hand that lost its tracking
		goHand = dh; goTip = db; goLow = da;
		return true;
	}

	// ---- WHAT IS A SWING. An axe (3), a club, a knife: as long as it is fast, each body once, and it is over after two slow tics. A sword (3.5): a metre of its point's way at that speed before it cuts, and
	// a third of a second's rest after. Raising it to strike is none, and one edge has to lead. (melee.zs of BD22 VR Reloaded, RSVR_Hand.Tick)
	Array<Actor> struck; double arc; bool armed; int calm, swingFor, coolTill;
	const HOLD_BACK = 1.5; const RISES = 0.15; const LEADS = 0.5; const SWORD_ARC = 34.0; const SWORD_COOL = 12; const SWORD_CALM = 4; const AXE_FAR = 1.33;
	void Ends() { struck.Clear(); arc = 0; armed = false; calm = 0; swingFor = 0; }
	void Cuts(PlayerPawn p, Vector3 a, Vector3 b)
	{
		double need = swingBy * WOSF_At.HisOwn(p, 'vr_vunits_per_meter', 34) / 35.0 * max(0.2, WOSF_At.OptF(p, "swing", 3.0)) * HOLD_BACK;
		double went = goTip.Length() / gap, ps = WOSF_At.PS();
		cutPower = went / max(0.1, need);
		bool cuts = cutPower >= 1 && goTip.z / gap <= went * RISES && !Resting();
		if (cuts && faced)
		{
			Vector3 g = (goTip.x, goTip.y, goTip.z * ps);
			Vector3 e = WOSF_At.Round(WOSF_At.Way(p, side, TurnedWay(faceAt)), -p.angle);
			cuts = (g.Unit() dot e) >= LEADS;
		}
		if (longOne)
		{
			if (cuts && !armed && level.maptime < coolTill && level.maptime >= coolTill - SWORD_COOL) cuts = false;
			if (cuts) { calm = 0; arc += went * gap; if (arc >= SWORD_ARC) armed = true; }
			else if (++calm > SWORD_CALM) { if (armed) coolTill = level.maptime + SWORD_COOL; Ends(); }
			if (!armed) cuts = false;
		}
		else if (!cuts && ++calm > 2) { struck.Clear(); swingFor = 0; }
		if (cuts)
		{
			calm = 0;
			if (++swingFor == 1 && whoosh == 0) { Say(p, "swing", clamp(0.5 + cutPower * 0.25, 0.5, 1.0)); whoosh = 12; }
			// from where it was, the body's own way and a turn left out, to where it is. All but a sword reach a third further out than the metal (his 33%, 2026-10-29)
			Vector3 h = side ? p.OffhandPos : p.AttackPos, h0 = h - WOSF_At.Round(goHand, p.angle), a0 = a - WOSF_At.Round(goLow, p.angle), b0 = b - WOSF_At.Round(goTip, p.angle);
			double far = longOne ? 1 : AXE_FAR;
			Strikes(p, h0 + (a0 - h0) * far, h0 + (b0 - h0) * far, h + (a - h) * far, h + (b - h) * far, longOne ? 5 : 3, longOne ? 1 : cutPower >= 2.4 ? 3 : cutPower >= 1.6 ? 2 : 1);
		}
		if (turnsBack && cutPower >= 1 && !(dieBy > 0 && cutPower >= HARD)) SendsBack(p, a, b);      // (the parent's hard blow turns nothing back)
		if (cutPower > 0.4 && WOSF_At.Opt(p, "steps", 0)) Console.Printf("%s: %.2f of a swing, %.1f m/s%s%s", GetTag(), cutPower, tipFast, goTip.z / gap > went * RISES ? ", rising" : "", cuts ? String.Format(", cuts, %d hit", struck.Size()) : "");
		Walls(p, b);
	}
	// A BLADE THAT SENDS SHOTS BACK while it is swung (Gun(turns_back=True); the parent's A_SetReflective): what flies at him and meets the metal goes back the way it came, three quarters as fast as the engine's
	// own does it, and it is his. Between two swings, and held still, it is only metal
	bool turnsBack;
	void SendsBack(PlayerPawn p, Vector3 a, Vector3 b)
	{
		let it = BlockThingsIterator.Create(p, 128); Vector3 ab = b - a; double l2 = max(0.01, ab dot ab);
		while (it.Next())
		{
			let m = it.thing;
			if (!m || !m.bMissile || m.target == p || m is "WOSF_Charge" || m is "WOSF_Dropped" || m.vel.Length() < 1) continue;
			if (m.target && (m.target.player ? !deathmatch : m.target.bFriendly)) continue;
			Vector3 c = m.pos + (0, 0, m.height * 0.5); double near = 1e9;
			for (int i = 0; i < 3; i++) { Vector3 q = c + m.vel * (i * 0.5) - a; double k = clamp((q dot ab) / l2, 0, 1); near = min(near, (q - ab * k).Length()); }      // where it is, and where it is on its way to
			if (near > m.radius + 10) continue;
			m.vel = -m.vel * 0.75; m.angle += 180; m.pitch = -m.pitch; m.target = p; m.tracer = null; m.bSeekerMissile = false;
			Say(p, "clang"); Sparks(p, c, 8); WOSF_At.Buzz(p, side, 1.0, 4); kick = 0.3; kickWas = 0.2;
		}
	}
	void Strikes(PlayerPawn p, Vector3 a0, Vector3 b0, Vector3 a1, Vector3 b1, double pad, int times)
	{
		if (Resting()) return;                                  // (the trigger's own blow too)
		Array<Actor> who; Array<double> at;
		WOSF_Blow.Sweep(p, side, a0, b0, a1, b1, pad, 8, struck, who, at);
		if (who.Size() == 0) return;
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (longOne && braced) times *= 2;                      // both hands on the sword
		int n = max(1, int(edge * fHurt * times)) + (p.FindInventory("PowerStrength") ? 90 : 0);        // (berserk: Brutal Doom's blast of 90 on top)
		if (dieBy > 0)
		{
			bool hard_ = cutPower >= HARD; n = max(1, int(Blow_(hard_) * fHurt + 0.5)); blowTill = level.maptime + (hard_ ? pauseHard : pauseQuick);
			int near = 0; Vector3 hand = side ? p.OffhandPos : p.AttackPos;      // the nearest of them, and no other
			for (int i = 1; i < who.Size(); i++) if (who[i] && (!who[near] || level.Vec3Diff(hand, who[i].pos).Length() < level.Vec3Diff(hand, who[near].pos).Length())) near = i;
			Actor one = who[near]; double x = at[near * 3], y = at[near * 3 + 1], z = at[near * 3 + 2]; who.Clear(); at.Clear(); who.Push(one); at.Push(x); at.Push(y); at.Push(z);
		}
		Vector3 go = b1 - b0;
		if (air) { air.Doing(self, 0); air.Credit(self); }
		for (int i = 0; i < who.Size(); i++)
		{
			let v = who[i];
			if (!v || v.health <= 0) continue;
			struck.Push(v);
			Vector3 q = (at[i * 3], at[i * 3 + 1], at[i * 3 + 2]); Vector2 off = q.xy - v.pos.xy;
			if (off.Length() > v.radius) q.xy = v.pos.xy + off.Unit() * v.radius;
			q.z = clamp(q.z, v.pos.z + 1, v.pos.z + max(1, v.height - 1));
			bool dry = v.bNoBlood;
			Bloody(v);
			WOSF_Blow.Land(p, v, q, n, hurtKind == 'None' ? 'Melee' : hurtKind, go.xy, 3.0 * min(times, 3));
			if (air && air.fx && v && !dry) air.Bleed(v, q, go.Length() > 0.1 ? go.Unit() : (0, 0, 1), 0.8);
		}
		if (air) { air.Paid(self); air.Doing(null, 0); }
		Say(p, "hit"); WOSF_At.Buzz(p, side, 1.0, 5); if (braced) WOSF_At.Buzz(p, 1 - side, 0.8, 4);
		p.A_AlertMonsters(400);
		kick = 0.3; kickWas = 0.2;
	}
	// into a wall, at a speed that would have cut: it rings, it sparks, the hand feels it, and it is heard
	void Walls(PlayerPawn p, Vector3 b)
	{
		Vector3 h = side ? p.OffhandPos : p.AttackPos, w = b - h; double l = w.Length();
		if (l < 1) return;
		FLineTraceData t;
		p.LineTrace(VectorAngle(w.x, w.y), l, -asin(clamp(w.z / l, -1, 1)), TRF_THRUACTORS | TRF_ABSPOSITION, h.z, h.x, h.y, t);
		bool now = t.HitType == TRACE_HitWall || t.HitType == TRACE_HitFloor || t.HitType == TRACE_HitCeiling;
		if (now && !inWall && cutPower >= 1 && scrape == 0)
		{
			Say(p, "clang", 0.7); Sparks(p, t.HitLocation - t.HitDir * 2, 10); WOSF_At.Buzz(p, side, 0.8, 3); if (braced) WOSF_At.Buzz(p, 1 - side, 0.6, 3);
			p.A_AlertMonsters(400); scrape = 8;
		}
		inWall = now;
	}

	override void Extra(PlayerPawn p)
	{
		bool ok = WOSF_At.Good(p, side), held = (p.player.cmd.buttons & Fires()) && (side ? p.player.OffhandWeapon : p.player.ReadyWeapon) == self && low <= 0;
		Dries(p);
		if (whoosh > 0) whoosh--;
		if (scrape > 0) scrape--;
		if (castWait > 0) castWait--;
		if (goneFor > 0 && !flying) goneFor--;
		BothHold(p, braced && ok);                                 // both hands on it: the engine points it at the other one
		if (braced != bracedWas) { had = false; Ends(); bracedWas = braced; }           // another hold is no swing
		Vector3 a = WOSF_At.At(p, side, TurnedAt(lowAt)), b = WOSF_At.At(p, side, TurnedAt(muzzleAt)), go = (0, 0, 0);
		if (!ok || low > 0 || Hidden()) { had = false; tipFast = 0; cutPower = 0; Ends(); }
		else if (Reads(p, a, b))
		{
			go = WOSF_At.Round((goTip.x, goTip.y, goTip.z * WOSF_At.PS()), p.angle);
			tipFast = go.Length() / gap / WOSF_At.HisOwn(p, 'vr_vunits_per_meter', 34) * TICRATE;
			if (edge > 0) Cuts(p, a, b);
		}
		else if (late == 0) { tipFast = 0; cutPower = 0; }
		if (!Hidden())
		{
			if (chopping > 0)                                   // the trigger's own blow
			{
				if (chopping == 5) Strikes(p, a, b, a, b + WOSF_At.Way(p, side, (1, 0, 0)) * 30, 9, 1);
				chopping--; kick = chopping > 5 ? 0.4 : chopping > 2 ? -1.6 : -0.4;
				if (chopping == 0) struck.Clear();
			}
			if (Casts() && !throws) Cast(p, held, ok, b, go);
		}
		if (throws) Helped(p);
		if (throws) Throwing(p, held || (low <= 0 && AltKind() == 0 && (p.player.cmd.buttons & Alts()) && (side ? p.player.OffhandWeapon : p.player.ReadyWeapon) == self), ok);
	}
	// what is in it lets go: with the swing, or as long as the trigger is held
	void Cast(PlayerPawn p, bool held, bool ok, Vector3 tip, Vector3 go)
	{
		if (!held || castWait > 0) return;
		bool pours = Steady(0) || lineOf[0] == LN_ARC;
		if (!pours && ok && tipFast < LEAST) return;
		if (!Any()) { if (heldOver) return; heldOver = true; Say(p, "dry"); return; }
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (!air) return;
		castWait = restTics + 1; Take(max(1, perShot)); p.A_AlertMonsters();
		if (!pours || Begins(0)) Say(p, "fire");
		air.Doing(self, 0); air.Credit(self);
		if (lineOf[0] != LN_NONE) FireLine(p, air, 0, max(1, int(shotDamage * fHurt + 0.5)));
		else
		{
			Vector3 at, way; double cm;
			[at, way, cm] = Bore(p);
			if (ok && go.Length() > 0.1) { Vector3 g = go.Unit(); g.z /= WOSF_At.PS(); way = (g + way * 0.5).Unit(); }        // the way the blade went, and a little of the way it points
			class<Actor> k = missileKind;
			for (int i = 0; k && i < pellets; i++)
			{
				let m = Actor.Spawn(k, at, ALLOW_REPLACE);
				if (!m) continue;
				double yaw = VectorAngle(way.x, way.y) + (i - (pellets - 1) * 0.5) * 9, pit = -asin(clamp(way.z, -1, 1));
				m.target = p; m.angle = yaw; m.pitch = pit; m.vel = WOSF_Game.Line(yaw, pit) * m.Speed;
				if (m.SeeSound) m.A_StartSound(m.SeeSound, CHAN_VOICE);
				air.Note(m, self, 0); air.Claim(m, self); Sent(p, air, m, 0);
			}
			WOSF_At.Buzz(p, side, 1.0, 5);
		}
		air.Paid(self); air.Doing(null, 0);
	}
	// ---- THROWN
	// A MARK. While an edge is held to be thrown, the hand marks a monster it points at: within 8 degrees, out to 1200. It stays marked however the arm winds up, till he is dead, too far, or two seconds
	// out of sight, and three seconds after a let-go that was no throw. The throw then needs only to go his way, and curves in on him (melee.zs LockTick, HoldOrThrow)
	Actor tagged; int tagSeen, tagKeep; const TAG_WIDE = 8.0; const TAG_FAR = 1200.0;
	void Tags(PlayerPawn p, bool held)
	{
		if (edge <= 0 || fuseTics > 0) return;
		if (tagged)
		{
			if (p.CheckSight(tagged, SF_IGNOREVISIBILITY)) tagSeen = level.maptime;
			if (!WOSF_Game.Foe(tagged, p) || level.Vec3Diff(p.pos, tagged.pos).Length() > TAG_FAR * 1.5 || level.maptime - tagSeen > 70 || (!held && tagKeep > 0 && level.maptime > tagKeep)) { tagged = null; tagKeep = 0; }
		}
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (!air) return;
		Vector3 h = Hand0(p);
		if (held)
		{
			tagKeep = 0;
			if (!tagged && (level.maptime & 3) == 0)
			{
				tagged = air.Nearest(p, h, WOSF_At.Way(p, side, (1, 0, 0)), TAG_FAR, TAG_WIDE, null);
				if (tagged) { tagSeen = level.maptime; Say(p, "tick", 0.5); WOSF_At.Buzz(p, side, 0.7, 4); }
			}
		}
		if (tagged && p.player == players[consoleplayer]) air.Corners(tagged, h, true, 1);
	}
	// ALT FIRE PUTS IT DOWN (Gun(lays_down=)): held, a ring shows where, and let go of it is there: the parent's own actor, and it is his (Ashes' pipe bomb as a trip wire). Not while its fuse burns
	Name laysDown; double laysWide, laysTall, laysFar; bool laying; int laysFor, laysAgain, layT;      // how long the parent takes to set it, and till the next
	bool Laying_(PlayerPawn p)                                  // true: the hand is busy with it
	{
		if (laysDown == 'None' || Hidden() || lit || low > 0 || (side ? p.player.OffhandWeapon : p.player.ReadyWeapon) != self) { laying = false; return false; }
		bool a = (p.player.cmd.buttons & Alts()) != 0, f = (p.player.cmd.buttons & Fires()) != 0;
		if (!laying) { if (!a || f || aiming || heldOver) return false; laying = true; layT = 0; }
		layT++;
		if (f) { laying = false; heldOver = true; return true; }      // the trigger as well: he has thought better of it
		bool fits; Vector3 q; [fits, q] = SpotFor(p, laysWide, laysTall, laysFar);
		if (a || layT < laysFor) return true;                   // let go of sooner: it is there when it is set, where he points then
		laying = false; class<Actor> k = laysDown;
		let m = fits && k ? Actor.Spawn(k, q, ALLOW_REPLACE) : null;
		if (!m) { Say(p, "dry"); WOSF_At.Buzz(p, side, 0.3, 2); return true; }
		m.target = p; m.angle = p.angle; if (m.SeeSound) m.A_StartSound(m.SeeSound, CHAN_VOICE);
		Take(max(1, perShot)); goneFor = max(againTics, laysAgain); Say(p, "put"); WOSF_At.Buzz(p, side, 0.8, 4); Gone_(p, m);
		return true;
	}
	// THE PIN (Gun(pin=)): it comes out before the thing can be thrown, as RSQ Grenade has it (his word, 2026-12-28: "we should pull the pin with offhand or teeth like rsq grenade"). The free hand closes on the ring and pulls it
	// away; or he squeezes the thing at his mouth for a third of a second. With no hands to read there is no pin to pull
	bool pinned, pinOut; Vector3 pinAt; bool pinHeld; int pinTeeth;
	const PIN_GRAB = 9.0; const PIN_PULL = 9.0; const PIN_MOUTH = 15.0; const PIN_BITE = 12;      // cm, cm further, cm, tics (RSQ Grenade's hand.zs: 12, 8, 15, 12)
	// how far a place is from the mouth: the line from the lips to under the chin, in the head's own way
	static double FromMouth(PlayerPawn p, Vector3 at)
	{
		double ps = WOSF_At.PS(), cm = max(0.01, WOSF_At.CmToMap(p));
		Vector3 d = at - EyeAt(p, 0); d = (d.x, d.y, d.z * ps) / cm;
		double c = cos(p.pitch), s = sin(p.pitch);
		Vector3 f = (cos(p.angle) * c, sin(p.angle) * c, -s), dn = (-cos(p.angle) * s, -sin(p.angle) * s, -c);
		Vector3 a = f * 4 + dn * 6, b = f * 8 + dn * 19, ab = b - a;
		return (d - a - ab * clamp(((d - a) dot ab) / (ab dot ab), 0, 1)).Length();
	}
	bool Pinned_(PlayerPawn p, bool held, bool ok)
	{
		if (!pinned) return false;
		if (Hidden()) { pinOut = false; pinHeld = false; pinTeeth = 0; return false; }
		if (pinOut || !ok) return false;
		bool gone = false;
		if (WOSF_FreeHand(p.player.OffhandWeapon) && WOSF_At.Good(p, 1 - side))
		{
			bool shut = (p.player.cmd.buttons & (BT_OFFHANDATTACK | BT_OFFHANDALTATTACK)) != 0 || WOSF_Game.Grip(p);
			double far = (InMe(p, WOSF_At.At(p, 1 - side, (-1.5, 0, -4.2))) - pinAt).Length();
			if (!shut) pinHeld = false;
			else if (!pinHeld && far < PIN_GRAB * assist) { pinHeld = true; WOSF_At.Buzz(p, 1 - side, 0.4, 2); }
			else if (pinHeld && far > PIN_GRAB * assist + PIN_PULL) gone = true;
		}
		if (held && min(FromMouth(p, WOSF_At.At(p, side, pinAt)), FromMouth(p, WOSF_At.At(p, side, (0, 0, 0)))) < PIN_MOUTH) { if (++pinTeeth >= PIN_BITE) gone = true; }
		else pinTeeth = 0;
		if (!gone) { if (held && !heldOver && pinTeeth == 0) { heldOver = true; Say(p, "tick", 0.6); WOSF_At.Buzz(p, side, 0.2, 2); } return true; }      // squeezed with the pin in: a click, and nothing
		heldOver = held; pinOut = true; pinHeld = false; pinTeeth = 0;
		Say(p, "pin"); WOSF_At.Buzz(p, side, 0.5, 4); WOSF_At.Buzz(p, 1 - side, 0.7, 5);
		return true;
	}
	override bool PinGone() { return pinned && pinOut; }
	void Throwing(PlayerPawn p, bool held, bool ok)
	{
		if (Laying_(p)) return;
		if (Pinned_(p, held, ok)) return;
		if (held && !aiming && !heldOver && !Hidden() && !(p.player.cmd.buttons & Fires())) { aiming = true; second = otherKind != 'None'; }       // alt fire throws too
		Tags(p, held && aiming && !Hidden());
		if (!Hidden() && fuseTics > 0)
		{
			let fh = WOSF_FreeHand(p.player.OffhandWeapon); bool there = false;
			if (!lit && fh && ok && (p.player.cmd.buttons & (BT_OFFHANDATTACK | BT_OFFHANDALTATTACK)) && WOSF_At.Good(p, 1 - side))
				there = (InMe(p, WOSF_At.At(p, 1 - side, (-1.5, 0, -4.2))) - fuseAt).Length() < 9 * assist;
			if (!lit && (there || (held && aiming))) { lit = 1; Say(p, "light"); WOSF_At.Buzz(p, side, 0.4, 4); if (there) WOSF_At.Buzz(p, 1 - side, 0.6, 4); }
			if (lit)
			{
				lit++;
				let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
				if (air) for (int i = 0; i < 3; i++) air.Speck(WOSF_At.At(p, side, fuseAt), (frandom[Trick](-1.2, 1.2), frandom[Trick](-1.2, 1.2), frandom[Trick](0.2, 1.8)) + p.vel, 8, frandom[Trick](0.5, 1.4), i ? 0xFFC860 : 0xFFFFFF, 1, (0, 0, -0.2));
				if (lit % 5 == 0) WOSF_At.Buzz(p, side, 0.12 + 0.6 * lit / fuseTics, 2);
				if (itself && lit > lightsFor + fuseTics) { Bursts(p); return; }
				if (owes && !Lighting()) { owes = false; Loose(p, Bored(p) * Fastest()); return; }
				if (!itself && lit >= fuseTics) { let c = Loose(p, (0, 0, 0)); if (c) c.Go(); return; }       // held too long
			}
		}
		if (held && aiming) return;
		if (aiming)                                             // the trigger has just been let go
		{
			aiming = false;
			if (Hidden()) return;
			if (!ok && Lighting()) { owes = true; return; }
			if (!ok) { Loose(p, Bored(p) * (itself ? Fastest() : 24)); return; }        // no hand to read: it goes where he looks
			if (!thrower) thrower = new("WOSF_ThrowRelease");
			thrower.Begin(p, side);
			return;
		}
		if (!thrower || !thrower.Due(p) || Hidden()) return;
		if (Lighting()) { Say(p, "tick", 0.4); return; }          // it does not burn yet: it stays in the hand, and goes on being lit
		double ms; Vector3 v; bool ahead, fresh;
		[ms, v, ahead, fresh] = WOSF_Throw.Read(p, side);
		Vector3 at = WOSF_At.At(p, side, (0, 0, 0));
		bool his = tagged && WOSF_Game.Foe(tagged, p);
		if (his ? !WOSF_Throw.TowardMark(ms, v, level.Vec3Diff(at, WOSF_Game.Middle(tagged))) : ms < (lit || itself ? WOSF_Throw.LOB_MPS : WOSF_Throw.MIN_MPS))       // that was no throw: it stays in the hand
		{
			Say(p, "tick", 0.4);
			if (tagged) tagKeep = level.maptime + 105;
			return;
		}
		bool falls = flyOf[0] && flyOf[0].drop > 0; double g = falls ? flyOf[0].drop : 0;
		Vector3 on = WOSF_Throw.Line(p, side, v), tv;
		if (itself)                                             // as his arm sent it, and never faster than the parent throws it: a harder arm is no stronger mod
		{
			class<Actor> k = Thrown_(); if (!k) return;
			let d = GetDefaultByType(k); g = d.bNoGravity ? 0 : d.Gravity;
			tv = g > 0 ? WOSF_Throw.LaunchVel(p, on, WOSF_Throw.BallMps(p, ms, weighs, g), true, WOSF_Throw.BALL_MAX_UP) : WOSF_Throw.LaunchVel(p, on, WOSF_Throw.LeaveMps(ms, weighs), false);
			if (d.Speed > 0 && tv.Length() > d.Speed) tv = tv.Unit() * d.Speed;
			Loose(p, tv); return;
		}
		if (edge > 0 && fuseTics == 0)                          // an axe, a knife: the hand three times over, no steeper than 40 degrees, onto the mark, or bent to whoever stands within 12 degrees of its way
		{
			tv = WOSF_Throw.LaunchVel(p, on, WOSF_Throw.LeaveMps(ms, weighs), true);
			if (his) tv = WOSF_Throw.Halfway(tv, level.Vec3Diff(at, WOSF_Game.Middle(tagged))) * tv.Length(); else tv = WOSF_Throw.Bend(p, tv, at, WOSF_Throw.Cone(p, at, on));
			let c = Loose(p, tv);
			let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
			if (c && his && air) air.Follows(c, p, 9, tagged, true);
			tagged = null; tagKeep = 0;
			return;
		}
		tv = falls ? WOSF_Throw.LaunchVel(p, on, WOSF_Throw.BallMps(p, ms, weighs, g), true, WOSF_Throw.BALL_MAX_UP) : WOSF_Throw.LaunchVel(p, on, WOSF_Throw.LeaveMps(ms, weighs), false);
		Loose(p, WOSF_Throw.Assist(p, tv, at, g));
	}
	Vector3 Bored(PlayerPawn p) { Vector3 at, way; double cm; [at, way, cm] = Bore(p); return way; }
	class<Actor> Thrown_() { Name h = second ? 'None' : HeldKind(); class<Actor> k = second ? otherKind : h != 'None' ? h : missileKind; return k; }
	// the parent's own bomb, held till it was too late: what the parent puts there, where the hand is, and it is his. None named: the bomb itself, and it goes off
	void Bursts(PlayerPawn p)
	{
		class<Actor> k = burstKind; if (burstKind == 'None') k = Thrown_();      // (no ?: here, one is a name and the other a class: the engine refuses it, and Saturn 2.12 did not start)
		Vector3 at = WOSF_At.Good(p, side) ? Hand0(p) : p.pos + (0, 0, p.height * 0.75);
		let m = k ? Actor.Spawn(k, at, ALLOW_REPLACE) : null;
		if (m) { m.target = p; m.angle = p.angle; if (burstKind == 'None') { if (m.bMissile) m.ExplodeMissile(); else m.Die(p, p); } }
		Take(max(1, perShot)); goneFor = againTics; threwAt = level.maptime; lit = 0; owes = false; aiming = false; second = false; tagged = null;
		WOSF_At.Buzz(p, side, 1.0, 8); WOSF_At.Buzz(p, 1 - side, 0.8, 8); WOSF_Throw.Forget(p, side); if (m) Gone_(p, m);
	}
	double Fastest() { let k = Thrown_(); double s = k ? GetDefaultByType(k).Speed : 0; return s > 0 ? s : 24; }
	WOSF_Charge Loose(PlayerPawn p, Vector3 v)
	{
		Vector3 at, way; double cm;
		[at, way, cm] = Bore(p);
		if (WOSF_At.Good(p, side)) at = Hand0(p);
		class<Actor> k = Thrown_();
		if (itself)
		{
			let m = k ? Actor.Spawn(k, at, ALLOW_REPLACE) : null; if (!m) return null;
			m.target = p; m.vel = v; m.angle = VectorAngle(v.x, v.y); m.pitch = v.Length() > 0.1 ? -asin(clamp(v.z / v.Length(), -1, 1)) : 0;
			if (m.SeeSound) m.A_StartSound(m.SeeSound, CHAN_VOICE);
			Take(max(1, perShot)); goneFor = againTics; threwAt = level.maptime; lit = 0; owes = false; aiming = false; tagged = null;
			Say(p, "throw"); WOSF_At.Buzz(p, side, 0.7, 4); WOSF_Throw.Forget(p, side); Gone_(p, m);
			return null;
		}
		let c = WOSF_Charge.Make(p, self, 0, k, max(1, int(shotDamage * fHurt + 0.5)), at, flyOf[0]);
		if (!c) return null;
		c.vel = v; c.angle = VectorAngle(v.x, v.y); c.pitch = v.Length() > 0.1 ? -asin(clamp(v.z / v.Length(), -1, 1)) : 0;
		c.spins = true; c.comes = returns; c.left = lays ? 1 : 0; c.saysHit = snd .. "stick"; c.brief = lays && edge > 0 && !returns;
		if (edge > 0 && fuseTics == 0 && p.FindInventory("PowerStrength")) { c.bRipper = true; c.hurt = min(c.hurt, 64); }       // berserk: through all of them
		if (lit) { let f = new("WOSF_Flight"); f.fuse = max(1, fuseTics - lit); f.drop = flyOf[0] ? flyOf[0].drop : 0.35; f.most = 40; f.chain = 'None'; c.how = f; }
		if (!returns) Take(max(1, perShot));
		flying = returns ? c : null; goneFor = againTics; threwAt = level.maptime; lit = 0; aiming = false;
		Say(p, "throw"); WOSF_At.Buzz(p, side, 0.7, 4);
		if (WOSF_At.Opt(p, "steps", 0)) Console.Printf("%s: thrown, %.1f m/s%s", GetTag(), WOSF_Throw.Mps(p, v), tagged ? ", at " .. tagged.GetTag() : "");
		WOSF_Throw.Forget(p, side);
		return c;
	}
	virtual void Gone_(PlayerPawn p, Actor thrown) { }           // a set's own word when the parent's thing has left the hand (it gives him something, or counts it)
	override void Caught(PlayerPawn p) { flying = null; goneFor = 0; Say(p, "catch"); WOSF_At.Buzz(p, side, 1.0, 4); }
	override void PutAway(PlayerPawn p) { Super.PutAway(p); aiming = false; pinOut = false; pinHeld = false; pinTeeth = 0; if (thrower) thrower.Cancel(); if (lit) { let c = Loose(p, (0, 0, 2)); } had = false; chopping = 0; turnedBack = false; tagged = null; Ends(); }
}

// what is put down: its own shot is what is put there (an actor by name, puts), or one of ours that lies in wait (Flight(mine=True))
class WOSF_PlaceKind : WOSF_Gun abstract
{
	Name puts; double wide, tall, farOut; bool aiming, fitsHere; Vector3 spotAt;
	override bool Hidden() { return !Any(); }
	override bool Swing(PlayerPawn p) { if (Any()) aiming = true; else Say(p, "dry"); return true; }
	override void Extra(PlayerPawn p)
	{
		if (!aiming) return;
		bool held = (p.player.cmd.buttons & Fires()) != 0;
		[fitsHere, spotAt] = SpotFor(p, wide, tall, farOut); Vector3 q = spotAt;
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (held) return;
		aiming = false;
		if (!fitsHere || !air) { Say(p, "dry"); WOSF_At.Buzz(p, side, 0.3, 2); return; }
		class<Actor> k = puts;
		Actor m = null;
		if (k) { m = Actor.Spawn(k, q, ALLOW_REPLACE); if (m) { m.target = p; m.angle = p.angle; } }
		else
		{
			class<Actor> b = missileKind;
			let c = WOSF_Charge.Make(p, self, 0, b, shotDamage, q, flyOf[0]);
			if (c) { c.bMissile = false; c.vel = (0, 0, 0); m = c; }
		}
		if (!m) return;
		Take(max(1, perShot)); Say(p, "put"); WOSF_At.Buzz(p, side, 0.8, 4); tricks++;
	}
	override void PutAway(PlayerPawn p) { Super.PutAway(p); aiming = false; }
}

// held between you and them. Its face is `discCm` round, at muzzleAt, square to the way it points
class WOSF_ShieldKind : WOSF_Gun abstract
{
	double discCm; bool reflects; int takesAll, soaked, mends, quietFor;         // how much it takes before it is down for a while (0: never), and how fast it comes back, a second
	bool isDown;
	Default { +WEAPON.MELEEWEAPON }                             // (or RSQ Melee's shove goes off with this one)
	override bool Swing(PlayerPawn p)                           // the trigger: a shove with it
	{
		Vector3 at, way; double cm;
		[at, way, cm] = Bore(p);
		let v = WOSF_Blow.Touch(p, at, at + way * 30, discCm * cm * 0.7);
		kick = -1.4; kickWas = -0.7;
		if (!v) { Say(p, "swing", 0.6); return true; }
		WOSF_Blow.Land(p, v, WOSF_Game.Middle(v), max(1, shotDamage), 'Melee', way.xy, 9);
		WOSF_Game.Stun(v, 20); Say(p, "clang"); WOSF_At.Buzz(p, side, 1.0, 5);
		return true;
	}
	// does the way from a to b go through its face?
	bool Crosses(PlayerPawn p, Vector3 a, Vector3 b)
	{
		if (isDown || low > 0) return false;
		Vector3 at, way; double cm;
		[at, way, cm] = Bore(p);
		if (WOSF_At.Good(p, side)) at = WOSF_At.At(p, side, muzzleAt);
		double da = (a - at) dot way, db = (b - at) dot way;
		if (da <= 0 || db > 0) return false;                    // only from the front
		Vector3 q = a + (b - a) * (da / (da - db));
		return (q - at).Length() < discCm * cm;
	}
	void Took(PlayerPawn p, int hard, Vector3 at)
	{
		quietFor = 0; soaked += hard;
		Say(p, "clang", clamp(0.5 + hard / 40.0, 0.5, 1)); WOSF_At.Buzz(p, side, clamp(0.4 + hard / 40.0, 0.4, 1), 4);
		kick = max(kick, clamp(hard / 30.0, 0.2, 1.2)); Sparks(p, at, 8);
		if (takesAll > 0 && soaked >= takesAll && !isDown) { isDown = true; Say(p, "hot"); WOSF_At.Buzz(p, side, 1.0, 14); }
	}
	override void Extra(PlayerPawn p)
	{
		if (++quietFor > 70 && soaked > 0 && level.maptime % 35 == 0) soaked = max(0, soaked - max(1, mends));
		if (isDown && soaked <= takesAll / 3) { isDown = false; Say(p, "select"); WOSF_At.Buzz(p, side, 0.7, 3); }
		let it = BlockThingsIterator.Create(p, 160);
		while (it.Next())
		{
			let m = it.thing;
			if (!m || !m.bMissile || m.target == p || m is "WOSF_Charge" || m is "WOSF_Dropped") continue;
			if (m.target && (m.target.player ? !deathmatch : m.target.bFriendly)) continue;
			Vector3 c = m.pos + (0, 0, m.height * 0.5);
			if (!Crosses(p, c, c + m.vel * 1.2)) continue;
			int hard = max(1, m.GetMissileDamage(7, 1));
			Took(p, hard, c);
			if (reflects)
			{
				Vector3 at, way; double cm; [at, way, cm] = Bore(p);
				double s = max(8, m.vel.Length());
				m.vel = way * s; m.angle = VectorAngle(way.x, way.y); m.target = p; m.tracer = null; m.bSeekerMissile = false;
			}
			else { m.vel = (0, 0, 0); m.ExplodeMissile(); }
		}
	}
	// a monster's bullet (bullets.zs, FoeShot): true, and it stops here
	static bool Stops(WorldEvent e)
	{
		let m = e.Thing;
		if (!m || !m.bIsMonster || m.bFriendly || !e.AttackPuffType || e.Damage <= 0 || (e.AttackLineFlags & LAF_NOINTERACT)) return false;
		for (int i = 0; i < MAXPLAYERS; i++)
		{
			let p = playeringame[i] ? players[i].mo : null;
			if (!p || p.health <= 0) continue;
			for (int h = 0; h < 2; h++)
			{
				let g = WOSF_ShieldKind(h ? players[i].OffhandWeapon : players[i].ReadyWeapon);
				if (!g) continue;
				Vector3 at = m.pos;
				if (e.AttackLineFlags & LAF_ABSPOSITION) at = (e.AttackOffsetForward, e.AttackOffsetSide, e.AttackZ);
				else at.z += (e.AttackLineFlags & LAF_OVERRIDEZ) ? e.AttackZ : m.height * 0.5 - m.floorclip + 8 + e.AttackZ;
				Vector3 d = WOSF_Game.Line(e.AttackAngle, e.AttackPitch), to = p.pos + (0, 0, p.height * 0.6);
				double far = min(e.AttackDistance, level.Vec3Diff(at, to).Length() + 40);
				if (!g.Crosses(p, at, at + d * far)) continue;
				FLineTraceData t;                               // unless a wall had it first
				m.LineTrace(e.AttackAngle, far, e.AttackPitch, TRF_ABSPOSITION | TRF_THRUACTORS, at.z, at.x, at.y, t);
				Vector3 f = WOSF_At.At(p, g.side, g.muzzleAt);
				if (t.HitType != TRACE_HitNone && t.Distance < (f - at).Length() - 24) continue;
				g.Took(p, e.Damage, f);
				return true;
			}
		}
		return false;
	}
}
