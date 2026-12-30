// THE LOOKS OF A GUN: RSQ FX Lab: Guns on the forge's own guns. Put into a set by forge2/looks.py, which also writes the picture side (kit/looks.fp).
// One meaning for a colour, his rule (2026-12-15): green, blue, purple and orange are a legendary's; glitching is low ammo; red is empty; cyan is a head
// shot; white is a level; pale ice is a life. States are steady, events are one beat over the top and then gone.
// The rules are RSQFXG_Handler's (fx/fxlab/guns/zscript/rsqfxg_handler.zs: Hand, MagStep, Rarity, Element, HeadShots, Lives, NetworkProcess), asked of the same
// services by name: RS_ScoreService, RSQGB_Service, RSLDP_Service. What differs: a gun here is many layers, so a layer is shown under a second sprite whose
// picture is one dot, and its translation says the look. Nothing of the gun is changed, and a gun in each hand can show another.
class WOSF_Looks : EventHandler
{
	const HANDS = 16;        // MAXPLAYERS * 2, a player's main hand and then his off hand
	enum EBeat { NONE, HEAD, SWEEP, LIFE }

	Weapon held[HANDS]; bool worn[HANDS];
	int beatOf[HANDS], since[HANDS], elemOf[HANDS], asked[HANDS], had[HANDS], lit[HANDS], fired[HANDS], livesOf[MAXPLAYERS];
	Array<Actor> hit; Array<int> hitBy, hitAt;
	Array<string> ldFor; Array<int> ldIs, ldAt;

	transient bool ready;
	double bandAt, bandWide;
	transient Array<int> own, other;
	transient Array<string> gunOf; transient Array<double> gunFrom, gunTo;      // where each gun begins and ends, cm from the hand
	transient Service score, bonsai, legends;
	transient CVar shaders;

