// WHAT HITS WITHOUT SHOOTING. Built on the gun: the same hands, layers and menu. The blow lands where the thing itself is, not where you look.
// The rules are BD22 VR Reloaded's (docs/MELEE.md has its lines): not friends, not players outside deathmatch, nothing asleep, and a clear line from the HAND to the place that is hit.
class WOSF_Blow play
{
	static bool Meets(PlayerPawn p, Actor v)
	{
		if (!v || v == p || !v.bSHOOTABLE || v.bNONSHOOTABLE || v.Health <= 0 || v.bDORMANT || v.bFRIENDLY) return false;
		return !v.player || deathmatch;
	}
	// which hand a place belongs to: the nearer one
	static int HandOf(PlayerPawn p, Vector3 a) { return WOSF_At.Good(p, 0) && WOSF_At.Good(p, 1) && (a - p.OffhandPos).Length() < (a - p.AttackPos).Length() ? 1 : 0; }
	// nothing solid between that hand and that place
	static bool Clear(PlayerPawn p, int hand, Vector3 to)
	{
		Vector3 from = !WOSF_At.Good(p, hand) ? (p.pos.xy, p.player.viewz) : hand ? p.OffhandPos : p.AttackPos, d = to - from;
		double l = d.Length();
		if (l < 1) return true;
		FLineTraceData t;
		p.LineTrace(VectorAngle(d.x, d.y), l, -asin(clamp(d.z / l, -1, 1)), TRF_ABSPOSITION | TRF_THRUACTORS, from.z, from.x, from.y, t);
		return t.HitType == TRACE_HitNone || t.HitType == TRACE_HitActor;
	}
	// the first living thing whose body the segment a..b comes within `reach` of (map units); not those in `done`
	static Actor Touch(PlayerPawn p, Vector3 a, Vector3 b, double reach, Array<Actor> done = null)
	{
		Actor best = null; double near = 1e9; int hand = HandOf(p, a);
		double wide = max((b - a).Length(), 32) + reach + 64;
		let it = BlockThingsIterator.Create(p, wide + 64);
		while (it.Next())
		{
			let v = it.thing;
			if (!Meets(p, v)) continue;
			if (done && done.Find(v) != done.Size()) continue;
			Vector2 ab = b.xy - a.xy, av = v.pos.xy - a.xy;
			double l = ab dot ab, k = l > 0.01 ? clamp((ab dot av) / l, 0, 1) : 0;
			Vector3 q = a + (b - a) * k;
			double d = (v.pos.xy - q.xy).Length() - v.radius;
			if (d > reach || q.z < v.pos.z - reach || q.z > v.pos.z + v.height + reach || d >= near || !Clear(p, hand, q)) continue;
			best = v; near = d;
		}
		return best;
	}
	// EVERY body the blade passed on its way from a0-b0 to a1-b1, each where it met it first (BD22 VR Reloaded's Sweep: a step every 4 units, from the tip inward)
	static void Sweep(PlayerPawn p, int hand, Vector3 a0, Vector3 b0, Vector3 a1, Vector3 b1, double pad, int segs, Array<Actor> done, Array<Actor> who, Array<double> at)
	{
		Vector3 c = (a0 + b0 + a1 + b1) * 0.25;
		double r = max(max((a0 - c).Length(), (b0 - c).Length()), max((a1 - c).Length(), (b1 - c).Length())) + pad;
		int steps = clamp(int(max((b1 - b0).Length(), (a1 - a0).Length()) / 4) + 1, 1, 16);
		let it = BlockThingsIterator.CreateFromPos(c.x, c.y, c.z - r, 2 * r, r, false);
		while (it.Next())
		{
			let v = it.thing;
			if (!Meets(p, v) || done.Find(v) != done.Size() || who.Find(v) != who.Size()) continue;
			bool hit = false; Vector3 q; double wide = v.radius + pad;
			for (int i = 1; i <= steps && !hit; i++)
			{
				double k = double(i) / steps;
				Vector3 a = a0 + (a1 - a0) * k, b = b0 + (b1 - b0) * k;
				for (int j = segs; j >= 0 && !hit; j--)
				{
					q = a + (b - a) * (double(j) / segs);
					hit = q.z >= v.pos.z - pad && q.z <= v.pos.z + v.height + pad && (q.xy - v.pos.xy).Length() <= wide;
				}
			}
			if (!hit || !Clear(p, hand, q)) continue;
			who.Push(v); at.Push(q.x); at.Push(q.y); at.Push(q.z);
		}
	}
	static void Land(PlayerPawn p, Actor v, Vector3 at, int dmg, Name kind, Vector2 way, double push)
	{
		// a barrel is RSQ Melee's, where it is there: it flies at what he looks at (its service answers 1)
		if (!v.bIsMonster && !v.player)
		{
			let sv = ServiceIterator.Find("RSQML_Service").Next();
			if (sv && sv.GetInt("barrel.struck", "axe", p.PlayerNumber() * 2 + HandOf(p, at), 0, v) == 1) return;
		}
		double a = VectorAngle(v.pos.x - at.x, v.pos.y - at.y);
		if (!v.bNOBLOOD && !v.bDORMANT && !v.bINVULNERABLE) v.SpawnBlood(at, a + 180, dmg);
		else Actor.Spawn("BulletPuff", at, ALLOW_REPLACE);
		if (push > 0 && !v.bDONTTHRUST && way.Length() > 0.01) v.vel.xy += way.Unit() * push * clamp(200.0 / max(50, v.Mass), 0.1, 2.0);
		v.DamageMobj(p, p, dmg, kind, DMG_THRUSTLESS);
	}
}
extend class WOSF_Gun
{
	bool ownBlows;                                              // its blows are the parent mod's, damage and pace: RSQ Melee keeps its own out of both hands while it is held (Gun(own_blows=True); forge2/avatar/bridge/avatar.zs, Punches)
	// WHAT STAYS ON IT (his choice for the spikes, 2026-12-22; every blade since 2026-12-24): each blow that draws blood leaves more of it, it dries dark, and only water takes it off. Gun(marks=)
	virtual void Bloody(Actor v) { if (marks < 2 || !v || v.bNOBLOOD || v.bINVULNERABLE) return; gore = min(marks / 2, gore + 1); goreAge = 0; }
	void Dries(PlayerPawn p) { if (gore > 0) { goreAge++; if (p.WaterLevel > 1) { gore = 0; goreAge = 0; } } }
}

