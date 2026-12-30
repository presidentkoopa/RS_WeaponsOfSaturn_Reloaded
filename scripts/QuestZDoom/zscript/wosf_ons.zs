// Written by forge2/ons.py: what he wants on from the start, switched on once in a game that has the old OFF saved. After that they are the player's own.
class WOSF_Ons : EventHandler
{
	static void Once(String mark, String list)
	{
		let m = CVar.FindCVar(mark);
		if (!m || m.GetBool()) return;
		Array<String> all; list.Split(all, " ", TOK_SKIPEMPTY);
		for (int i = 0; i + 1 < all.Size(); i += 2) { let c = CVar.FindCVar(all[i]); if (c) c.SetInt(all[i + 1].ToInt()); }
		m.SetBool(true);
	}
	// HOW MUCH THE HANDS ARE SMOOTHED (tools/steady: a file beside the game that evens them out before it draws). It cannot see a setting, so the amount is left in the game's log, where nobody sees it, when a level
	// begins, when it changes and now and then. Without that file, or on a Quest, the rows do nothing.
	transient double told; transient int toldAt;
	void Smooth()
	{
		static const double MUCH[] = { 0, 2.5, 5, 8 };
		let a = CVar.FindCVar("wosf_steady"), b = CVar.FindCVar("wosf_steady_own");
		if (!a || !b) return;
		int k = a.GetInt(); double v = 5;
		if (k >= 0 && k <= 3) v = MUCH[k]; else v = clamp(b.GetFloat(), 0, 10);
		if (toldAt > 0 && v == told && level.maptime >= toldAt && level.maptime - toldAt < 350) return;
		told = v; toldAt = max(1, level.maptime);
		Console.PrintfEx(PRINT_LOG, "[steady] %.2f", v);
	}
	override void WorldTick()
	{
		if (level.maptime % 9 == 0) Smooth();
		if (level.maptime != 3 || multiplayer) return;           // (in a net game everybody keeps his own)
		Once("wosf_ons1", "wosf_depth 1 wosf_bullets 1 wosf_foe_bullets 1 wosf_switch 1");
		Once("rsqav_ons1", "rsqav_holster_rings 1 rsqtr_ammo_count 1 rsqtr_key_doors 1 rsqtr_watch_move 1 ssq_hitstop 1 ssq_perfect_slowmo 1");
		Once("wosf_orig1", "wosf_rate 0 wosf_spread 1");
		Once("wosf_calm1", "wosf_look_ammo 0 wosf_look_empty 1 wosf_look_head 0 wosf_look_level 0 wosf_look_life 0 wosf_look_legend 0 wosf_look_element 0");
	}
}