	override void WorldLoaded(WorldEvent e)
	{
		ready = false;
		for (int i = 0; i < MAXPLAYERS; i++) livesOf[i] = -1;      // a new map or a load: read fresh, no beat
		hit.Clear(); hitBy.Clear(); hitAt.Clear();
	}
	static Service Ask(string n) { let it = ServiceIterator.Find(n); return it.Next(); }
	void Init()
	{
		if (ready) return;
		ready = true;
		score = Ask("RS_ScoreService"); bonsai = Ask("RSQGB_Service"); legends = Ask("RSLDP_Service");
		shaders = CVar.FindCVar("gl_customshader");
		own.Clear(); other.Clear();
		string all = "WF08 WFZ0 WF0A WFZ1 WF0G WFZ2 WF18 WFZ3 WF1C WFZ4 WF1G WFZ5 WF1R WFZ6 WF1T WFZ7 WF2A WFZ8 WF2C WFZ9 WF2G WFZA WF2J WFZB WF2M WFZC WF2T WFZD WF2Z WFZE WF3A WFZF WF3C WFZG WF3G WFZH WF3J WFZI WF3M WFZJ WF3T WFZK WF3Z WFZL WF48 WFZM WF4B WFZN WF4C WFZO WF4G WFZP WF4J WFZQ WF4M WFZR WF4T WFZS WF58 WFZT WF5A WFZU WF5B WFZV WF5C WFZW WF5G WFY2 WF5I WFY3 WF5J WFY6 WF5M WFY9 WF5T WFYB WF68 WFYC WF6C WFYE WF6G WFYF WF6J WFYH WF6M WFYI WF6T WFYK WF78 WFYL WF7B WFYN WF7C WFYR WF7G WFYS WF7J WFYU WF7M WFYV WF7T WFYX WF88 WFYY WF8A WFX0 WF8G WFX1 WF8J WFX2 WF8M WFX3 WF8R WFX4 WF8T WFX5 WF98 WFX6 WF9G WFX7 WF9J WFX8 WF9M WFX9 WF9R WFXA WF9T WFXB WFA8 WFXC WFAG WFXE WFAJ WFXI WFAM WFXJ WFAT WFXK WFH1 WFXL WFH2 WFXM WFH5 WFXN WFH8 WFXO WFHB WFXP WFHC WFXQ WFHE WFXR WFHH WFXS WFHK WFXT WFI0 WFXU WFI2 WFXV WFI5 WFXW WFI8 WFXX WFIA WFXY WFIB WFXZ WFIC WFW0 WFIE WFW5 WFIH WFW7 WFIK WFW8 WFIN WFWA WFIP WFWB WFIQ WFWD WFIT WFWH WFIW WFWJ WFIZ WFWK WFL8 WFWM WFLG WFWP WFLJ WFWS WFLM WFWU WFLT WFWV WFW2 WFWX WFW3 WFV3 WFW4 WFV4 WFW6 WFV5 WFW9 WFV6 WFWC WFV7 WFWF WFV8 WFWG WFV9 WFWI WFVA WFWL WFVB WFWN WFVC WFWO WFVD WFWQ WFVE WFWR WFVF WFWT WFVG WFWW WFVH WFWY WFVI WFWZ WFVJ WFY0 WFVK WFY1 WFVL WFY4 WFVM WFY5 WFVN WFY7 WFVO WFY8 WFVP WFYA WFVQ WFYD WFVR WFYG WFVS WFYJ WFVT WFYM WFVU WFYP WFVV WFYQ WFVW WFYT WFVX WFYW WFVY WFYZ WFVZ";
		Array<string> two; all.Split(two, " ", TOK_SKIPEMPTY);
		for (int i = 0; i + 1 < two.Size(); i += 2)
		{
			Name a = two[i], b = two[i + 1];
			int x = Actor.GetSpriteIndex(a), y = Actor.GetSpriteIndex(b);
			if (x > 0 && y > 0) { own.Push(x); other.Push(y); }
		}
		gunOf.Clear(); gunFrom.Clear(); gunTo.Clear();
		string spans = "WOSF_Beretta -6.6 16.9 WOSF_Coach -16.3 44.8 WOSF_Colt -6.9 17.7 WOSF_Knuckles -4.5 3.7 WOSF_Maschine -34.1 72.2 WOSF_Nova -8.3 66.5 WOSF_Riot -29.8 63.6 WOSF_Rotary -16.4 76.1 WOSF_SaturnV -31.9 65.3 WOSF_Saw -12.7 69.0 WOSF_Schmeisser -12.5 59.3 WOSF_Titan -17.4 70.3"; two.Clear(); spans.Split(two, " ", TOK_SKIPEMPTY);
		for (int i = 0; i + 2 < two.Size(); i += 3) { gunOf.Push(two[i]); gunFrom.Push(two[i + 1].ToDouble()); gunTo.Push(two[i + 2].ToDouble()); }
	}
	// on when the set's own switch is on, and FX Lab: Guns' as well when he has that loaded
	static bool On(PlayerInfo p, string mine, string lab)
	{
		let c = CVar.GetCVar("wosf_look_" .. mine, p);
		if (c && !c.GetBool()) return false;
		let a = CVar.FindCVar("rsqfxgx_on"), b = CVar.FindCVar("rsqfxgx_" .. lab);
		return (!a || a.GetBool()) && (!b || b.GetBool());
	}

	override void WorldTick()
	{
		Init();
		for (int i = 0; i < MAXPLAYERS; i++)
		{
			if (!playeringame[i] || !players[i].mo) continue;
			Hand(i, 0); Hand(i, 1);
		}
		HeadShots(); Lives();
	}
	void Beat(int h, int kind) { beatOf[h] = kind; since[h] = level.maptime; }

	void Hand(int pn, int off)
	{
		let p = players[pn]; int h = pn * 2 + off;
		Weapon w = off ? p.OffhandWeapon : p.ReadyWeapon;
		let g = WOSF_Gun(w);
		if (w != held[h])
		{
			if (worn[h]) Paint(p, off, 0);                         // the layer the next gun is drawn on is the same one
			held[h] = w; worn[h] = false; beatOf[h] = NONE; asked[h] = -999; fired[h] = -999;
			had[h] = g ? Loaded(g) : 0; lit[h] = g ? g.flash : 0;
			return;
		}
		if (!g) return;
		int n = Loaded(g);
		if (g.flash > lit[h] || (n < had[h] && g.magIn && g.phase == 0)) fired[h] = level.maptime;
		had[h] = n; lit[h] = g.flash;
		// (a switch turned off takes the look off the gun at once; and with the engine's Material Shaders off there is nothing that could draw one)
		TranslationID look = 0;
		if (!shaders || shaders.GetBool()) look = Wanted(p, pn, off, h, g);
		if (int(look) != 0 || worn[h]) Paint(p, off, look, g);
		worn[h] = int(look) != 0;
	}
	static int Loaded(WOSF_Gun g) { return g.Direct() ? g.Spare() : g.rounds + g.chamber; }

