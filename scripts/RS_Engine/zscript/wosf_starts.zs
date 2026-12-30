// Written by forge2/starts.py: what a new game begins with, chosen as it begins.
class WOSF_Begins1 : DoomPlayer { Default { Player.DisplayName "Just the Beretta"; } }
class WOSF_Begins2 : DoomPlayer { Default { Player.DisplayName "Pistol + Shotgun"; } }
class WOSF_Begins3 : DoomPlayer { Default { Player.DisplayName "Pistol + 1911"; } }
class WOSF_Begins4 : DoomPlayer { Default { Player.DisplayName "Shotgun + MP40"; } }
class WOSF_Begins5 : DoomPlayer { Default { Player.DisplayName "Every Gun"; } }
class WOSF_Starts : EventHandler
{
	int asked, tics;       // 0 not looked at yet, 2 done
	override void WorldLoaded(WorldEvent e) { if (e.IsSaveGame || e.IsReopen || level.totaltime > level.maptime + 35) asked = 2; }
	override void WorldTick()
	{
		if (asked == 2 || ++tics < 8) return;
		let t = CVar.FindCVar("wosf_begin_test");
		if (demoplayback || gamestate != GS_LEVEL || (t && t.GetInt() > 0)) { asked = 2; return; }
		asked = 2;
		for (int i = 0; i < MAXPLAYERS; i++) if (playeringame[i] && players[i].mo && players[i].mo.Health > 0) Give(players[i].mo, Which(players[i].mo));
	}
	// which start his player class is; another mod's class: the first
	int Which(PlayerPawn p)
	{
		String c = p.GetClassName(), own = "WOSF_Begins"; c = c.MakeLower(); own = own.MakeLower();
		if (c.Left(own.Length()) != own) return 1;
		String n = c.Mid(own.Length()); return max(1, n.ToInt());
	}
	void Give(PlayerPawn p, int n)
	{
		static const String GUNS[] = { "WOSF_Beretta", "WOSF_Beretta WOSF_Riot", "WOSF_Beretta WOSF_Colt", "WOSF_Riot WOSF_Schmeisser", "WOSF_Saw WOSF_Colt WOSF_Schmeisser WOSF_Riot WOSF_Coach WOSF_Maschine WOSF_Rotary WOSF_SaturnV WOSF_Nova WOSF_Titan WOSF_Beretta" }; static const String AMMO[] = { "", "Clip 60 Shell 8", "Clip 60 WOSF_Bullets 16", "Shell 8 Clip 60", "Clip 200 Shell 50 RocketAmmo 50 Cell 300 WOSF_Bullets 60 WOSF_RifleAmmo 120 WOSF_Nato 400" };
		if (n < 1 || n > GUNS.Size()) return;
		// the first is what he has already. With another mod's player class he has nothing of ours, and got no gun at all (Brutal Wolfenstein's lane): then it is given like the others
		if (n == 1) for (let q = p.Inv; q; q = q.Inv) { let own = WOSF_Gun(q); if (own && own.feed) return; }
		Array<String> g, a; String s = GUNS[n - 1]; s.Split(g, " ", TOK_SKIPEMPTY); s = AMMO[n - 1]; s.Split(a, " ", TOK_SKIPEMPTY);      // (a string of a list has to be in a variable first: the engine's compiler stops on it)
		class<Inventory> k; Weapon last;
		for (int i = 0; i < g.Size(); i++) { k = g[i]; if (!k) continue; if (!p.FindInventory(k)) p.GiveInventory(k, 1); last = Weapon(p.FindInventory(k)); }
		for (int i = 0; i + 1 < a.Size(); i += 2) { k = a[i]; int want = a[i + 1].ToInt(); if (k && p.CountInv(k) < want) p.GiveInventory(k, want - p.CountInv(k)); }
		// the set's own first gun is not in this one: it goes
		Array<String> f; s = GUNS[0]; s.Split(f, " ", TOK_SKIPEMPTY); k = f[0];
		if (last && g.Find(f[0]) >= g.Size() && k)
		{
			let w = Weapon(p.FindInventory(k));
			if (w)
			{
				if (p.player.ReadyWeapon == w) { p.player.ReadyWeapon = null; p.player.SetPsprite(PSP_WEAPON, null); }
				if (p.player.PendingWeapon == w) p.player.PendingWeapon = WP_NOCHANGE;
				if (p.player.OffhandWeapon != w) w.Destroy();
			}
		}
		if (last) { p.player.PendingWeapon = last; if (!p.player.ReadyWeapon) p.BringUpWeapon(); }
		WeaponSlots.SetupWeaponSlots(p);
	}
}
