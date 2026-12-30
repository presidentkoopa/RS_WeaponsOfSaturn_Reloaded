// NEW KINDS OF SHOT (docs/WORK_ORDER_NEW_WEAPONS.md, jobs 1 to 3; his yes, 2026-12-24 14:41). Written, never run.
//
// A LINE OUT OF THE BARREL. Instead of a bullet a gun, or a second kind of shot on it, may let go of a line: Gun(comes=) or Shot(comes=):
//   beam   stays while the trigger is held, from the real muzzle down the real bore, ended where it hits. The rod is a LAYER OF THE GUN, so it moves with the hand every frame and never trails
//          it (RSQ Laser Sight, beam.zs). Solid: a thin white core and threads round it, no pane of light anywhere.
//   rail   one line at once, through everything that lives, to the wall
//   flame  a cone: everything in it that can be seen is hurt; a mine or a barrel in it goes up (RSQ Gadgets, sentry.zs, Flame)
//   arc    lightning that jumps to the next one, stops them short, and runs through all who stand in the same water (RSQ Gadgets, sentry.zs, Shock)
// Each goes at the gun's own pace (tics), for its own price (use), with its own damage a time: a beam of 8 at 5 tics hurts seven times a second. So its magazine, reload and dry click are the gun's.
//
// WHAT A HIT DOES. does=[Hit('burn', 3)]: one list for bullets, lines and missiles alike (Hits, below).
extend class WOSF_Gun
{
	const LN_NONE = 0; const LN_BEAM = 1; const LN_RAIL = 2; const LN_FLAME = 3; const LN_ARC = 4;
	const L_LINE = 2490;                                        // two rods, and the other hand's 30 on
	const WHOSE = 5; const HITS = 4;                // 0 its own shot, then its other kinds (SHOTKINDS); four things a hit can do
	int lineOf[WHOSE], lookOf[WHOSE]; double reachOf[WHOSE]; Color glowOf[WHOSE];
	Name hitWhat[WHOSE * HITS]; double hitMuch[WHOSE * HITS], hitWide[WHOSE * HITS];
	int lineNow, lineAt, lineHold; bool lineOn, humming;        // which of them is going, since when, and how long one shot of it lasts to look at
	double lineLen, lineRod;                                    // cm: how long it is now, and the rod that is drawn for it
	int lineFrame;

	clearscope bool DoesAny(int k) { return k >= 0 && k < WHOSE && hitWhat[k * HITS] != 'None' && hitWhat[k * HITS] != ''; }
	clearscope bool Steady(int k) { return k >= 0 && k < WHOSE && (lineOf[k] == LN_BEAM || lineOf[k] == LN_FLAME); }          // it goes on, and does not go off
	// how it is set, in a word, for the wheel's sheet and the gun cards
	clearscope String Mode()
	{
		if (sel >= 2 && sel - 2 < kindN) return kName[sel - 2].MakeUpper();
		if (modes != SELECTOR && kindN == 0) return "";
		return sel == 1 || modes == SINGLE ? "SINGLE" : "AUTO";
	}

	// THE MOUTH: where the line starts, which way the bore points, and how many map units a cm along it is. A muzzle that is through a wall starts at the hand
	Vector3, Vector3, double Bore(PlayerPawn p)
	{
		Vector3 m = WOSF_At.At(p, side, Nose()), d = WOSF_At.At(p, side, Nose() + (100, 0, 0)) - m;
		double l = d.Length();
		if (l < 0.001) { d = (cos(p.angle), sin(p.angle), 0); l = 34; } else d /= l;
		Vector3 h = WOSF_At.Good(p, side) ? Hand0(p) : p.pos + (0, 0, p.height * 0.7), q = m - h;
		double far = q.Length();
		FLineTraceData t;
		if (far > 1 && p.LineTrace(VectorAngle(q.x, q.y), far, -asin(clamp(q.z / far, -1, 1)), TRF_ABSPOSITION | TRF_THRUACTORS, h.z, h.x, h.y, t) && t.HitType != TRACE_HitNone) m = h;
		return m, d, l / 100;
	}
	// how far it goes before something is in the way
	static double Clear(PlayerPawn p, Vector3 at, Vector3 way, double far, bool through = false)
	{
		FLineTraceData t;
		p.LineTrace(VectorAngle(way.x, way.y), far, -asin(clamp(way.z, -1, 1)), TRF_ABSPOSITION | (through ? TRF_THRUACTORS : 0), at.z, at.x, at.y, t);
		return t.HitType == TRACE_HitNone ? far : t.Distance;
	}

	// ONE SHOT OF IT (A_Shoot). True: this pull has just begun
	bool Begins(int k) { return !lineOn || lineNow != k; }
	void FireLine(PlayerPawn p, WOSF_Game air, int k, int hurt)
	{
		Vector3 at, way; double cm;
		[at, way, cm] = Bore(p);
		lineNow = k; lineAt = level.maptime; lineOn = true;
		lineHold = Steady(k) ? restTics + max(0, fPace + (k > 0 ? kTics[k - 1] : 0)) + 3 : 3;
		class<Actor> puff = puffKind;
		switch (lineOf[k])
		{
		case LN_BEAM: air.Strike(p, at, way, reachOf[k], hurt, 'Plasma', puff); break;
		case LN_RAIL: air.Rail(p, self, at, way, reachOf[k], hurt, glowOf[k]); break;
		case LN_FLAME: air.Flame(p, at, way, reachOf[k], hurt, lookOf[k]); break;
		case LN_ARC: air.Arc(p, at, way, reachOf[k], hurt, glowOf[k]); break;
		}
	}
	// ---- every tic it is in the hand (PartWork): the sound of it, the rod's length, the flame
	void LineTick(PlayerPawn p)
	{
		if (lineOn && (level.maptime < lineAt || level.maptime - lineAt > lineHold)) lineOn = false;
		int chan = side ? CHAN_7 : CHAN_6;
		bool hum = lineOn && Steady(lineNow);
		if (hum && !humming) { Sound s = snd .. "hum"; p.A_StartSound(s, chan, CHANF_LOOPING, 0.9); }
		if (!hum && humming) { p.A_StopSound(chan); Say(p, "end", 0.8); }
		humming = hum;
		int kind = lineOn ? lineOf[lineNow] : LN_NONE;
		bool rod = kind == LN_BEAM || kind == LN_RAIL;
		if (kind != LN_NONE && kind != LN_ARC)
		{
			Vector3 at, way; double cm;
			[at, way, cm] = Bore(p);
			double far = Clear(p, at, way, reachOf[lineNow], kind == LN_RAIL);
			let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
			if (air && kind == LN_FLAME) air.Jet(p, at, way, far, lookOf[lineNow]);
			if (air && kind == LN_BEAM) air.Burning(at + way * max(0, far - 1.5), way, glowOf[lineNow]);
			if (rod)
			{
				lineLen = far / max(0.01, cm);
				lineFrame = 0; lineRod = 10;                     // the longest rod that does not pass what it hits. A second one ends just there, so no length between is missed (gun.py, Rods)
				while (lineFrame < 9 && lineRod * 2 <= lineLen) { lineFrame++; lineRod *= 2; }
				if (lineLen < 10) rod = false;
			}
		}
		for (int i = 0; i < 2; i++)
		{
			Layer(p, L_LINE + i, "PartSign", rod);
			let ps = rod ? p.player.FindPSprite(L_LINE + i + side * 30) : null;
			if (ps && ps.Caller == self) { Name n = String.Format("%s%d", code, lineNow + 1); ps.Sprite = GetSpriteIndex(n); ps.Frame = lineFrame + i * 10; }
		}
	}
	void LineOff(PlayerPawn p)
	{
		if (humming) p.A_StopSound(side ? CHAN_7 : CHAN_6);
		humming = false; lineOn = false;
		for (int i = 0; i < 2; i++) p.player.SetPsprite(L_LINE + i + side * 30, null);
	}
	ui Vector3 LinePlace(int i) { return Nose() + (i ? max(0, lineLen - lineRod) : 0, 0, 0); }
}

