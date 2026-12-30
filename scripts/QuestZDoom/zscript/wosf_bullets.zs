// TRUE BULLETS: a shot that flies, instead of one that lands the instant you fire. From BD22 VR's True Bullets (its playerrounds.zs), made to
// cost next to nothing:
//   * the gun rolls its shot as ever (every pellet, its spread, its damage), and the engine is stopped just before it traces it
//   * a round is a few numbers in a list, not an actor. One loop flies them all, a trace each a tic, and what lands is used again
//   * its glow is a handful of particles made once, when it is fired: the engine flies them and takes them away by itself
//   * where it lands the very same shot is fired, from a hand's width off. So its damage, puff, blood, bullet hole, switches and kills are Doom's
// ENEMY TRUE BULLETS (wosf_foe_bullets): a monster's hitscan flies the same way, in the same list. As RSQ Optimization's Hitscans Become Rounds, after
// NoMoreHitscans by Agent_Ash and jekyllgrim (MIT):
// the engine is stopped before it traces, and where the round lands the monster itself fires the very same shot. Step off its line and it misses.
// THE DAKKA LOOK (wosf_bullet_look 0; the owner, 2026-12-28: "my bullets better be beautiful, like the mod i refrernced"): DakkaDoom's trail, sparks and puff, to its own numbers
// (ijon, WTFPL: acs/dakka_tracers.h, decorate/main/puffs.dec), as RSQ Ballistics has them (zscript/rsqbl/dakka.zs says what was measured on film, and what is not Dakka's).
//   * True Bullets off: the shot has landed, as Dakka's has, and the trail runs after it from the muzzle at Dakka's 256 units a tic. Nothing about the shot changes
//   * True Bullets on: the trail grows behind the round, at the round's own speed
// 1 is the glow the sets had. Monsters' rounds keep that glow either way.
class WOSF_Trail
{
	Vector3 at, dir;
	double left, next, run;            // how much of it is still to come; how far on the next dot lies; how far into the trail that is
	bool big;
}
class WOSF_Round
{
	Vector3 at, dir;
	double ang, pit, left, gone, lit;  // which way; how far it may still go, and has been; how far its glow has been made for
	int dmg, tail; Name kind; class<Actor> puff; int flags;
	Actor from; bool foe;              // whose it is; a monster's
	bool dakka;                        // it has Dakka's trail:
	WOSF_Trail trail;
	WOSF_Gun shotBy; int shotAs;        // out of which gun, and which of its kinds of shot (shots.zs)
}
// DakkaDoom's DakkaBulletSpark, DakkaBulletSpark2, and the pictures of its DakkaPuff
class WOSF_DakkaSpark : Actor
{
	Default { Radius 1; Height 1; Projectile; -NOGRAVITY +THRUACTORS BounceType "Doom"; +FORCEXYBILLBOARD +DONTSPLASH +NOTRIGGER Gravity 0.5; BounceFactor 0.1; RenderStyle "Add"; Scale 0.25; }
	States { Spawn: RBDK A 105 Bright; Stop; Death: TNT1 A 0; Stop; }
}
class WOSF_DakkaSpark2 : WOSF_DakkaSpark { Default { Scale 0.5; } }
class WOSF_DakkaPuff : Actor
{
	Default { Radius 0; Height 0; +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +FORCEXYBILLBOARD RenderStyle "Translucent"; Alpha 0.5; VSpeed 1; }
	States { Spawn: RBDK AB 4 Bright; RBDK CD 2; Stop; Names: RBDK E 0; Stop; }
}
// what a landing shot is fired by
class WOSF_Slug : Actor
{
	Default { Radius 1; Height 1; +NOINTERACTION +NOBLOCKMAP +NOGRAVITY +DONTSPLASH +NOTELEPORT +MISSILE }
	States { Spawn: TNT1 A -1; Stop; }
}

