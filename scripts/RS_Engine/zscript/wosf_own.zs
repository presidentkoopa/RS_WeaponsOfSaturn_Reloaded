// A GUN THAT BRINGS ITS OWN: firing, ammunition pair and keys of the mod it stands in. All of it is off till a gun's class says otherwise, in a script of the set (Set(adds=)):
//
//     extend class WOSF_Something
//     {
//         override int OwnShot(PlayerPawn p, int step, Vector3 bore, Vector3 way)
//         {
//             if (step < 0) { p.A_StopSound(CHAN_7); return 0; }                                    // let go, dry or put away
//             if (step == 0) p.A_StartSound("PULSELOOP", CHAN_7, CHANF_LOOPING);
//             if (step < 2 && Left() + (step == 0) > 0) { Throws("HeavyTracer", random(-1, 1), random(-1, -2)); return 1; }
//             return 0;
//         }
//     }
//
// The kit goes on doing hands, magazine, bolt, looks and light. It asks for the first time when it has decided that the trigger counts (loaded, not reloading, not pointed at the floor), and once more every tic till the gun is
// ready again. (Eradication's pulse rifle: two tracers in three tics, a round each, and one sound that goes on. The player, 2026-12-26: "If it had its weapon code based on its parent mod it would fire just fine")
extend class WOSF_Gun
{
	bool ownOn, ownLoud; int ownStep, ownKeys;                  // ownLoud: the kit's own bang comes as well
	Array<String> ownWhat; Array<double> ownAside, ownUp; Array<int> ownHurt;
	int pairWas; bool pairGun;                                   // what this gun last said is loaded; false: it has said nothing since it came into the hand
	Name pairKind;                                               // the parent's loaded rounds are a thing in the player's pockets ("PulseLoaded"): it says what is in the gun, for the parent's own display and scripts

	// step 0: the shot. 1, 2, ...: the tics after it, while the gun is not ready again. -1: it is over. bore: where the barrel ends, way: where it points, both in the map.
	// Gives back how many rounds that tic took. Less than 0 at step 0: it has no firing of its own, the kit shoots
	virtual int OwnShot(PlayerPawn p, int step, Vector3 bore, Vector3 way) { return -1; }
	// one of the parent's keys has gone down: BT_ZOOM, BT_USER1 to BT_USER4. (BT_USER3 is the kit's Dual)
	virtual void OwnKey(PlayerPawn p, int key) { }

	// what the parent says is loaded as this gun becomes his: a class that begins with 95 in the rifle lost them, the gun filled itself from the pocket and wrote its own number over them (the Aliens lane, 2026-12-26).
	// Not while he has another gun of that kind: those rounds are in that one
	int LoadedThere(Actor o)
	{
		class<Inventory> c = pairKind; if (!c || !o || side) return 0;
		for (let q = o.Inv; q; q = q.Inv) { let g = WOSF_Gun(q); if (g && g != self && g.pairKind == pairKind) return 0; }
		return o.CountInv(c);
	}
	int Left() { return Endless() ? 999 : Direct() ? Spare() : rounds + (works != BREAKS && chamber); }
	// from the bore, along it: a missile of the parent's, or a bullet if there is no such thing. Degrees off to the right and down, as A_FireProjectile counts them; hurt: a bullet's damage
	void Throws(String what, double aside = 0, double up = 0, int hurt = 0) { ownWhat.Push(what); ownAside.Push(aside); ownUp.Push(up); ownHurt.Push(hurt); }

	int OwnAsk(PlayerPawn p, int step)
	{
		ownWhat.Clear(); ownAside.Clear(); ownUp.Clear(); ownHurt.Clear();
		return OwnShot(p, step, WOSF_At.At(p, side, Nose()), WOSF_At.Way(p, side, (1, 0, 0)));
	}
	// rounds beyond the one the kit has taken for the shot itself
	void OwnTook(PlayerPawn p, int n)
	{
		if (n <= 0 || Endless()) return;
		if (Direct()) { Take(n); return; }
		int a = min(n, rounds); rounds -= a;
		if (a < n && works != BREAKS && chamber) { chamber = false; if (hasRack) locked = true; else if (cellKind != 'None') SpentCell(p); }
	}
	void OwnAway() { pairGun = false; }
	void OwnOver(PlayerPawn p) { if (!ownOn) return; ownOn = false; ownStep = 0; OwnAsk(p, -1); }
	// what it asked to be thrown, as the kit throws its own
	action void A_OwnThrow()
	{
		let w = invoker; let p = PlayerPawn(self); double up = w.Rise(), aside = 0;
		[aside, up] = w.ShotOff(up);
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (air) { air.taking = WOSF_At.Opt(p, "bullets", 0) ? p : null; air.pellets = w.ownWhat.Size(); air.from = w; air.firing = p; }      // its bullets fly too, when his do
		for (int i = 0; i < w.ownWhat.Size(); i++)
		{
			class<Actor> k = w.ownWhat[i];
			if (k)
			{
				Actor a, b; [a, b] = A_FireProjectile(k, aside + w.ownAside[i], false, 0, 0, FPF_AIMATANGLE | FPF_NOAUTOAIM, up + w.ownUp[i]);
				if (air && b) { air.Note(b, w, 0); air.Claim(b, w); }
			}
			else
			{
				if (air) air.heavy = w.ownHurt[i] >= WOSF_Game.DK_HEAVY;
				A_FireBullets(aside + w.ownAside[i], up + w.ownUp[i], -1, max(1, w.ownHurt[i]), w.puffKind, FBF_NORANDOM | FBF_EXPLICITANGLE | FBF_NORANDOMPUFFZ);
			}
		}
		w.ownWhat.Clear(); if (air) { air.taking = null; air.firing = null; }
	}
	// ---- HOW IT SCATTERS, where that is not one number. All 0: as it was
	double wideTwo, highTwo;                                     // the gun's own with both hands on it: a second hand did nothing for a gun that scatters as its mod does
	double kWide[SHOTKINDS], kHigh[SHOTKINDS], pairWide, pairHigh;      // a second kind's own, and what this one does while another gun is in the other hand (thirteen pairs of Brutal Wolfenstein)
	// two at once, in a mod whose pairs scatter in a way of their own: that is so whatever Bullet Spread says, from the first shot on
	bool Paired(PlayerPawn p) { return pairWide > 0 && Other(p) != null; }
	double, double Scatters(PlayerPawn p, int kind)
	{
		// what is on the gun counts here as well: a sawn barrel or a choke said so on its row and did nothing for pellets (Brutal Wolfenstein's find, 2026-12-26)
		double by = fSpread;
		if (kind > 0) return kWide[kind - 1] * by, kHigh[kind - 1] * by;
		if (Paired(p)) return pairWide * by, pairHigh * by;
		if (wideTwo > 0 && (braced || cupped)) return wideTwo * by, highTwo * by;
		return wideDeg * by, highDeg * by;
	}
	// ---- WHAT COMES BESIDE THE PELLETS, out of the same shot and for the same round: the Drilling's ball. A missile's name, or none for a bullet
	int besideN, besideHurt; Name besideKind, besidePuff; double besideWide, besideReach;      // its own puff (and with it its damage type) and how far it goes: none and 0, as the pellets
	action void A_Beside(double aside, double up, class<Actor> puff)
	{
		class<Actor> its = invoker.besidePuff; if (its) puff = its;
		let w = invoker; let p = PlayerPawn(self); class<Actor> k = w.besideKind; let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (air) air.heavy = w.besideHurt * w.fHurt >= WOSF_Game.DK_HEAVY;      // (the red trail: bullets.zs)
		for (int i = 0; i < w.besideN; i++)
		{
			double turn = frandom(0, 360), far = w.besideWide * sqrt(frandom(0, 1)), x = aside + far * cos(turn), y = up + far * sin(turn);
			if (k) { Actor a, b; [a, b] = A_FireProjectile(k, x, false, 0, 0, FPF_AIMATANGLE | FPF_NOAUTOAIM, y); if (air && b) { air.Note(b, w, 0); air.Claim(b, w); } }
			else A_FireBullets(x, y, -1, max(1, int(w.besideHurt * w.fHurt + 0.5)), puff, FBF_NORANDOM | FBF_EXPLICITANGLE | FBF_NORANDOMPUFFZ, w.besideReach);
		}
	}
	// a spot on the floor where the gun points, for something so wide and so high, no further off than that; and the ring that shows it, green where it fits. What is put down (others.zs), and a thrown thing that alt fire puts down
	bool, Vector3 SpotFor(PlayerPawn p, double wide, double tall, double farOut)
	{
		Vector3 at, way; double cm;
		[at, way, cm] = Bore(p);
		double l = Clear(p, at, way, farOut, true);
		Vector3 q = at + way * max(0, l - wide - 2);
		let s = level.PointInSector(q.xy);
		q.z = s.floorplane.ZAtPoint(q.xy);
		bool fits = abs(q.z - p.floorz) < 64 && level.IsPointInLevel(q + (0, 0, 2)) && s.ceilingplane.ZAtPoint(q.xy) - q.z > tall && (q.xy - p.pos.xy).Length() > wide + p.radius + 4;
		if (fits)                                                   // nobody in the way
		{
			let it = BlockThingsIterator.CreateFromPos(q.x, q.y, q.z, tall, wide + 32, false);
			while (fits && it.Next()) { let a = it.thing; if (a && a != p && a.bSolid && (a.pos.xy - q.xy).Length() < a.radius + wide) fits = false; }
		}
		let air = WOSF_Game(EventHandler.Find("WOSF_Game"));
		if (air && p.player == players[consoleplayer])
		{
			Color c = fits ? 0x40FF70 : 0xFF3828; double r = level.maptime * 5;
			for (int i = 0; i < 28; i++) air.Speck(q + (cos(r + i * 360.0 / 28) * wide, sin(r + i * 360.0 / 28) * wide, 1.5), (0, 0, 0), 1, 1.6, c, 1);
			for (int i = 0; i < 4; i++) air.Speck(q + (cos(i * 90) * wide, sin(i * 90) * wide, tall * (level.maptime % 20) / 20.0), (0, 0, 0), 1, 1.6, c, 0.9);
		}
		return fits, q;
	}
	// every tic it is in a hand
	void OwnTick(PlayerPawn p)
	{
		if (!side)
		{
			int now = p.player.cmd.buttons & (BT_ZOOM | BT_USER1 | BT_USER2 | BT_USER3 | BT_USER4), news = now & ~ownKeys; ownKeys = now;
			for (int k = 0; news != 0 && k < 32; k++) if (news & (1 << k)) OwnKey(p, 1 << k);
			if (pairKind != 'None')
			{
				class<Inventory> c = pairKind; let it = c ? p.FindInventory(c) : null;
				if (c && !it) { p.GiveInventory(c, 1); it = p.FindInventory(c); }
				// the parent may change it as well (a script that takes rounds, or gives a full magazine): then the gun does as it says. Only a gun that nobody is loading
				if (it && pairGun && pairWas != it.Amount && !Direct() && magIn && phase == IDLE && !racking) { chamber = works != BREAKS && it.Amount > 0; rounds = clamp(it.Amount - (works != BREAKS && chamber), 0, clipSize); }
				if (it) it.Amount = clamp(Direct() ? 0 : rounds + (works != BREAKS && chamber), 0, it.MaxAmount);
				if (it) { pairWas = it.Amount; pairGun = true; }
			}
		}
	}
}
// A GUN THAT FEEDS ON WHAT IS NO AMMUNITION (Gun(counts='Flare')): a thing in his pockets, a CustomInventory. An ammunition of our own goes along with it, both ways: what the gun uses is taken from his pockets,
// and what the parent gives, takes or uses is what the gun has. was: what they both had the last time, and one; 0: they have not met yet, and then the pockets are right
class WOSF_Counts play
{
	static play int Same(Ammo a, Name what, int was)
	{
		class<Inventory> c = what; if (!c || !a || !a.owner) return was;
		let it = a.owner.FindInventory(c); int n = it ? it.Amount : 0;
		if (was > 0 && a.Amount < was - 1 && n > 0) { a.owner.TakeInventory(c, min(n, was - 1 - a.Amount)); it = a.owner.FindInventory(c); n = it ? it.Amount : 0; }
		a.Amount = n; return n + 1;
	}
}
