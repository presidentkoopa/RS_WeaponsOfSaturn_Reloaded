// HOW A SHOT FLIES (docs/WORK_ORDER_NEW_WEAPONS.md, job 4; his "write all jobs", 2026-12-24 14:55). Written, never run.
// Gun(flies=Flight(...)) or Shot(flies=Flight(...)), for any shot that is a missile:
//   home      turns after a monster by so many degrees a tic, and goes straight in for the last bit (RSQ Gadgets' missile: 9). Turned here and not by the engine's own seeker, which dives into floors and
//             ceilings (RSQ Gun Bonsai's author, HomingShots.zsc)
//   lock      only after the gun has been held on one for a while: the hand ticks, and corners of light stand round it
//   bounce    off walls, floors and ceilings so many times
//   through   goes through what it kills
// and as a thing of our own that carries the missile's blast with it and sets it off when it is time (Charge, below):
//   stick     stays where it lands, in a wall or in a body. fuse: tics till it goes off; none: alt fire sets them all off
//   mine      lies, wakes after a second, and jumps at what comes near (RSQ Gadgets' spring mine: 84 near)
//   swarm     bursts into so many small hunters
//   chain     a harpoon. pin: it is held where it stands; reel: it is drawn to you; fly: you are drawn to it; shock: lightning runs down the chain. As long as the trigger is held, `hold` tics at most
class WOSF_Flight
{
	double home, drop; bool lock, through, stick, mine; int bounce, fuse, swarm, most, hold; Name chain;
	bool Ours() { return stick || mine || swarm > 0 || chain != 'None' || fuse > 0; }
}

extend class WOSF_Gun
{
	const HELDON = 24; const LOCK_FAR = 2400.0; const LOCK_WIDE = 7.0;
	WOSF_Flight flyOf[WHOSE];
	Name chargeKind;                                            // the class of its own round in flight, where the set has a model of it
	Actor mark; int markFor;                                    // whom it is held on, and since how many tics
	void Flies(int k, double home, bool lock, int bounce, bool through, bool stick, bool mine, int fuse, int swarm, Name chain, int hold, int most, double drop)
	{
		let f = new("WOSF_Flight");
		f.home = home; f.lock = lock; f.bounce = bounce; f.through = through; f.stick = stick; f.mine = mine; f.fuse = fuse; f.swarm = swarm; f.chain = chain; f.hold = hold; f.most = most; f.drop = drop;
		flyOf[k] = f;
	}
	int KindNow() { return sel >= 2 && sel - 2 < kindN ? sel - 1 : 0; }
	virtual bool Remote() { for (int k = 0; k < WHOSE; k++) if (flyOf[k] && flyOf[k].stick && flyOf[k].fuse <= 0) return true; return false; }
	// a missile has left this gun. What it is to do on its way
	void Sent(PlayerPawn p, WOSF_Game air, Actor a, int k)
	{
		let f = flyOf[k];
		if (!a || !f) return;
		if (f.bounce > 0 && !f.Ours())
		{
			a.bBounceOnWalls = true; a.bBounceOnFloors = true; a.bBounceOnCeilings = true;
			a.BounceCount = f.bounce + 1; a.BounceFactor = 1.0; a.WallBounceFactor = 1.0;
		}
		if (f.through) a.bRipper = true;
		if (f.drop > 0) { a.bNoGravity = false; a.Gravity = f.drop; }
		if (f.home > 0) air.Follows(a, p, f.home, f.lock ? (markFor >= HELDON ? mark : null) : null, f.lock);
	}
	// where it is pointed at whom. The hand ticks as it takes hold, and again when it has him
	void Locks(PlayerPawn p)
	{
		let f = flyOf[KindNow()]; int a = AltKind();
		if ((!f || !f.lock) && a > 0) f = flyOf[a];
		if (!f || !f.lock || phase == CARRY || low > 0) { mark = null; markFor = 0; return; }
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (!air) return;
		Vector3 at, way; double cm;
		[at, way, cm] = Bore(p);
		if (mark && (!WOSF_Game.Foe(mark, p) || WOSF_Game.Off(at, way, mark) > LOCK_WIDE * (markFor >= HELDON ? 2.2 : 1) || !p.CheckSight(mark, SF_IGNOREVISIBILITY))) { mark = null; markFor = 0; }
		if (!mark && level.maptime % 3 == 0) mark = air.Nearest(p, at, way, LOCK_FAR, LOCK_WIDE, null);
		if (!mark) return;
		markFor++;
		if (markFor < HELDON && markFor % 6 == 1) { Say(p, "tick", 0.5); WOSF_At.Buzz(p, side, 0.2, 1); }
		if (markFor == HELDON) { Say(p, "select", 0.8); WOSF_At.Buzz(p, side, 0.9, 4); }
		if (p.player == players[consoleplayer]) air.Corners(mark, at, markFor >= HELDON, min(1.0, double(markFor) / HELDON));
	}
}