	// 0 nothing, or the translation's number
	TranslationID Wanted(PlayerInfo p, int pn, int off, int h, WOSF_Gun g)
	{
		static const double AT[] = { 0.92, 0.66, 0.40, 0.14 };       // muzzle to stock, two tics each
		int t = level.maptime - since[h];
		bandWide = 0;
		string c = g.GetClassName();
		if (c.Length() > 4 && c.Mid(c.Length() - 4) == "Twin") c = c.Left(c.Length() - 4);
		// a beat, over everything, then gone
		if (beatOf[h] == HEAD) { if (t < 5) return Say(t < 2 ? "F2L_H1" : "F2L_H2"); beatOf[h] = NONE; }
		else if (beatOf[h] == SWEEP) { int i = gunOf.Find(c); if (t < 8 && i < gunOf.Size()) { double a = gunFrom[i], z = gunTo[i]; bandAt = a + (z - a) * AT[t / 2]; bandWide = (z - a) * 0.14; return Stripe(bandAt, bandWide); } beatOf[h] = NONE; }
		else if (beatOf[h] == LIFE) { if (t < 7) return Say(t < 3 ? "F2L_L1" : "F2L_L2"); beatOf[h] = NONE; }
		// the magazine, over what stands
		int m = Step(g);
		if (m == 6 && On(p, "empty", "empty")) return Say("F2L_E");
		if (m >= 1 && m <= 5 && On(p, "ammo", "ammored")) return Say("F2L_A" .. m);
		// a legendary's colour, and Gun Bonsai's elements on top of it: fire and lightning as veins, acid and poison as a creeping coat
		int r = On(p, "legend", "gold") ? Rarity(g) : -1, e = On(p, "element", "elem") ? Element(p, off, h) : 0;
		if (r < 0 && !e) return 0;
		return Say(String.Format("F2L_S%d%d%d", r < 0 ? 0 : clamp(r, 0, 3) + 1, e & 3, (e >> 2) & 3));
	}
	static TranslationID Say(string n) { Name k = n; return Translate.GetID(k); }

	// the white band, x cm along a thing from its own middle. Its colour says where and how wide (forge2/looks.py makes 64 places by eight widths)
	static TranslationID Stripe(double x, double wide)
	{
		static const int BROAD[] = { 3, 5, 7, 10, 14, 19, 25, 32 };
		int k = 0; double w = wide * 255 / 160;
		while (k < 7 && BROAD[k] < w - 1) k++;
		return Say(String.Format("F2L_B%d_%d", k, clamp(int((x + 50) / 160 * 255 / 4 + 0.5), 0, 63)));
	}

	// 0 above two thirds of what it holds, 1 to 5 from there down to its last round, 6 empty (MagStep)
	static int Step(WOSF_Gun g)
	{
		if (!g.feed || g.clipSize <= 0) return 0;
		int most = g.clipSize, n = g.Direct() ? g.Endless() ? most : min(most, g.Spare()) : g.rounds + g.chamber;
		if (most == 1 && g.owner)                                  // one shot at a time: what is left for it is what there is to watch
		{
			let a = g.owner.FindInventory(g.feed);
			if (g.Endless() || !a) return n > 0 ? 0 : 6;
			most = max(1, a.MaxAmount / g.Unit()); n += g.Direct() ? g.Spare() - n : g.Spare();
		}
		if (n <= 0) return 6;
		double f = double(n) / most, from = 2.0 / 3;
		if (f > from || most == 1) return 0;
		return n == 1 ? 5 : clamp(int((from - f) / from * 5) + 1, 1, 5);
	}
	// the rarity of the legendary it holds, -1 for none. No effect in the answer, no legendary
	int Rarity(WOSF_Gun g)
	{
		if (!legends) return -1;
		string c = g.GetClassName(); int i = ldFor.Find(c);
		if (i < ldFor.Size() && level.maptime >= ldAt[i] && level.maptime - ldAt[i] < 35) return ldIs[i];
		int r = -1;
		Array<string> a; string s = legends.GetString("ld_legend", c, 0, 0, null);
		s.Split(a, "|");
		if (a.Size() >= 2 && a[1] != "") r = clamp(a[0].ToInt(), 0, 3);
		if (i < ldFor.Size()) { ldIs[i] = r; ldAt[i] = level.maptime; } else { ldFor.Push(c); ldIs.Push(r); ldAt.Push(level.maptime); }
		return r;
	}
	// Gun Bonsai's on this hand's gun: 1 fire, 2 lightning, 4 acid, 8 poison
	int Element(PlayerInfo p, int off, int h)
	{
		if (!bonsai) return 0;
		if (level.maptime >= asked[h] && level.maptime - asked[h] < 35) return elemOf[h];
		asked[h] = level.maptime; elemOf[h] = 0;
		static const Name CLS[] = { 'TFLV_Upgrade_IncendiaryShots', 'TFLV_Upgrade_ShockingInscription', 'TFLV_Upgrade_CorrosiveShots', 'TFLV_Upgrade_PoisonShots' };
		Array<string> ups; string s = bonsai.GetString("upgrades", "", off, 0, p.mo);
		s.Split(ups, "|");
		for (int i = 0; i < ups.Size(); i++)
		{
			Array<string> f; ups[i].Split(f, ":");
			if (f.Size() < 5 || f[4] != "1" || f[1].ToInt() < 1) continue;
			Name c = f[3];
			for (int k = 0; k < 4; k++) if (c == CLS[k]) elemOf[h] |= 1 << k;
		}
		return elemOf[h];
	}