// THE CHAINSAW: muzzleAt is the bar's nose, wellAt where the bar leaves the engine. It idles, it screams while the trigger is held, and
// anything the bar touches is cut, Doom's damage at Doom's speed.
class WOSF_SawKind : WOSF_Gun abstract
{
	bool biting, running, yanked; int since; double labour;
	// WHAT IT BURNS: one of what it is fed with lasts cutPer blows, taken on the first of them, hit or miss; idling is free. Empty it is dead and silent. 0: it burns nothing, as Doom's (Ashes' Jackhammer, whose mod counts so)
	int cutPer, blows;
	bool Fuelled() { return cutPer <= 0 || !feed || blows % cutPer != 0 || Endless() || Spare() > 0; }
	int cutBy, cutLow, cutHigh;                                 // what one bite does: cutBy times a die from cutLow to cutHigh. cutBy 0: Doom's chainsaw, 2 times 1 to 10 (Ashes' find: a guest's saw hurt like Doom's whatever its mod said)
	int Cut() { return max(1, int((cutBy > 0 ? cutBy * random[Saw](cutLow, cutHigh) : 2 * random[Saw](1, 10)) * fHurt + 0.5)); }      // and a part's own `hurt` on top: Saturn's Holed Bar promised 5 percent and gave nothing
	Default { +WEAPON.MELEEWEAPON }
	override bool Swing(PlayerPawn p)
	{
		if (!Fuelled()) { biting = false; return true; }
		if (cutPer > 0) { if (blows % cutPer == 0) Take(1); blows = (blows + 1) % cutPer; }
		Vector3 a = WOSF_At.At(p, side, wellAt), b = WOSF_At.At(p, side, muzzleAt);
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		Array<Actor> done; Actor v;                             // every body the bar is in, not the nearest: BD22 VR Reloaded's
		while (done.Size() < 12 && (v = WOSF_Blow.Touch(p, a, b, 12, done)))
		{
			done.Push(v);
			Vector3 at = a + (b - a) * clamp(((v.pos.xy - a.xy) dot (b.xy - a.xy)) / max(0.01, (b.xy - a.xy) dot (b.xy - a.xy)), 0.2, 1);
			at.z = clamp(at.z, v.pos.z + 2, v.pos.z + max(4, v.height - 2));
			bool dry = v.bNoBlood;
			Bloody(v);
			WOSF_Blow.Land(p, v, at, Cut(), 'Melee', (0, 0), 0);
			if (air && air.fx) { if (dry) air.Grind(at, WOSF_At.Way(p, side, (-0.75, 0, 0.65))); else if (v) air.Bleed(v, at, WOSF_At.Way(p, side, (0.6, 0, -0.5)), 0.8); }
		}
		if (done.Size() > 0)
		{
			biting = true; since = 0; kick = 0.5; kickWas = 0.2;
			WOSF_At.Buzz(p, side, 1.0, 4);
			if (braced) WOSF_At.Buzz(p, 1 - side, 0.9, 4);
		}
		else
		{
			// a wall: sparks off the bar
			FLineTraceData d;
			Vector3 w = b - a;
			if (p.LineTrace(VectorAngle(w.x, w.y), w.Length(), -VectorAngle(w.xy.Length(), w.z), TRF_THRUACTORS | TRF_ABSPOSITION, a.z, a.x, a.y, d) && d.HitType == TRACE_HitWall)
			{
				Actor.Spawn("BulletPuff", d.HitLocation - d.HitDir * 2, ALLOW_REPLACE);
				if (air) air.Grind(d.HitLocation - d.HitDir * 2, WOSF_At.Way(p, side, (-0.75, 0, 0.65)));
				biting = true; since = 0;
				WOSF_At.Buzz(p, side, 0.8, 3);
			}
		}
		p.A_AlertMonsters();
		return true;
	}
	override void Extra(PlayerPawn p)
	{
		Dries(p);
		bool on = (p.player.cmd.buttons & Fires()) && (side ? p.player.OffhandWeapon : p.player.ReadyWeapon) == self;
		int voice = side ? CHAN_6 : CHAN_5;                    // a saw in each hand: an engine each
		if (!Fuelled())                                         // nothing left to burn: it dies, once with a click
		{
			if (running) { Say(p, "dry"); WOSF_At.Buzz(p, side, 0.4, 3); }
			running = false; biting = false; yanked = pulled; shake = 0; turnWas = turn; p.A_StopSound(voice); return;
		}
		// it comes up cold: a yank on the cord starts it, or the trigger does
		bool cord = hasRack && Fun(p);
		if (!cord) running = true;
		if (!running && (on || (pulled && !yanked)))
		{
			running = true;
			if (!on) tricks++;
			Say(p, "up"); WOSF_At.Buzz(p, side, 1.0, 12);
		}
		yanked = pulled;
		if (!running) { shake = 0; turnWas = turn; p.A_StopSound(voice); return; }
		if (++since > 6) biting = false;
		// One engine, one sound: biting drags it down and letting go brings it back. (Doom's bite, looped, barked its first beat over and over.)
		Sound s = snd .. (on ? "full" : "idle");
		if (!p.IsActorPlayingSound(voice, s)) p.A_StartSound(s, voice, CHANF_LOOPING, on ? 1 : 0.7);
		if (labour < 0.5) labour = 1;
		labour += ((on && biting ? 0.80 : 1.0) - labour) * 0.3; p.A_SoundPitch(voice, labour);
		shake = on ? biting ? 0.55 : 0.22 : 0.09;
		turnWas = turn; turn += on ? 1.75 : 0.0;                 // the chain, in frames
		if (turn >= 400) { turn -= 400; turnWas -= 400; }
		if (level.maptime % 3 == 0) WOSF_At.Buzz(p, side, on ? 0.35 : 0.07, 4);
	}
	override void PutAway(PlayerPawn p) { Super.PutAway(p); p.A_StopSound(side ? CHAN_6 : CHAN_5); running = false; }
	override void AttachToOwner(Actor o) { Super.AttachToOwner(o); if (hasRack && PlayerPawn(o) && Fun(PlayerPawn(o))) UpSound = ""; }
	override int SpinFrame() { return int(turn) % 4; }
}