// what turns after somebody
class WOSF_Hunter { Actor a, prey; PlayerPawn by; double turns; bool only; }

// ONE OF OUR OWN: what sticks, lies in wait, hunts or hangs on a chain. It flies as the missile it stands for, looks like it (or like the gun's own round, where there is a model of it), and when it is time
// it becomes that missile, at its death: so its blast, its sound and its damage are that missile's
class WOSF_Charge : Actor
{
	PlayerPawn by; WOSF_Gun gun; int whoseShot, hurt; WOSF_Flight how; class<Actor> blast;
	bool down, away, comes, spins, brief, bit; int age, since, leap, warned, left; Actor stuckTo, prey; Vector3 stuckAt; Name dressed; int swings; String saysHit;
	Array<WOSF_Link> links; transient TextureID linkPic; const LINKCM = 3.0;
	Default
	{
		Radius 5; Height 6; Speed 30; Damage 0; Projectile; +NOTELEPORT +DONTSPLASH +FORCEXYBILLBOARD +INTERPOLATEANGLES;
		Obituary "%o was caught by one of %k's.";
	}
	States
	{
	Spawn: TNT1 A -1; Stop;
	Death: "####" "#" -1; Stop;
	Crash: "####" "#" -1; Stop;
	XDeath: "####" "#" -1; Stop;
	Names: TNT1 A 0; Stop;
	}
	// it looks like the missile, where the gun has no model of its own round
	void Dress(class<Actor> k)
	{
		if (!k || CurState.sprite != GetSpriteIndex("TNT1")) return;
		let d = GetDefaultByType(k);
		State s = d.SpawnState;
		if (!s) return;
		sprite = s.sprite; frame = s.Frame; Scale = d.Scale; bBright = true;
	}
	override int SpecialMissileHit(Actor v)
	{
		if (v == by || (v is "WOSF_Charge") || (v == stuckTo)) return 1;                  // through it
		if (!down && WOSF_Game.Foe(v, by)) { bit = true; if (!bRipper) { stuckTo = v; stuckAt = level.Vec3Diff(v.pos, pos); } }
		return -1;
	}
	override int DoSpecialDamage(Actor v, int damage, Name type) { return Super.DoSpecialDamage(v, damage > 0 && hurt > 0 ? hurt : damage, type); }       // as much as the design says (Doom rolls a missile's times 1 to 8)
	override void Tick()
	{
		Super.Tick();
		if (bDestroyed || IsFrozen()) return;
		age++;
		if (!gun || !by || by.health <= 0) { Unchain(); if (comes) { Destroy(); return; } }
		if (spins && !down) pitch += 38;
		if (away) { Returning(); return; }
		if (!bMissile && !down) Landed();
		if (!bDestroyed && down && left > 0 && age > 20 && (since & 3) == 0 && (by.pos.xy - pos.xy).Length() < 44 && abs(by.pos.z - pos.z) < 60)      // it lies there, or sticks there, to be taken
		{
			if (gun) { gun.GiveBack(brief && bit ? 2 : 1); gun.Say(by, "catch", 0.8); }       // two, if it hit somebody (BD22 VR Reloaded's axes)
			Destroy();
		}
		if (bDestroyed) return;
		if (stuckTo)
		{
			if (stuckTo.bDestroyed || stuckTo.health <= 0) { stuckTo = null; if (how && how.chain != 'None') { Unchain(); Destroy(); return; } bNoGravity = false; }
			else SetOrigin(stuckTo.pos + stuckAt, true);
		}
		if (how && how.chain != 'None') { Hangs(); return; }
		if (how && how.swarm > 0 && !down && age >= 12) { Swarm(); return; }
		if (!down) { if (age > 350 && !comes) Go(); return; }
		since++;
		if (brief)                                                  // it lies there five seconds, and from the second one on it blinks red, faster and faster
		{
			if (since >= 175) { Destroy(); return; }
			if (since >= 70 && since % (since > 140 ? 3 : since > 105 ? 6 : 10) == 0) Blinks();
		}
		if (how && how.mine) Waits();
		else if (how && how.fuse > 0)
		{
			if (since % (how.fuse - since < 20 ? 4 : 10) == 0) Blinks();
			if (since >= how.fuse) Go();
		}
		else if (how && how.stick && since % 24 == 0) Blinks();
		if (!bDestroyed && comes && since == 18) { away = true; bNoGravity = true; stuckTo = null; }
	}
	void Blinks()
	{
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (air) { air.Speck(pos + (0, 0, height * 0.7), (0, 0, 0), 4, 7, 0xFF4028, 1); air.Speck(pos + (0, 0, height * 0.7), (0, 0, 0), 4, 2.6, 0xFFFFFF, 1); }
		if (gun) A_StartSound(gun.snd .. "tick", CHAN_BODY, 0, 0.4);
	}
	void Landed()
	{
		down = true; since = 0; vel = (0, 0, 0); bNoGravity = true;
		if (how && how.swarm > 0) { Swarm(); return; }
		if (saysHit != "") { Sound s = saysHit; A_StartSound(s, CHAN_BODY); }
		if (how && (how.stick || how.mine || how.fuse > 0 || how.chain != 'None') || comes)
		{
			if (!stuckTo && how && (how.mine || (how.fuse > 0 && !how.stick)) && pos.z > floorz + 1) { bNoGravity = false; Gravity = 0.6; }        // a mine off a wall falls to the floor
			return;
		}
		if (left > 0) return;                                   // a thrown thing that lies there to be picked up
		Go();
	}
	// it goes off
	void Go()
	{
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		Unchain();
		if (blast)
		{
			let m = Actor.Spawn(blast, pos + (0, 0, how && how.mine ? 26 : 1), ALLOW_REPLACE);
			if (m)
			{
				m.target = by; m.vel = (0, 0, 0); m.bMissile = false;
				if (air && gun) { air.Note(m, gun, whoseShot, true); air.Claim(m, gun); }
				State s = m.FindState("Death");
				if (s) m.SetState(s); else m.Destroy();
			}
		}
		if (air && gun && by) air.Burst(by, gun, whoseShot, pos, (0, 0, 1), hurt);
		Destroy();
	}
	void Waits()
	{
		if (leap > 0)
		{
			leap++;
			SetZ(min(ceilingz - height, pos.z + 3));
			if (leap > 11) Go();
			return;
		}
		if (since < 35) return;
		if (since == 35) { if (gun) A_StartSound(gun.snd .. "select", CHAN_BODY, 0, 0.8); }
		if ((since & 31) == 0) Blinks();
		if (((since + int(pos.x)) & 7) != 0) return;
		let it = BlockThingsIterator.Create(self, 90);
		while (it.Next()) { let a = it.thing; if (WOSF_Game.Foe(a, by) && a.bIsMonster && Distance3D(a) < 84 + a.radius && CheckSight(a, SF_IGNOREVISIBILITY)) { leap = 1; bNoGravity = true; stuckTo = null; if (gun) A_StartSound(gun.snd .. "tick", CHAN_BODY); return; } }
	}
	// eight and more of them, each after one of its own, for six seconds
	void Swarm()
	{
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		int n = how.swarm;
		for (int i = 0; air && gun && i < n; i++)
		{
			let c = Make(by, gun, whoseShot, blast, max(1, hurt), pos, null);
			if (!c) continue;
			double a = 360.0 * i / n + frandom[F2Shot](-10, 10);
			c.vel = (cos(a) * 9, sin(a) * 9, frandom[F2Shot](1, 6)); c.A_SetScale(Scale.x * 0.45); c.A_SetRenderStyle(Alpha, GetRenderStyle()); c.left = 0; c.swings = 1;
			air.Follows(c, by, 13, null, false);
		}
		if (gun) A_StartSound(gun.snd .. "select", CHAN_AUTO);
		Destroy();
	}
	// ---- THE CHAIN
	void Hangs()
	{
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (!gun || !air) { Destroy(); return; }
		Vector3 m = WOSF_At.At(by, gun.side, gun.Nose()), d = level.Vec3Diff(m, pos); double l = d.Length();
		Lay(m, d, l);
		if (!down) { if (l > 1100) { Unchain(); Destroy(); } return; }
		since++;
		bool held = by.player && (by.player.cmd.buttons & (gun.Fires() | gun.Alts())) && (gun.side ? by.player.OffhandWeapon : by.player.ReadyWeapon) == gun;
		if (!held || since > how.hold || (!stuckTo && how.chain != 'fly' && since > 8)) { Unchain(); Destroy(); return; }
		Vector3 u = l > 1 ? d / l : (0, 0, 1);
		if (how.chain == 'fly')
		{
			if (l < 70 || (stuckTo && stuckTo.bDestroyed)) { Unchain(); Destroy(); return; }
			by.vel = by.vel * 0.5 + u * clamp(l / 12, 8, 26);
		}
		else if (stuckTo && !stuckTo.bBoss)
		{
			if (how.chain == 'reel')
			{
				if (l < 64 + stuckTo.radius) stuckTo.vel = (0, 0, 0); else { Vector3 v = -u * clamp(l / 10, 7, 24); stuckTo.vel = (v.xy, max(v.z, stuckTo.pos.z <= stuckTo.floorz ? 1.5 : v.z)); }
			}
			else stuckTo.vel.xy = (0, 0);
			if (since % 20 == 1) WOSF_Game.Stun(stuckTo, 24);
		}
		if (how.chain == 'shock' && stuckTo && since % 10 == 1)
		{
			air.Credit(gun);
			air.Chain(by, m, stuckTo, max(1, hurt / 3), 3, gun.glowOf[whoseShot]);
			air.Paid(gun);
		}
		if (since % 6 == 0) WOSF_At.Buzz(by, gun.side, 0.35, 3);
	}
	// links from the muzzle to it, as RSQ Grapple's chain has them (claw.zs): the engine's light pictures, no actors, on a list it does not tick; with a ripple that dies away as it flies
	void Lay(Vector3 from, Vector3 d, double l)
	{
		int want = clamp(int(l / LINKCM), 0, 240); double gap = want > 0 ? l / want : LINKCM;
		if (!linkPic.IsValid()) linkPic = TexMan.CheckForTexture("graphics/wosf/link.png", TexMan.Type_Any);
		while (links.Size() > want) { let k = links[links.Size() - 1]; if (k) k.Destroy(); links.Pop(); }
		if (l < 1) return;
		Vector3 u = d / l, s = (-u.y, u.x, 0);
		s = s.Length() < 0.01 ? (1, 0, 0) : s.Unit();
		double amp = down ? 0 : 2.5 * exp(-age / 8.0);
		for (int i = 0; i < want; i++)
		{
			double k = gap * i;
			Vector3 q = from + u * k + s * (amp * sin(180.0 * k / l) * sin(k * 7.5 - age * 50));
			if (i >= links.Size()) links.Push(null);
			let v = links[i];
			if (!v)
			{
				v = WOSF_Link(VisualThinker.Spawn("WOSF_Link", linkPic, q, (0, 0, 0), 1.0, 0, (i & 1) ? 90 : 0, (0.055, 0.055), (0, 0), STYLE_Translucent));
				links[i] = v;
				if (v) v.ChangeStatNum(WOSF_Link.STAT_LINK);
			}
			if (v) v.Put(q, v.Pos);
		}
	}
	void Unchain() { for (int i = 0; i < links.Size(); i++) if (links[i]) links[i].Destroy(); links.Clear(); }
	override void OnDestroy() { Unchain(); Super.OnDestroy(); }
	// ---- a thrown one that comes back to the hand (others.zs)
	void Returning()
	{
		if (!by || !gun) { Destroy(); return; }
		Vector3 h = WOSF_At.At(by, gun.side, (0, 0, 0)), d = level.Vec3Diff(pos, h); double l = d.Length();
		if (l < 34) { gun.Caught(by); Destroy(); return; }
		bNoClip = true; bMissile = false; pitch += 38;
		SetOrigin(pos + d / l * min(l, 34), true);
	}