	// every layer of that hand's gun under its other sprite, in the look's colour; 0 puts the gun back
	void Paint(PlayerInfo p, int off, TranslationID look, WOSF_Gun g = null)
	{
		for (let ps = p.psprites; ps; ps = ps.Next)
		{
			if (!ps.Caller || (ps.Caller == p.OffhandWeapon ? 1 : 0) != off) continue;
			// never the glass of a sight: a scope's is a camera's picture, and the engine films into the one without a colour only. Under a look it wore an empty copy: a black glass on a gun that was low (2026-12-25)
			let mine = WOSF_Gun(ps.Caller);
			if (mine && ps.ID == mine.L_LENS + mine.side * 30) { if (int(ps.Translation) != 0) ps.Translation = 0; continue; }
			int s = ps.Sprite, i;
			if (int(look) != 0)
			{
				i = own.Find(s);
				if (i < own.Size()) ps.Sprite = SpriteID(other[i]);
				else { i = other.Find(s); if (i >= other.Size()) { if (ps.ID == PSP_WEAPON || ps.ID == PSP_OFFHANDWEAPON) ps.Translation = 0; continue; } }
				int at = g && bandWide > 0 ? g.PlaceOf(ps.ID - g.side * 30) : -1;
				if (at >= 0) { Vector3 q = g.Place(at); ps.Translation = Stripe(bandAt - q.x, bandWide); } else ps.Translation = look;      // (a part is made about the place it goes on by)
			}
			else
			{
				i = other.Find(s);
				if (i < other.Size()) { ps.Sprite = SpriteID(own[i]); ps.Translation = 0; }
				else if (own.Find(s) < own.Size() || ps.ID == PSP_WEAPON || ps.ID == PSP_OFFHANDWEAPON) ps.Translation = 0;      // (a part is given its own sprite again every tic, so it is not under the other one here)
			}
		}
	}