// THE FISTS. Punch: the hand itself has to be moving, and it hits what it meets, either hand, each with its own time to come back.
// The trigger throws Doom's own punch, for those who would rather not swing. Berserk is ten times as hard, as ever.
class WOSF_FistKind : WOSF_Gun abstract
{
	Vector3 was[2]; int wait[2]; bool had[2]; double apart; int knock;
	// RSQ MELEE PUNCHES WITH THESE FISTS when it is in the pack with RSQ Avatar, who tells it what they are: a swing is one blow then, and it is Melee's (12-24)
	transient bool asks; transient CVar mlOn; transient Service mlHand;
	bool Theirs()
	{
		if (ownBlows) return false;
		if (!asks) { asks = true; mlOn = CVar.FindCVar('rsqml_on'); mlHand = ServiceIterator.Find('RSQAV_RSQ_BareHands').Next(); }
		return mlOn && mlOn.GetBool() && mlHand && mlHand.GetInt("hand", "", 0, 0, self) > 0;
	}
	const FAST = 4.2;                                           // cm a tic (1.5 metres a second)
	Default { +WEAPON.MELEEWEAPON +WEAPON.WIMPY_WEAPON +WEAPON.NOALERT }
	// what a script of the set may say otherwise: what a blow does, how much a harder swing counts, and what comes after one (the wait of the hand it came from)
	virtual double Harder(double cm) { return clamp(cm / 9.0, 0.7, 1.6); }
	virtual void AfterBlow(PlayerPawn p, int hand) { wait[hand] = 11; }
	virtual int Hurt(PlayerPawn p, double hard)
	{
		int d = 2 * random[Punch](1, 10);
		if (p.FindInventory("PowerStrength")) d *= 10;
		return max(1, int(d * hard));
	}
	override bool Swing(PlayerPawn p)
	{
		if (side)                                               // the other hand's: from that hand, along it
		{
			Vector3 from = WOSF_At.At(p, 1, (0, 0, 0)), to = WOSF_At.At(p, 1, Mine()) + WOSF_At.Way(p, 1, (1, 0, 0)) * 48;
			let v = WOSF_Blow.Touch(p, from, to, 10);
			if (v)
			{
				to.z = clamp(to.z, v.pos.z + 2, v.pos.z + max(4, v.height - 2));
				WOSF_Blow.Land(p, v, (v.pos.xy + (from.x - v.pos.x, from.y - v.pos.y).Unit() * v.radius, to.z), Hurt(p, 1), 'Melee', (to.x - from.x, to.y - from.y), 2);
				Bloody(v); Say(p, "hit"); WOSF_At.Buzz(p, 1, 1.0, 5);
			}
			kick = -1; kickWas = -0.5;
			return true;
		}
		FTranslatedLineTarget t;
		double a = p.angle, s = p.AimLineAttack(a, 64.0, null, 0, ALF_CHECK3D);
		p.LineAttack(a, 64.0, s, Hurt(p, 1), 'Melee', "BulletPuff", LAF_ISMELEEATTACK, t);
		if (t.linetarget) { Bloody(t.linetarget); Say(p, "hit"); WOSF_At.Buzz(p, 0, 1.0, 5); }
		kick = -1; kickWas = -0.5;                              // the arm goes forward
		return true;
	}
	override void Bloody(Actor v) { Super.Bloody(v); if (marks >= 2 && v && !v.bNOBLOOD && !v.bINVULNERABLE) ember = 1; }
	double ember;
	Vector3 Mirrored() { return (muzzleAt.x, -muzzleAt.y, muzzleAt.z); }
	Vector3 Mine() { return side ? (muzzleAt.x, -muzzleAt.y, muzzleAt.z) : muzzleAt; }      // the other hand's is drawn as the mirror image
	override void Extra(PlayerPawn p)
	{
		Dries(p);
		// Berserk: the thorns glow, and breathe, and flare when they land
		ember *= 0.94;
		if (hasHeat)
		{
			double on = p.FindInventory("PowerStrength") ? min(1.0, 0.55 + 0.2 * sin(level.maptime * 6) + 0.45 * ember) : 0;
			heat = heatWas + (on - heatWas) * 0.12;
		}
		for (int h = 0; h < 2; h++)
		{
			if (wait[h] > 0) wait[h]--;
			let o = p.player.OffhandWeapon; let fk = WOSF_FistKind(o);
			bool iron = fk && fk.side;                          // knuckles on the other hand too: that one lands its own blows, and this one only knows where it is
			if (!WOSF_At.Good(p, h) || (side && h == 0) || (!side && h == 1 && !iron && !(o is "WOSF_FreeHand"))) { had[h] = false; continue; }
			Vector3 c = WOSF_At.At(p, h, h == side ? Mine() : iron ? fk.Mine() : (3.4, 0, 0.5)), now = WOSF_Game.HandFrom(p, h) + c - (h ? p.OffhandPos : p.AttackPos);
			double cm = max(0.01, WOSF_At.CmToMap(p));
			Vector3 go = now - was[h];
			bool ok = had[h];
			was[h] = now; had[h] = true;
			if ((h == 1 && !side && iron) || Theirs()) continue;
			if (!ok || wait[h] > 0 || turned > 0) continue;
			double v = go.Length() / cm;
			if (v < FAST || v > 60 || (go dot (now.xy.Unit(), 0)) <= 0) continue;    // fast, and away from you
			let hit = WOSF_Blow.Touch(p, c - go, c + go * 0.5, 7);
			if (!hit) continue;
			Vector3 at = (c.x, c.y, clamp(c.z, hit.pos.z + 2, hit.pos.z + max(4, hit.height - 2)));
			WOSF_Blow.Land(p, hit, at, Hurt(p, Harder(v)), 'Melee', go.xy, 3.0 * clamp(v / 9.0, 0.5, 2));
			if (h == side) Bloody(hit);
			Say(p, "hit");
			WOSF_At.Buzz(p, h, 1.0, 5);
			AfterBlow(p, h);
		}
		// knuckles on knuckles
		if (knock > 0) knock--;
		if (side || !had[0] || !had[1]) { apart = 0; return; }
		Vector3 a = WOSF_At.At(p, 0, muzzleAt), b = WOSF_At.At(p, 1, WOSF_FistKind(p.player.OffhandWeapon) ? Mirrored() : (3.4, 0, 0.5)), d = b - a;
		d.z *= WOSF_At.PS();
		double gap = d.Length() / max(0.01, WOSF_At.CmToMap(p));
		if (gap < 13 && apart - gap > 2.0 && knock == 0 && Fun(p))
		{
			knock = 12; wait[0] = max(wait[0], 6); wait[1] = max(wait[1], 6); tricks++;
			Say(p, "clang"); Sparks(p, (a + b) / 2, 14);
			WOSF_At.Buzz(p, 0, 1.0, 4); WOSF_At.Buzz(p, 1, 1.0, 4);
		}
		apart = gap;
	}
}