	static WOSF_Charge Make(PlayerPawn p, WOSF_Gun g, int k, class<Actor> blast, int hurt, Vector3 at, WOSF_Flight f)
	{
		class<Actor> c = g.chargeKind;
		if (!c) c = "WOSF_Charge";
		let a = WOSF_Charge(Actor.Spawn(c, at, NO_REPLACE));
		if (!a) return null;
		a.by = p; a.target = p; a.gun = g; a.whoseShot = k; a.blast = blast; a.hurt = hurt; a.how = f;
		a.SetDamage(f || !blast ? hurt : 0);                     // a hunter's bite is its blast
		a.Dress(blast);
		if (f && f.drop > 0) { a.bNoGravity = false; a.Gravity = f.drop; }
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (air) { air.Note(a, g, k, true); air.Claim(a, g); air.Lay(a, f ? max(1, f.most) : 40); }
		return a;
	}
}
// what a launcher shoots that has no missile of the game's behind it: a harpoon, a sticky thing whose blast is all in `does`
class WOSF_Dart : Actor
{
	Default { Radius 5; Height 6; Speed 45; Damage 0; Projectile; }
	States { Spawn: TNT1 A -1; Stop; Death: TNT1 A 1; Stop; }
}
class WOSF_Link : VisualThinker
{
	const STAT_LINK = 22;
	void Put(Vector3 to, Vector3 from) { Prev = from; Pos = to; UpdateSector(); }
}