// every living thing a rail goes through, in order, and the wall that ends it
class WOSF_Through : LineTracer
{
	PlayerPawn by; Array<Actor> met; Array<double> at;
	const STOPS = Line.ML_BLOCKEVERYTHING | Line.ML_BLOCKHITSCAN;
	override ETraceStatus TraceCallback()
	{
		if (Results.HitType != TRACE_HitActor) return TRACE_Stop;
		let a = Results.HitActor;
		if (a && a != by && a.bShootable && met.Find(a) == met.Size()) { met.Push(a); at.Push(Results.Distance); }
		return TRACE_Skip;
	}
}
// who is burning, frozen and so on: one a monster, in one list
class WOSF_Ail
{
	Actor who; PlayerPawn by; WOSF_Gun gun;
	int burn, frost, beat, sick; double acid;                   // tics it still burns and is slowed; the next bite of each; how much poison is in it, and acid on it
}

extend class WOSF_Game
{
	const AILING = 48; const JUMP = 190.0; const WATER = 320.0; const CONE = 17.0;             // (the sentry's own numbers: 190, 320, 17)
	WOSF_Gun doGun; int doKind; bool inHit;                      // whose shot is landing this moment, and which kind of it. inHit: what a hit does is hurting somebody, and that is not a hit of its own
	int hadTic; Array<Actor> hadIt;                         // who has had it already this tic: nine pellets set one fire
	Array<Actor> shotActor; Array<WOSF_Gun> shotGun; Array<int> shotKind, shotDead; Array<double> shotX, shotY, shotZ;      // its missiles in the air
	Array<WOSF_Ail> ails;
	transient bool asked1; transient Service bonsai;
	transient TextureID speckPic;

	void Doing(WOSF_Gun g, int k) { doGun = g; doKind = k; }
	// RSQ BALLISTICS IS THE ONE HOME OF BULLETS THAT FLY (his words, truebullets.zs, 2026-12-23: "it covers every shot fired by the player"). With it there and its True Bullets on, our own stand
	// down and it takes the shot as the engine hands it on. But for a shot that does something to what it hits: that has to come back to the gun it left (bullets.zs)
	static bool TheirsFly()
	{
		Name n = 'RSQBL_TrueBullets'; class<Object> c = n;
		return c && WOSF_At.F('rsqbl_on', 0) != 0 && WOSF_At.F('rsqbl_true_bullets', 0) != 0;
	}
	// RSQ GUN BONSAI IS TOLD WHICH GUN DID IT, instead of guessing the hand (rsq/zscript/core.zs, RSQ_MeleeUpgradeService). Each Credit has its Paid
	Service Asked()
	{
		if (!asked1) { asked1 = true; bonsai = ServiceIterator.Find("RSQ_MeleeUpgradeService").Next(); }
		return bonsai;
	}
	void Credit(WOSF_Gun g) { let s = Asked(); if (s && g) s.GetInt("credit.push", "", 0, 0, g); }
	void Paid(WOSF_Gun g) { let s = Asked(); if (s && g) s.GetInt("credit.pop", "", 0, 0, g); }

	void Claim(Actor a, WOSF_Gun g) { let s = Asked(); if (s && a && !a.master) { a.master = g; s.GetInt("claim", "", -1, 0, a); } }          // a missile, and all it spawns, is this gun's

	static bool Foe(Actor a, PlayerPawn p)
	{
		if (!a || a == p || !a.bShootable || a.health <= 0 || a.bDormant) return false;
		if (a.player) return deathmatch;
		return a.bIsMonster ? !a.bFriendly : a is "ExplosiveBarrel";
	}
	static Vector3 Middle(Actor a) { return a.pos + (0, 0, a.height * 0.55); }
	// a shot from a place, by a thing that is not the player: no handler takes it for a new bullet of his, and the damage and the kill are his all the same (as bullets.zs, Land)
	Actor Shooter(PlayerPawn p, Vector3 at)
	{
		Name other = 'RSQBL_Shooter'; class<Actor> k = other;
		Actor by = k ? Actor.Spawn(k, at) : null;
		if (!by)
		{
			class<Actor> c = "WOSF_Slug";
			if (!slug) slug = Actor.Spawn(c, at);
			by = slug;
		}
		if (by) { by.SetOrigin(at, false); by.target = p; }
		return by;
	}
	void Strike(PlayerPawn p, Vector3 at, Vector3 way, double far, int hurt, Name kind, class<Actor> puff)
	{
		let by = Shooter(p, at);
		if (!by || far < 1) return;
		if (!puff) puff = "BulletPuff";
		double ang = VectorAngle(way.x, way.y), pit = -asin(clamp(way.z, -1, 1));
		by.angle = ang; by.pitch = pit;
		bool was = p.bShootable, flies = by.bMissile;
		by.bMissile = true; p.bShootable = false;               // so it can set off a switch that is shot at; and nobody shoots himself in the foot
		by.LineAttack(ang, far, pit, hurt, kind, puff, LAF_ABSPOSITION | LAF_TARGETISSOURCE | LAF_NORANDOMPUFFZ, null, at.z, at.x, at.y);
		p.bShootable = was; if (by) by.bMissile = flies;
	}
	void Harm(PlayerPawn p, Actor a, Actor by, int much, Name kind, Vector3 way, int flags = 0)
	{
		if (a && much > 0) a.DamageMobj(by ? by : Actor(p), p, much, kind, (by ? DMG_INFLICTOR_IS_PUFF : 0) | flags, VectorAngle(way.x, way.y));
	}

	// ---- RAIL
	void Rail(PlayerPawn p, WOSF_Gun g, Vector3 at, Vector3 way, double far, int hurt, Color c)
	{
		class<Actor> puff = g.puffKind;
		let t = new("WOSF_Through");
		t.by = p;
		if (t.Trace(at, level.PointInSector(at.xy), way, far, TRACE_HitSky, WOSF_Through.STOPS, false, p) && t.Results.HitType != TRACE_HitNone) far = t.Results.Distance;
		let by = Shooter(p, at);
		double last = 0;
		for (int i = 0; i < t.met.Size(); i++)
		{
			let a = t.met[i];
			if (!a || t.at[i] > far) continue;
			last = max(last, t.at[i] + a.radius * 2);
			Vector3 q = at + way * t.at[i];
			if (!a.bNoBlood && !a.bDormant) a.SpawnBlood(q, VectorAngle(-way.x, -way.y), hurt);
			Harm(p, a, by, hurt, 'Railgun', way);
		}
		// and the wall, from a little before it: its mark, a switch, a door
		if (t.Results.HitType != TRACE_HasHitSky && far - last > 12) Strike(p, at + way * (far - 8), way, 24, hurt, 'Railgun', puff);
		// what is left of it in the air: a straight thread, and a second one winding round it
		int n = clamp(int(far / 9), 4, 160);
		Vector3 s = (-way.y, way.x, 0); double l = s.Length();
		s = l > 0.01 ? s / l : (1, 0, 0);
		Vector3 u = way cross s;
		for (int i = 0; i < n; i++)
		{
			double k = far * i / n, w = i * 31.0;
			Vector3 q = at + way * k;
			Speck(q, (0, 0, 0), 9, 2.2, 0xFFFFFF, 0.9);
			Vector3 o = s * cos(w) + u * sin(w);
			Speck(q + o * 1.6, o * 0.10, 16 + (i & 7), 1.7, c, 0.8);
		}
	}

	// ---- FLAME: what is in the cone, seen from the hand that holds it
	void Flame(PlayerPawn p, Vector3 at, Vector3 way, double far, int hurt, int look)
	{
		static const Name KINDS[] = { 'Fire', 'Ice', 'Slime' };
		let by = Shooter(p, at);
		Array<Actor> hit;                                       // asked first, hurt after: what dies may take others off the list
		let it = BlockThingsIterator.CreateFromPos(at.x, at.y, at.z - far, far * 2, far, false);
		while (it.Next())
		{
			let a = it.thing;
			if (!Foe(a, p)) continue;
			Vector3 d = level.Vec3Diff(at, Middle(a));
			double l = d.Length();
			if (l > far + a.radius) continue;
			double off = l > 1 ? acos(clamp((d dot way) / l, -1, 1)) : 0;
			if (off > CONE + atan(a.radius / max(8, l)) || !p.CheckSight(a, SF_IGNOREVISIBILITY)) continue;
			hit.Push(a);
		}
		for (int i = 0; i < hit.Size(); i++)
		{
			let a = hit[i];
			if (!a) continue;
			bool barrel = !a.bIsMonster && !a.player;
			Harm(p, a, by, barrel && look == 0 ? a.health + 10 : hurt, KINDS[clamp(look, 0, 2)], way, DMG_THRUSTLESS);
		}
	}
	// the look of it, a tic at a time: puffs that fly to where the wall is, and no further (fx.zs, Puff: F1 and F2 are RS_CombatFX's fire, D1 and D2 its dust)
	void Jet(PlayerPawn p, Vector3 at, Vector3 way, double far, int look)
	{
		if (!ready) Load();
		int life = 15;
		for (int i = 0; i < (fx > 1 ? 3 : 2); i++)
		{
			Vector3 v = Near(way, 0.16) * (far * Rnd(0.75, 1.0) / life) + p.vel, q = at + way * Rnd(0, 6);
			if (look == 0) Puff(random[FX](0, 1) ? F1 : F2, q, v, 5 * Rnd(0.8, 1.3), 2.6, life, 0.85, LIT | ADD | MOVIE | SURE, 0xFFFFFF, v * -0.02 + (0, 0, 0.05), 0.02);
			else Puff(random[FX](0, 1) ? D1 : D2, q, v, 4 * Rnd(0.8, 1.3), 2.2, life, 0.8, LIT | MOVIE | SURE, look == 1 ? 0xBFE8FF : 0x8CE030, v * -0.02 + (0, 0, look == 1 ? 0 : -0.06), 0.02);
		}
		Color c = look == 0 ? 0xFFC060 : look == 1 ? 0xE8FAFF : 0xC8FF70;
		for (int i = 0; i < 2; i++) Speck(at + way * Rnd(0, 4), Near(way, 0.3) * (far * Rnd(0.5, 1.1) / life) + p.vel, life, Rnd(0.8, 1.8), c, 1, (0, 0, look == 0 ? 0.06 : -0.12));
	}
	// where a beam is burning: a hard point of light, and what flies off it
	void Burning(Vector3 at, Vector3 way, Color c)
	{
		Speck(at, (0, 0, 0), 2, 7 * Rnd(0.8, 1.2), c, 0.9); Speck(at, (0, 0, 0), 2, 3.4, 0xFFFFFF, 1);
		for (int i = 0; i < 2; i++) Speck(at, (Near(-way, 1.2)) * Rnd(1, 4), 8, Rnd(0.8, 1.5), i ? c : Color(255, 240, 208), 1, (0, 0, -0.3));
	}

	// ---- ARC
	void Arc(PlayerPawn p, Vector3 at, Vector3 way, double far, int hurt, Color c)
	{
		Actor m = null; double best = 14;                       // the one nearest the line, in degrees
		let it = BlockThingsIterator.CreateFromPos(at.x, at.y, at.z - far, far * 2, far, false);
		while (it.Next())
		{
			let a = it.thing;
			if (!Foe(a, p)) continue;
			Vector3 d = level.Vec3Diff(at, Middle(a));
			double l = d.Length();
			if (l > far) continue;
			double off = (l > 1 ? acos(clamp((d dot way) / l, -1, 1)) : 0) - atan(a.radius / max(8, l));
			if (off < best && p.CheckSight(a, SF_IGNOREVISIBILITY)) { best = off; m = a; }
		}
		if (!m) { Bolt(at, at + way * WOSF_Gun.Clear(p, at, way, far), c); return; }
		Chain(p, at, m, hurt, 3, c);
	}
	// from one to the next: 1, then 0.77, then 0.54 of it (26, 20, 14)
	void Chain(PlayerPawn p, Vector3 from, Actor m, int hurt, int jumps, Color c)
	{
		Array<Actor> had; Actor wet = null;
		let by = Shooter(p, from);
		for (int i = 0; i < jumps && m; i++)
		{
			had.Push(m);
			Vector3 to = Middle(m);
			Bolt(from, to, c);
			if (!wet && InWater(m)) wet = m;
			Actor nx = null; double best = JUMP;
			if (i < jumps - 1)
			{
				let it = BlockThingsIterator.Create(m, JUMP);
				while (it.Next())
				{
					let q = it.thing;
					if (!Foe(q, p) || had.Find(q) < had.Size()) continue;
					double d = m.Distance3D(q);
					if (d < best && m.CheckSight(q, SF_IGNOREVISIBILITY)) { best = d; nx = q; }
				}
			}
			Harm(p, m, by, int(hurt * (1 - i * 0.23) + 0.5), 'Electric', to - from, DMG_THRUSTLESS);
			Stun(m, 24);
			from = to; m = nx;
		}
		if (!wet) return;
		Array<Actor> pool;                                      // the water carries it
		let it = BlockThingsIterator.Create(wet, WATER);
		while (it.Next() && pool.Size() < 12)
		{
			let q = it.thing;
			if (Foe(q, p) && InWater(q) && wet.Distance2D(q) <= WATER && had.Find(q) == had.Size()) pool.Push(q);
		}
		Vector3 w = wet.pos + (0, 0, 6);
		for (int i = 0; i < pool.Size(); i++)
		{
			let q = pool[i];
			if (!q) continue;
			Bolt(w, q.pos + (0, 0, 6), c);
			Harm(p, q, by, int(hurt * 0.54 + 0.5), 'Electric', (0, 0, 1), DMG_THRUSTLESS);
			Stun(q, 24);
		}
	}
	static bool InWater(Actor a)
	{
		if (!a || a.pos.z > a.floorz + 1) return false;
		let t = a.GetFloorTerrain();
		return t && t.IsLiquid;
	}
	void Bolt(Vector3 a, Vector3 b, Color c)
	{
		Vector3 d = level.Vec3Diff(a, b), j = (0, 0, 0);
		int n = clamp(int(d.Length() / 6), 4, 60);
		for (int i = 0; i <= n; i++)
		{
			double k = 1 - abs(2.0 * i / n - 1);
			j = j * 0.6 + Any() * 5;
			Speck(a + d * (double(i) / n) + j * min(1, k * 3), (0, 0, 0), 6, (i & 1) ? 1.6 : 2.4, (i & 1) ? Color(255, 255, 255) : c, 1);
		}
	}
	// one point of light. Its picture is in every set, with effects or without
	void Speck(Vector3 at, Vector3 vel, int life, double wide, Color c, double alpha, Vector3 acc = (0, 0, 0))
	{
		if (!speckPic.IsValid()) speckPic = TexMan.CheckForTexture("graphics/wosf/dot.png", TexMan.Type_Any);
		FSpawnParticleParams q;
		q.color1 = c; q.texture = speckPic; q.style = STYLE_Add; q.flags = SPF_FULLBRIGHT;
		q.lifetime = max(1, life); q.pos = at; q.vel = vel; q.accel = acc; q.size = wide * 1.54; q.sizestep = 0;
		q.startalpha = alpha; q.fadestep = -1;
		if (life <= 1) { q.lifetime = 2; q.fadestep = 0; }       // for one tic only: the engine counts it down before it draws it, and with 1 none of these was ever seen (the marks of a lock, the ring where a thing is put)
		level.SpawnParticle(q);
	}

	// ---- WHAT A HIT DOES
	// burn N     N seconds: 4 every 15 tics. Another hit starts the time again, it does not pile up          (RSQ Gadgets, RSQGA_Burn)
	// poison N   N more in it, 40 at most: bites twice a second, the harder the more there is, and fades      (RSQ Gun Bonsai, Poison)
	// acid N     N of it on them: eats that much life in all, faster the less they have left                  (RSQ Gun Bonsai, Acid)
	// stun N     N tics (0: 24) held in their own pain. Never a boss                                          (RSQ Gadgets, Stun)
	// shock N    stunned, and it jumps to N more                                                              (RSQ Gadgets, Shock)
	// slow N     N seconds at half their pace
	// freeze N   N seconds frozen, and the next hard hit shatters it, when RSQ Gun Bonsai VR is there; without it, slow
	// down N     N seconds on the floor, when RSQ Gun Bonsai VR is there; without it, stunned
	// push N, pull N    shoved off by N; everything within 200 drawn to where it landed, by N
	// explode N, W      a blast of N, W wide (0: one and a half times N), where it landed
	// split N, W        N small shots in a ring from where it landed, W damage each (0: a third of the shot's)
	void Afflict(Actor a, PlayerPawn p, WOSF_Gun g, int k, int dealt, Vector3 way)
	{
		if (!a || a.health <= 0 || !g) return;
		if (hadTic != level.maptime) { hadTic = level.maptime; hadIt.Clear(); }
		if (hadIt.Find(a) < hadIt.Size()) return;
		hadIt.Push(a);
		for (int i = 0; i < g.HITS && a && a.health > 0; i++)
		{
			Name w = g.hitWhat[k * g.HITS + i]; double n = g.hitMuch[k * g.HITS + i];
			if (w == 'None' || w == '') break;
			bool boss = a.bBoss;
			if (w == 'burn') { let s = Ill(a, p, g); if (s) s.burn = max(s.burn, int(n * TICRATE)); }
			else if (w == 'poison') { let s = Ill(a, p, g); if (s) s.sick = min(40, s.sick + int(n)); }
			else if (w == 'acid') { let s = Ill(a, p, g); if (s) s.acid = min(400, s.acid + n); }
			else if (w == 'slow') { let s = Ill(a, p, g); if (s) s.frost = max(s.frost, int(n * TICRATE)); }
			else if (w == 'stun') Stun(a, n > 0 ? int(n) : 24);
			else if (w == 'push') { double m = n * min(1.5, 100.0 / max(20, a.Mass)); if (!boss) a.vel += (way.xy * m, m * 0.25); }
			else if (w == 'freeze')
			{
				let s = Asked();
				if (!s || s.GetInt("freeze", "", int(n * TICRATE), 3, a) == 0) { let l = Ill(a, p, g); if (l) l.frost = max(l.frost, int(n * TICRATE)); }
			}
			else if (w == 'down')
			{
				let s = Asked();
				if (!boss && (!s || s.GetInt("knockdown", "", max(1, int(n)), 0, a) == 0)) Stun(a, 35);
			}
			else if (w == 'shock')
			{
				Stun(a, 24);
				Actor nx = null; double best = JUMP;
				let it = BlockThingsIterator.Create(a, JUMP);
				while (it.Next()) { let q = it.thing; if (q != a && Foe(q, p)) { double d = a.Distance3D(q); if (d < best && a.CheckSight(q, SF_IGNOREVISIBILITY)) { best = d; nx = q; } } }
				if (nx) { bool was = inHit; inHit = true; Chain(p, Middle(a), nx, max(1, dealt * 3 / 4), max(1, int(n)), g.glowOf[k]); inHit = was; }
			}
		}
	}
	static void Stun(Actor a, int n)
	{
		if (!a || a.health <= 0 || !a.bIsMonster || a.bBoss) return;
		State s = a.FindState("Pain");
		if (!s) return;
		a.SetState(s);
		if (a && a.tics >= 0) a.tics = max(a.tics, n);
	}
	WOSF_Ail Ill(Actor a, PlayerPawn p, WOSF_Gun g)
	{
		if (!a.bIsMonster) return null;
		for (int i = 0; i < ails.Size(); i++) if (ails[i].who == a) { ails[i].by = p; ails[i].gun = g; return ails[i]; }
		if (ails.Size() >= AILING) ails.Delete(0);
		let s = new("WOSF_Ail"); s.who = a; s.by = p; s.gun = g;
		ails.Push(s);
		return s;
	}
	// where it landed, in a wall or in a body: a blast, a ring of small shots, a pull
	void Burst(PlayerPawn p, WOSF_Gun g, int k, Vector3 at, Vector3 off, int hurt)
	{
		bool was = inHit; inHit = true;
		at += off * 3;
		for (int i = 0; i < g.HITS; i++)
		{
			Name w = g.hitWhat[k * g.HITS + i]; double n = g.hitMuch[k * g.HITS + i], wide = g.hitWide[k * g.HITS + i];
			if (w == 'None' || w == '') break;
			if (w == 'explode')
			{
				let by = Shooter(p, at);
				Credit(g);
				if (by) by.A_Explode(int(n), int(wide > 0 ? wide : n * 1.5), 0, true);
				Paid(g);
				Speck(at, (0, 0, 0), 4, 34, 0xFFC070, 0.9); Speck(at, (0, 0, 0), 3, 16, 0xFFFFFF, 1);
				if (by) by.A_StartSound("weapons/rocklx", CHAN_AUTO, CHANF_OVERLAP, 0.45);
				for (int j = 0; j < 14; j++) Speck(at, Any() * Rnd(3, 8), 9 + j / 2, Rnd(1, 2.2), j & 1 ? 0xFFB050 : 0xFFE8B0, 1, (0, 0, -0.35));
			}
			else if (w == 'split')
			{
				int many = clamp(int(n), 1, 16), each = wide > 0 ? int(wide) : max(1, hurt / 3); double a0 = frandom[F2Shot](0, 360);
				class<Actor> puff = g.puffKind;
				Credit(g);
				for (int j = 0; j < many; j++)
				{
					double a = a0 + 360.0 * j / many, up = frandom[F2Shot](-14, 24);
					Vector3 d = (cos(a) * cos(up), sin(a) * cos(up), sin(up)) + off * 0.35;
					d = d.Unit();
					Strike(p, at, d, 320, each, 'Bullet', puff);
					Speck(at, d * 30, 5, 1.8, g.glowOf[k], 1);
				}
				Paid(g);
			}
			else if (w == 'pull')
			{
				let by = Shooter(p, at);
				let it = by ? BlockThingsIterator.Create(by, 200) : null;
				while (it && it.Next())
				{
					let a = it.thing;
					if (!Foe(a, p) || !a.bIsMonster || a.bBoss) continue;
					Vector3 d = level.Vec3Diff(Middle(a), at); double l = d.Length();
					if (l > 200 || l < 1) continue;
					a.vel += d / l * (n * min(1.5, 100.0 / max(20, a.Mass)));
				}
			}
		}
		inHit = was;
	}
	// ---- who was hit, and by whose shot. A bullet and a line hurt while their gun is named (Doing); a missile is known by itself
	int NoteOf(Actor a) { int i = a ? shotActor.Find(a) : shotActor.Size(); return i < shotActor.Size() ? i : -1; }
	override void WorldThingDamaged(WorldEvent e)
	{
		if (inHit || !e.Thing || e.Thing.player || e.Damage <= 0) return;
		let g = doGun; int k = doKind;
		if (!g) { int i = NoteOf(e.Inflictor); if (i >= 0) { g = shotGun[i]; k = shotKind[i]; } }
		if (!g || !g.DoesAny(k)) return;
		let p = PlayerPawn(g.owner);
		if (!p || e.DamageSource != p) return;
		Vector3 way = (cos(e.DamageAngle), sin(e.DamageAngle), 0);
		if (e.Inflictor) { Vector3 d = level.Vec3Diff(p.pos, e.Thing.pos); if (d.xy.Length() > 1) way = (d.xy.Unit(), 0); }
		Afflict(e.Thing, p, g, k, e.Damage, way);
	}
	// a bullet or a beam has landed (fx.zs, WorldHitscanFired)
	void Landed(WorldEvent e)
	{
		if (inHit || !doGun || !doGun.DoesAny(doKind)) return;
		let p = PlayerPawn(doGun.owner);
		if (!p) return;
		Vector3 d = level.Vec3Diff(e.AttackPos, e.DamagePosition); double l = d.Length();
		if (l < 0.5) return;
		Burst(p, doGun, doKind, e.DamagePosition, -d / l, max(1, e.Damage));
	}
	void Note(Actor a, WOSF_Gun g, int k, bool sees = false)      // sees: it has its own way of landing (flight.zs), and only who it hurts is asked
	{
		if (!a || !g.DoesAny(k)) return;
		shotActor.Push(a); shotGun.Push(g); shotKind.Push(k); shotDead.Push(sees ? 1 : 0); shotX.Push(a.pos.x); shotY.Push(a.pos.y); shotZ.Push(a.pos.z);
	}
	void ShotsTick()
	{
		if (level.isFrozen()) return;
		for (int i = shotActor.Size() - 1; i >= 0; i--)
		{
			let a = shotActor[i]; let g = shotGun[i];
			if (a && a.bMissile) { shotX[i] = a.pos.x; shotY[i] = a.pos.y; shotZ[i] = a.pos.z; continue; }
			if (shotDead[i] == 0 && g && g.owner && a)          // it has just landed. One that is gone altogether went into the sky
				Burst(PlayerPawn(g.owner), g, shotKind[i], a.pos, (0, 0, 0.5), g.shotDamage);
			if (a && ++shotDead[i] < 20) continue;              // its blast comes a little later, and is still its own
			shotActor.Delete(i); shotGun.Delete(i); shotKind.Delete(i); shotDead.Delete(i); shotX.Delete(i); shotY.Delete(i); shotZ.Delete(i);
		}
		for (int i = ails.Size() - 1; i >= 0; i--)
		{
			let s = ails[i]; let a = s.who;
			if (!a || a.health <= 0 || (s.burn <= 0 && s.frost <= 0 && s.sick <= 0 && s.acid <= 0)) { ails.Delete(i); continue; }
			s.beat++;
			bool was = inHit; inHit = true;
			Credit(s.gun);
			if (s.burn > 0 && --s.burn % 15 == 0) Harm(s.by, a, null, 4, 'Fire', (0, 0, 1), DMG_THRUSTLESS | DMG_NO_PAIN);
			if (a && a.health > 0 && s.sick > 0 && s.beat % 17 == 0) { Harm(s.by, a, null, 1 + s.sick / 4, 'Poison', (0, 0, 1), DMG_THRUSTLESS | DMG_NO_PAIN); s.sick--; }
			if (a && a.health > 0 && s.acid > 0 && s.beat % 7 == 0)
			{
				double left = clamp(double(a.health) / max(1, a.SpawnHealth()), 0, 1);
				int n = int(clamp(s.acid * (0.06 + 0.24 * (1 - left)), 1, s.acid + 1));
				s.acid = max(0, s.acid - n);
				Harm(s.by, a, null, n, 'Slime', (0, 0, 1), DMG_THRUSTLESS | DMG_NO_PAIN);
			}
			if (a && a.health > 0 && s.frost > 0) { s.frost--; if ((s.beat & 1) && a.tics > 0) a.tics++; }
			Paid(s.gun);
			inHit = was;
			if (a && (s.beat & 1)) Shows(s, a);
		}
	}
	// what it has, seen on it
	void Shows(WOSF_Ail s, Actor a)
	{
		Vector3 q = a.pos + (Rnd(-0.7, 0.7) * a.radius, Rnd(-0.7, 0.7) * a.radius, Rnd(0.1, 0.9) * a.height);
		if (s.burn > 0) { Speck(q, a.vel + (0, 0, Rnd(0.8, 1.8)), 12, Rnd(2, 4.5), random[FX](0, 1) ? 0xFF8A20 : 0xFFD060, 1); if (ready && fx && (s.beat & 3) == 1) Puff(random[FX](0, 1) ? F1 : F2, q, a.vel + (0, 0, 0.9), 14, 0.3, 18, 0.8, LIT | ADD | MOVIE); }
		if (s.sick > 0) Speck(q, (0, 0, 0.5), 14, Rnd(1, 2.2), 0xB050FF, 0.9);
		if (s.acid > 0) Speck(q, (0, 0, -0.6), 14, Rnd(1, 2.2), 0x9CFF30, 0.9, (0, 0, -0.1));
		if (s.frost > 0) Speck(q, (0, 0, -0.15), 16, Rnd(0.8, 1.8), 0xC0EEFF, 0.9);
	}
}

// HOW IT IS SET, for any mod that asks: RSQ Wheel's sheet (wr_stats.zs, FireMode) and RSQ Gun Cards ask every service with GunModeService in its name
class WOSF_GunModeService : Service
{
	override String GetString(String request, String stringArg, int intArg, double doubleArg, Object objectArg, Name nameArg)
	{
		let g = WOSF_Gun(objectArg);
		return g && request ~== "firemode" ? g.Mode() : "";
	}
}