extend class WOSF_Game
{
	const CLOSE = 16.0; const DOTS = 6.0;
	Array<WOSF_Round> air, idle;      // in flight, and used up
	PlayerPawn taking;               // whose shot is being fired this moment (WOSF_Gun.A_Shoot)
	int pellets;
	WOSF_Gun from, gunWas;             // and out of which gun
	Actor slug;
	Vector3 gunAt; int gunTic; PlayerPawn gunOf; bool gunOk;
	transient TextureID tracer;
	const FOE_MOST = 128; int foeAir; // monsters' rounds in the air. Past this many a shot lands at once, as Doom's does

	const DK_GAP = 12.0; const DK_TIC = 256.0;      // DakkaDoom's: between two dots; its trail's pace
	const DK_HEAVY = 20;      // from this much damage on a shot is a heavy one, with the red trail: Set(red_from=)
	// a particle's picture is drawn with its empty border, 5 dots of 7, and 2 * size * 2.5 / 7 / sqrt(1.2) wide: this size is the sprite at scale 1
	const DK_FULL = 10.7353;
	Array<WOSF_Trail> trails;
	PlayerPawn firing; bool heavy;   // whose gun goes off this moment, True Bullets or not, and whether it is a heavy one (WOSF_Gun.A_Shoot)
	transient TextureID dkDot, dkBig;

	bool Dakka(PlayerPawn p)
	{
		if (WOSF_At.Opt(p, "bullet_look", 0) != 0) return false;
		if (!dkDot.IsValid()) { dkDot = TexMan.CheckForTexture("RBDKA0", TexMan.Type_Sprite); dkBig = TexMan.CheckForTexture("RBDKE0", TexMan.Type_Sprite); }
		return dkDot.IsValid() && dkBig.IsValid();           // (a pack from before it has no pictures: the glow)
	}
	// where the drawn barrel ends, for the shot of this moment; false when there is a wall between it and the hand
	bool BoreAt(PlayerPawn p, Vector3 eye)
	{
		if (gunTic != level.maptime || gunOf != p || gunWas != from)
		{
			let g = from ? from : WOSF_Gun(p.player.ReadyWeapon); gunWas = from;
			gunTic = level.maptime; gunOf = p; gunOk = false;
			if (g)
			{
				gunAt = WOSF_At.At(p, g.side, g.BoreLine());
				Vector3 q = gunAt - eye;
				FLineTraceData m;                            // not through a wall
				gunOk = q.Length() < 1 || !p.LineTrace(VectorAngle(q.x, q.y), q.Length(), -asin(clamp(q.z / q.Length(), -1, 1)), TRF_ABSPOSITION | TRF_THRUACTORS, eye.z, eye.x, eye.y, m) || m.HitType == TRACE_HitNone;
			}
		}
		return gunOk;
	}
	// `far` units of trail from here. Dakka sets the row of dots in by half of what is left over
	WOSF_Trail NewTrail(Vector3 at, Vector3 dir, double far, bool big)
	{
		let t = new("WOSF_Trail");
		t.at = at; t.dir = dir; t.left = far; t.next = t.run = (max(0, far) % DK_GAP) * 0.5; t.big = big;
		return t;
	}
	// a stretch of it, `step` long, laid at `pace` units a tic. A dot starts at scale and alpha 0.4 + a * 0.1, a being how far along its tic's stretch it lies (the first stretch
	// at scale 0.5), and loses 0.1 of both a tic. A heavy one is the red picture, twice as big
	void LayDots(WOSF_Trail t, double step, double pace)
	{
		FSpawnParticleParams q;
		q.color1 = 0xFFFFFFFF; q.texture = t.big ? dkBig : dkDot; q.style = STYLE_Add; q.flags = SPF_FULLBRIGHT; q.lifetime = 5;
		q.vel = (0, 0, 0); q.accel = (0, 0, 0); q.fadestep = 0.1; q.sizestep = (t.big ? -0.2 : -0.1) * DK_FULL;
		double len = min(step, t.left);
		for (; t.next < len; t.next += DK_GAP)
		{
			q.pos = level.Vec3Offset(t.at, t.dir * t.next);
			q.startalpha = 0.4 + (t.run % pace) / pace * 0.1;
			q.size = (t.big ? 2 : 1) * (t.run < pace ? 0.5 : q.startalpha) * DK_FULL;
			level.SpawnParticle(q);
			t.run += DK_GAP;
		}
		t.at = level.Vec3Offset(t.at, t.dir * step); t.left -= step; t.next -= step;
	}
	void TrailsOn()
	{
		int keep = 0;
		for (int i = 0; i < trails.Size(); i++) { let t = trails[i]; LayDots(t, DK_TIC, DK_TIC); if (t.left > 0) trails[keep++] = t; }
		trails.Resize(keep);
	}
	static double Tenths(int low, int high) { return random[F2DK](low, high) / 10.0; }
	// (A_SpawnItemEx: x forward along the angle, y to its side)
	static void DakkaThrow(class<Actor> what, Vector3 at, double up, double x, double y, double z, double ang)
	{
		let s = Actor.Spawn(what, at + (0, 0, up));
		if (s) { s.angle = ang; s.vel = (x * cos(ang) + y * sin(ang), x * sin(ang) - y * cos(ang), z); }
	}
	// DakkaPuff: onward along the shot off a floor or a ceiling, back off a wall. `own` is the shot's puff: one hit, one puff, so its picture makes way. It lives on, with its sound and its script
	void DakkaHit(Vector3 at, double ang, Actor own)
	{
		if (own) own.A_SetRenderStyle(own.alpha, STYLE_None);
		let p = Actor.Spawn("WOSF_DakkaPuff", at);
		if (!p) return;
		class<Actor> one = "WOSF_DakkaSpark", two = "WOSF_DakkaSpark2";
		p.angle = ang + 180;
		if (p.pos.z - p.floorz < 8)
		{
			DakkaThrow(one, at, 0, Tenths(100, 160), Tenths(-50, 50), Tenths(25, 100), ang + random[F2DK](-30, 30));
			for (int i = 0; i < 3; i++) DakkaThrow(two, at, 0, Tenths(40, 140), Tenths(-30, 30), Tenths(5, 40), ang + random[F2DK](-15, 15));
		}
		else if (p.ceilingz - p.pos.z < 8)
		{
			DakkaThrow(one, at, -4, Tenths(100, 320), Tenths(-50, 50), -Tenths(15, 120), ang + random[F2DK](-30, 30));
			for (int i = 0; i < 3; i++) DakkaThrow(two, at, -4, Tenths(40, 240), Tenths(-30, 30), -Tenths(5, 80), ang + random[F2DK](-15, 15));
		}
		else
		{
			DakkaThrow(one, at, -4, Tenths(30, 80), Tenths(-30, 30), -Tenths(-60, 60), ang + 180 + random[F2DK](-30, 30));
			for (int i = 0; i < 3; i++) DakkaThrow(two, at, -4, Tenths(20, 60), Tenths(-20, 20), -Tenths(-40, 40), ang + 180 + random[F2DK](-15, 15));
		}
	}
	// an instant shot of one of these guns has landed (fx.zs, WorldHitscanFired): only its look
	void DakkaShot(WorldEvent e)
	{
		let p = firing;
		if (!p || e.Thing != p || (e.AttackLineFlags & LAF_ISMELEEATTACK) || !Dakka(p)) return;
		DakkaLay(p, e.AttackPos, e.DamagePosition, e.Inflictor);
	}
	void DakkaLay(PlayerPawn p, Vector3 eye, Vector3 end, Actor own)
	{
		Vector3 a = BoreAt(p, eye) ? gunAt : eye, d = level.Vec3Diff(a, end);
		double far = d.Length();
		if (far < 1) return;
		d /= far;
		trails.Push(NewTrail(a, d, far, heavy));
		DakkaHit(end, VectorAngle(d.x, d.y), own);
	}

	// where the engine starts this shot of the player's, and which way it goes
	Vector3, double, double Aimed(PlayerPawn p, WorldEvent e)
	{
		bool left = from && from.side;
		Vector3 eye = p.OverrideAttackPosDir ? (left ? p.OffhandPos : p.AttackPos) : p.pos + (0, 0, p.height * 0.5 - p.floorclip + p.AttackZOffset * p.player.crouchFactor);
		double ang = e.AttackAngle, pit = e.AttackPitch;
		if (p.OverrideAttackPosDir) { Vector3 w = left ? p.OffhandDir(p, ang, pit) : p.AttackDir(p, ang, pit); ang = w.x; pit = w.y; }
		return eye, ang, pit;
	}
	// an instant shot into the sky: the engine tells nobody of it, and DakkaDoom's puff is there all the same (+ALWAYSPUFF +SKYEXPLODE), with its sparks and its trail
	void DakkaSky(WorldEvent e)
	{
		let p = firing;
		if (!e.AttackPuffType || (e.AttackLineFlags & LAF_ISMELEEATTACK) || GetDefaultByType(e.AttackPuffType).bALWAYSPUFF || TheirsFly() || !Dakka(p)) return;
		Vector3 eye; double ang, pit; [eye, ang, pit] = Aimed(p, e);
		FLineTraceData t;
		if (p.LineTrace(ang, e.AttackDistance, pit, TRF_ABSPOSITION | TRF_NOSKY, eye.z, eye.x, eye.y, t) && t.HitType != TRACE_HitNone) return;      // it hits something: WorldHitscanFired comes
		double far = e.AttackDistance;
		if (p.LineTrace(ang, far, pit, TRF_ABSPOSITION, eye.z, eye.x, eye.y, t) && t.HitType != TRACE_HitNone) far = t.Distance;
		DakkaLay(p, eye, level.Vec3Offset(eye, Line(ang, pit) * max(1, far - 4)), null);
	}

	override bool WorldHitscanPreFired(WorldEvent e)
	{
		if (e.Thing && !e.Thing.player) return FoeShot(e);
		if (firing && !taking && e.Thing == firing) DakkaSky(e);
		if (!taking || e.Thing != taking || !e.AttackPuffType) return false;
		if (TheirsFly() && !(doGun && doGun.DoesAny(doKind))) return false;            // RSQ Ballistics does it (shots.zs)
		let p = taking;
		Vector3 eye; double ang, pit; [eye, ang, pit] = Aimed(p, e);
		// where the shot goes, and where the barrel is: the round leaves the barrel for that very place
		FLineTraceData t;
		p.LineTrace(ang, e.AttackDistance, pit, TRF_ABSPOSITION, eye.z, eye.x, eye.y, t);
		Vector3 d = Line(ang, pit), end = eye + d * t.Distance;
		BoreAt(p, eye);
		Vector3 go = end - gunAt;
		bool barrel = gunOk && go.Length() > CLOSE && (go dot d) > 0;
		let r = Fresh();
		r.at = barrel ? gunAt : eye;
		if (barrel) { d = go.Unit(); ang = VectorAngle(d.x, d.y); pit = -asin(clamp(d.z, -1, 1)); }
		r.dir = d; r.ang = ang; r.pit = pit; r.left = e.AttackDistance; r.gone = 0; r.lit = 0;
		r.dmg = e.Damage; r.kind = e.DamageType; r.puff = e.AttackPuffType; r.from = p;
		r.flags = e.AttackLineFlags & ~(LAF_ABSOFFSET | LAF_OVERRIDEZ | LAF_ISOFFHAND);
		r.shotBy = doGun; r.shotAs = doKind;
		r.dakka = Dakka(p);
		if (r.dakka) r.trail = NewTrail(r.at, d, (end - r.at).Length() - (t.HitType == TRACE_HitActor ? 10 : 4), heavy);      // to where the puff will be
		r.tail = pellets > 1 ? 1 : 3;     // each is one more thing to draw, for each eye (the RSQ engine survey, 25_QUEST_COST)
		air.Push(r);
		return true;
	}
	WOSF_Round Fresh()
	{
		WOSF_Round r;
		if (idle.Size()) { r = idle[idle.Size() - 1]; idle.Pop(); } else r = new("WOSF_Round");
		r.foe = false; r.shotBy = null; r.shotAs = 0; r.dakka = false; r.trail = null;
		return r;
	}
	// a monster is about to shoot: true, and it is a round that flies
	bool FoeShot(WorldEvent e)
	{
		let m = e.Thing;
		if (WOSF_ShieldKind.Stops(e)) return true;                 // into somebody's shield (others.zs)
		if (WOSF_At.F("wosf_foe_bullets", 0) == 0 || !m.bIsMonster || foeAir >= FOE_MOST) return false;
		if (!e.AttackPuffType || e.Damage <= 0 || e.AttackDistance <= 128) return false;       // a bite, or only a look along the barrel
		// a shot from a set place is one of these landing, ours or another mod's: let it through
		if (e.AttackLineFlags & (LAF_ISMELEEATTACK | LAF_NOINTERACT | LAF_ABSPOSITION | LAF_ABSOFFSET)) return false;
		if (OthersFly()) return false;
		double ang = e.AttackAngle, pit = e.AttackPitch;         // the monster's own scatter is in these already
		// where the engine would have started it (P_LineAttack)
		Vector3 at = m.pos;
		at.z += (e.AttackLineFlags & LAF_OVERRIDEZ) ? e.AttackZ : m.height * 0.5 - m.floorclip + 8 + e.AttackZ;
		at.xy += (cos(ang), sin(ang)) * e.AttackOffsetForward + (sin(ang), -cos(ang)) * e.AttackOffsetSide;
		let r = Fresh();
		r.at = at; r.dir = Line(ang, pit); r.ang = ang; r.pit = pit; r.left = e.AttackDistance; r.gone = 0; r.lit = 0;
		r.dmg = e.Damage; r.kind = e.DamageType; r.puff = e.AttackPuffType; r.from = m; r.foe = true;
		r.flags = e.AttackLineFlags & ~LAF_OVERRIDEZ;
		r.tail = foeAir < 24 ? 3 : 1;
		foeAir++;
		air.Push(r);
		return true;
	}
	// one home for it: a mod of the RSQ series that already flies monsters' shots goes on doing it, and ours stands down
	bool OthersFly()
	{
		Name a = 'RSQGO_Manager', b = 'RSQBL_Handler', c = 'RSQSM_Shots';
		class<Object> opt = a, bal = b, slow = c;
		if (opt && WOSF_At.F('rsqgo_rounds_hitscans', 0) != 0) return true;
		bool slows = slow && WOSF_At.F('rsqsm_rounds', 0) != 0;
		if (slows)                                               // RSQ SlowMo does it only while the world is slowed
		{
			let s = ServiceIterator.Find("RSQSM_Service").Next();
			return s && s.GetInt("scale") < 1000;
		}
		return bal && WOSF_At.F('rsqbl_on', 0) != 0 && WOSF_At.F('rsqbl_rounds', 0) != 0;      // (RSQ Ballistics leaves it to SlowMo when that is there)
	}
	static Vector3 Line(double ang, double pit) { double c = cos(pit); return (c * cos(ang), c * sin(ang), -sin(pit)); }

	// every round, a tic on
	void Fly()
	{
		if (trails.Size()) TrailsOn();
		if (!air.Size()) return;
		double mine = clamp(WOSF_At.F("wosf_bullet_speed", 80), 20, 900), theirs = clamp(WOSF_At.F("wosf_foe_speed", 80), 20, 900);
		int keep = 0, n = air.Size();
		for (int i = 0; i < n; i++)
		{
			let r = air[i];
			if (r.foe && level.isFrozen()) { air[keep++] = r; continue; }
			double go = r.foe ? theirs : mine;
			bool done = !r.from || r.left <= 0;
			if (!done)
			{
				double step = min(go, r.left);
				FLineTraceData t;
				r.from.LineTrace(r.ang, step, r.pit, TRF_ABSPOSITION, r.at.z, r.at.x, r.at.y, t);
				if (r.dakka && r.trail) LayDots(r.trail, t.HitType != TRACE_HitNone ? min(step, t.Distance) : step, go);
				if (t.HitType != TRACE_HitNone) { Land(r, t.Distance); done = true; }
				else
				{
					if (r.lit <= 0 && !r.dakka) Glow(r, go);
					r.at += r.dir * step; r.left -= step; r.gone += step; r.lit -= step;
				}
			}
			if (done) { if (r.foe) foeAir--; r.from = null; idle.Push(r); }
			else air[keep++] = r;
		}
		for (int i = n; i < air.Size(); i++) air[keep++] = air[i];      // shot while these were landing
		air.Resize(keep);
	}
	void Land(WOSF_Round r, double far)
	{
		if (r.foe)
		{
			// the monster's own shot, from a little way back along the line: far enough that a shield or a fist sees it come, not so far
			// that it hits who crossed behind it. A monster cannot hit itself, and one that died since still gets its shot in
			double b = min(r.gone, 64);
			Vector3 s = r.at - r.dir * b;
			r.from.LineAttack(r.ang, r.left + b, r.pit, r.dmg, r.kind, r.puff, r.flags | LAF_ABSPOSITION, null, s.z, s.x, s.y);
			return;
		}
		if (!slug)
		{
			class<Actor> c = "WOSF_Slug";
			slug = Actor.Spawn(c, r.at);
			if (!slug) return;
		}
		double back = max(-r.gone, far - CLOSE);             // the way behind it was clear
		Vector3 a = r.at + r.dir * back;
		// RSQ Ballistics knows a shot by who fires it: its own kind of shooter leaves holes, dust and rubble
		Actor by = slug;
		Name other = 'RSQBL_Shooter';
		class<Actor> k = other;
		if (k) { let s = Actor.Spawn(k, a); if (s) by = s; }
		by.SetOrigin(a, false);
		by.target = r.from; by.angle = r.ang; by.pitch = r.pit;
		bool was = r.from.bShootable, flies = by.bMissile;
		by.bMissile = true;                                  // or it could not set off a switch that is shot at
		Doing(r.shotBy, r.shotAs); Credit(r.shotBy);
		r.from.bShootable = false;                           // nobody shoots himself in the foot
		FTranslatedLineTarget met;
		let own = by.LineAttack(r.ang, max(CLOSE, r.left - back), r.pit, r.dmg, r.kind, r.puff, r.flags | LAF_ABSPOSITION | LAF_TARGETISSOURCE, met, a.z, a.x, a.y);
		if (r.dakka) DakkaHit(own ? own.pos : r.at + r.dir * (far - (met.linetarget ? 10 : 4)), r.ang, own);
		Paid(r.shotBy); Doing(null, 0);
		r.from.bShootable = was; by.bMissile = flies;
	}
	// the glow for as far as the way is clear now, made once. If what it was going to hit has moved, it is made again from there
	void Glow(WOSF_Round r, double go)
	{
		FLineTraceData t;
		r.from.LineTrace(r.ang, r.left, r.pit, TRF_ABSPOSITION, r.at.z, r.at.x, r.at.y, t);
		r.lit = max(1, t.HitType == TRACE_HitNone ? r.left : t.Distance);
		if (!tracer.IsValid()) tracer = TexMan.CheckForTexture("graphics/wosf/tracer.png", TexMan.Type_Any);
		FSpawnParticleParams q;
		q.color1 = 0xFFFFFFFF; q.texture = tracer; q.style = STYLE_Add; q.flags = SPF_FULLBRIGHT;
		q.sizestep = 0; q.vel = r.dir * go; q.accel = (0, 0, 0); q.fadestep = 0;
		for (int i = 0; i < r.tail; i++)                     // the last one is its head
		{
			double on = i * DOTS;
			if (on >= r.lit) break;
			double k = double(i + 1) / r.tail;
			q.pos = r.at + r.dir * on;
			q.lifetime = int(ceil((r.lit - on) / go)) + 1;
			q.size = r.tail > 1 ? 2.4 + 3.6 * k : 5.5; q.startalpha = 0.25 + 0.65 * k;
			level.SpawnParticle(q);
		}
	}
}