extend class WOSF_Game
{
	Array<WOSF_Hunter> hunters; Array<WOSF_Charge> charges;
	// how far off a line somebody is, in degrees, from his edge
	static double Off(Vector3 at, Vector3 way, Actor a)
	{
		Vector3 d = level.Vec3Diff(at, Middle(a)); double l = d.Length();
		return (l > 1 ? acos(clamp((d dot way) / l, -1, 1)) : 0) - atan(a.radius / max(8, l));
	}
	Actor Nearest(PlayerPawn p, Vector3 at, Vector3 way, double far, double wide, Actor eyes)
	{
		Actor m = null; double best = wide;
		let it = BlockThingsIterator.CreateFromPos(at.x, at.y, at.z - far, far * 2, far, false);
		while (it.Next())
		{
			let a = it.thing;
			if (!Foe(a, p) || !a.bIsMonster || level.Vec3Diff(at, Middle(a)).Length() > far) continue;
			double o = Off(at, way, a);
			if (o < best && (eyes ? eyes : Actor(p)).CheckSight(a, SF_IGNOREVISIBILITY)) { best = o; m = a; }
		}
		return m;
	}
	void Follows(Actor a, PlayerPawn p, double turns, Actor prey, bool only)
	{
		let h = new("WOSF_Hunter"); h.a = a; h.by = p; h.turns = turns; h.prey = prey; h.only = only;
		hunters.Push(h);
	}
	void HuntTick()
	{
		if (level.isFrozen()) return;
		for (int i = hunters.Size() - 1; i >= 0; i--)
		{
			let h = hunters[i]; let a = h.a;
			if (!a || !a.bMissile || (a is "WOSF_Charge" && WOSF_Charge(a).age > 210)) { if (a && a is "WOSF_Charge" && a.bMissile && !WOSF_Charge(a).spins) WOSF_Charge(a).Go(); hunters.Delete(i); continue; }
			double s = a.vel.Length();
			if (s < 0.1) continue;
			Vector3 v = a.vel / s;
			if (h.prey && !Foe(h.prey, h.by)) h.prey = null;
			if (!h.prey && !h.only && (level.maptime + i) % 4 == 0) h.prey = Nearest(h.by, a.pos, v, 900, WOSF_Charge(a) ? 180 : 40, a);
			if (!h.prey) continue;
			Vector3 d = level.Vec3Diff(a.pos, Middle(h.prey)); double l = d.Length();
			if (l < 1) continue;
			d /= l;
			double off = acos(clamp(v dot d, -1, 1));
			if (l > 24 && off > h.turns) { double k = h.turns / off; Vector3 q = v * (1 - k) + d * k; double m = q.Length(); if (m > 0.0001) d = q / m; else d = v; }
			if (WOSF_Charge(a) && !WOSF_Charge(a).spins) s = min(26, s + 1.2);
			a.vel = d * s; a.angle = VectorAngle(d.x, d.y); a.pitch = -asin(clamp(d.z, -1, 1));
		}
		for (int i = charges.Size() - 1; i >= 0; i--) if (!charges[i]) charges.Delete(i);
	}
	// no more than `most` of one gun's lie about: the oldest goes off
	void Lay(WOSF_Charge c, int most)
	{
		charges.Push(c);
		int n = 0;
		for (int i = charges.Size() - 1; i >= 0; i--)
		{
			let q = charges[i];
			if (!q) continue;
			if (q.gun == c.gun && q.whoseShot == c.whoseShot && !q.comes && ++n > most) { q.Go(); }
		}
	}
	bool AllOff(WOSF_Gun g)
	{
		bool any1 = false;
		for (int i = charges.Size() - 1; i >= 0; i--)
		{
			let q = charges[i];
			if (q && q.gun == g && q.down && q.how && q.how.stick && q.how.fuse <= 0) { any1 = true; q.Go(); }
		}
		return any1;
	}
	// four corners of light round somebody, closing in as the gun takes hold of him
	void Corners(Actor a, Vector3 from, bool has, double f)
	{
		Vector3 m = Middle(a), d = level.Vec3Diff(from, m); double l = max(1, d.Length());
		Vector3 s = (-d.y, d.x, 0); s = s.Length() > 0.1 ? s.Unit() : (1, 0, 0);
		double w = (a.radius * 1.1 + 4) * (1.9 - 0.9 * f), h = (a.height * 0.5 + 4) * (1.9 - 0.9 * f), big = clamp(l / 260, 0.7, 3.5);
		Color c = has ? 0xFF3020 : 0x60FF70;
		for (int i = -1; i < 2; i += 2) for (int j = -1; j < 2; j += 2) for (int k = 0; k < 4; k++)
		{
			Speck(m + s * (i * (w - k * 1.6 * big)) + (0, 0, j * h), a.vel, 1, big * 1.9, c, 1);
			if (k > 0) Speck(m + s * (i * w) + (0, 0, j * (h - k * 1.6 * big)), a.vel, 1, big * 1.9, c, 1);
		}
	}
}