	// ---- the beats
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!score || !e.Thing || !e.Thing.bIsMonster || !e.DamageSource || !e.DamageSource.player || hit.Size() >= 32) return;
		hit.Push(e.Thing); hitBy.Push(e.DamageSource.PlayerNumber()); hitAt.Push(level.maptime);
	}
	void HeadShots()                                           // Score says it a tic later. It is on the hand that fired last, within three tics
	{
		for (int i = hit.Size() - 1; i >= 0; i--)
		{
			if (hitAt[i] >= level.maptime) continue;
			int a = hitBy[i] * 2, b = a + 1, now = level.maptime;
			if (score && hit[i] && score.GetInt("headshot", "", 0, 0, hit[i]) == 1 && On(players[hitBy[i]], "head", "hspulse"))
			{
				bool x = now - fired[a] <= 3, y = now - fired[b] <= 3;
				if (x || y) Beat(y && (!x || fired[b] > fired[a]) ? b : a, HEAD);
			}
			hit.Delete(i); hitBy.Delete(i); hitAt.Delete(i);
		}
	}
	void Lives()
	{
		if (!score) return;
		for (int i = 0; i < MAXPLAYERS; i++)
		{
			if (!playeringame[i] || !players[i].mo) continue;
			int n = score.GetInt("lives", "", 0, 0, players[i].mo);
			if (n < 0) continue;
			if (livesOf[i] >= 0 && n > livesOf[i] && On(players[i], "life", "lifepulse")) { Beat(i * 2, LIFE); Beat(i * 2 + 1, LIFE); }
			livesOf[i] = n;
		}
	}
	override void NetworkProcess(ConsoleEvent e)
	{
		if (!(e.Name ~== "bonsai-level-up") || e.Player < 0 || !players[e.Player].mo || !On(players[e.Player], "level", "lvsweep")) return;
		Init();
		int hand = 0;
		if (e.Args[0] == 1 && bonsai)
		{
			int lv = e.Args[1], a = bonsai.GetInt("level", "", 0, 0, players[e.Player].mo), b = bonsai.GetInt("level", "", 1, 0, players[e.Player].mo);
			if (!(a == lv || a == lv - 1) && (b == lv || b == lv - 1)) hand = 1;
		}
		Beat(e.Player * 2 + hand, SWEEP);
	}
}
class WOSF_LookNames : Actor      // the engine only knows a sprite that some state names
{
	States
	{
	Spawn:
		WFZ0 A 0;
		WFZ1 A 0;
		WFZ2 A 0;
		WFZ3 A 0;
		WFZ4 A 0;
		WFZ5 A 0;
		WFZ6 A 0;
		WFZ7 A 0;
		WFZ8 A 0;
		WFZ9 A 0;
		WFZA A 0;
		WFZB A 0;
		WFZC A 0;
		WFZD A 0;
		WFZE A 0;
		WFZF A 0;
		WFZG A 0;
		WFZH A 0;
		WFZI A 0;
		WFZJ A 0;
		WFZK A 0;
		WFZL A 0;
		WFZM A 0;
		WFZN A 0;
		WFZO A 0;
		WFZP A 0;
		WFZQ A 0;
		WFZR A 0;
		WFZS A 0;
		WFZT A 0;
		WFZU A 0;
		WFZV A 0;
		WFZW A 0;
		WFY2 A 0;
		WFY3 A 0;
		WFY6 A 0;
		WFY9 A 0;
		WFYB A 0;
		WFYC A 0;
		WFYE A 0;
		WFYF A 0;
		WFYH A 0;
		WFYI A 0;
		WFYK A 0;
		WFYL A 0;
		WFYN A 0;
		WFYR A 0;
		WFYS A 0;
		WFYU A 0;
		WFYV A 0;
		WFYX A 0;
		WFYY A 0;
		WFX0 A 0;
		WFX1 A 0;
		WFX2 A 0;
		WFX3 A 0;
		WFX4 A 0;
		WFX5 A 0;
		WFX6 A 0;
		WFX7 A 0;
		WFX8 A 0;
		WFX9 A 0;
		WFXA A 0;
		WFXB A 0;
		WFXC A 0;
		WFXE A 0;
		WFXI A 0;
		WFXJ A 0;
		WFXK A 0;
		WFXL A 0;
		WFXM A 0;
		WFXN A 0;
		WFXO A 0;
		WFXP A 0;
		WFXQ A 0;
		WFXR A 0;
		WFXS A 0;
		WFXT A 0;
		WFXU A 0;
		WFXV A 0;
		WFXW A 0;
		WFXX A 0;
		WFXY A 0;
		WFXZ A 0;
		WFW0 A 0;
		WFW5 A 0;
		WFW7 A 0;
		WFW8 A 0;
		WFWA A 0;
		WFWB A 0;
		WFWD A 0;
		WFWH A 0;
		WFWJ A 0;
		WFWK A 0;
		WFWM A 0;
		WFWP A 0;
		WFWS A 0;
		WFWU A 0;
		WFWV A 0;
		WFWX A 0;
		WFV3 A 0;
		WFV4 A 0;
		WFV5 A 0;
		WFV6 A 0;
		WFV7 A 0;
		WFV8 A 0;
		WFV9 A 0;
		WFVA A 0;
		WFVB A 0;
		WFVC A 0;
		WFVD A 0;
		WFVE A 0;
		WFVF A 0;
		WFVG A 0;
		WFVH A 0;
		WFVI A 0;
		WFVJ A 0;
		WFVK A 0;
		WFVL A 0;
		WFVM A 0;
		WFVN A 0;
		WFVO A 0;
		WFVP A 0;
		WFVQ A 0;
		WFVR A 0;
		WFVS A 0;
		WFVT A 0;
		WFVU A 0;
		WFVV A 0;
		WFVW A 0;
		WFVX A 0;
		WFVY A 0;
		WFVZ A 0;
		Stop;
	}
}
