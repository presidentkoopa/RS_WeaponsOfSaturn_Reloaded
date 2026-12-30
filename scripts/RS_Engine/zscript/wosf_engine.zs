// THIS SET AND RS ENGINE'S OWN BODY, JOINED. RS ENGINE ONLY, and only in a set that carries no avatar of its own (forge2/avatar/engine_only.py stamps it and puts it in). The body, its arms and hands, the holsters, the punches, the doors
// and the grab are the engine's. Its hands go where this set draws a hand (VRHANDS, VRWEAR). What is left to say is what each hand is busy with, and that is said here.

// WHAT A HAND OF THIS SET IS: 0 not a hand (a gun: the engine may shove and whip with it), 1 a fist that is a weapon, 2 an empty hand, -1 busy, or it cuts by itself
class WOSF_WhatHand play
{
	static int Kind(PlayerInfo p, int role)
	{
		let g = WOSF_Gun(role ? p.OffhandWeapon : p.ReadyWeapon);
		let bk = WOSF_BladeKind(g);
		if (bk && bk.throws && bk.Hidden()) return 2;             // thrown: that hand is empty, and can hit
		if (g && !g.bareFist && (g.fBlade > 0 || (role && (bk || g is "WOSF_SawKind" || g is "WOSF_ShieldKind")))) return -1;      // it cuts by itself: no shove on top of it (docs/MELEE.md)
		if (g) return g.bareFist && g.low <= 0 ? 1 : 0;
		let f = role ? WOSF_FreeHand(p.OffhandWeapon) : null;
		return !f ? 0 : AtWork(p, f) ? -1 : 2;
	}
	// near the gun it is the gun's: loading, racking, steadying. With a monster close the grip a reload needs went to him (24 December 2026)
	static bool AtWork(PlayerInfo p, WOSF_FreeHand f)
	{
		let m = WOSF_Gun(p.ReadyWeapon);
		if (m && !m.bareFist && (p.mo.AttackPos - p.mo.OffhandPos).Length() < 45.0 * WOSF_At.CmToMap(p.mo)) return true;
		return !f.up || (p.WeaponState & WF_TWOHANDSTABILIZED) || !(f.looks < 2 || f.looks >= WOSF_FreeHand.PALM);
	}
}

// Asked by name, by the engine's melee and by the body's gestures: GetInt("hand", "", 0, 0, <weapon>)
class WOSF_RSQAV_RSQ_BareHands : Service
{
	override int GetInt(String request, String stringArg, int intArg, double doubleArg, Object objectArg, Name nameArg)
	{
		let w = Weapon(objectArg);
		if (request != "hand" || !w || !w.owner || !w.owner.player || !(w is "WOSF_Gun" || w is "WOSF_FreeHand")) return 0;
		let p = w.owner.player;
		return w == p.ReadyWeapon ? WOSF_WhatHand.Kind(p, 0) : w == p.OffhandWeapon ? WOSF_WhatHand.Kind(p, 1) : 0;
	}
}

class WOSF_OnEngine : EventHandler
{
	const HITS = 2; const TAKES = 4;                            // (VRToolkit.SetByScriptHand)
	int said[MAXPLAYERS * 2]; bool begun;
	override void WorldTick()
	{
		for (int i = 0; i < MAXPLAYERS; i++)
		{
			if (!playeringame[i] || !players[i].mo) continue;
			let p = players[i];
			for (int h = 0; h < 2; h++)
			{
				int now = 0;
				let f = h ? WOSF_FreeHand(p.OffhandWeapon) : null;
				if (f) { if (WOSF_WhatHand.AtWork(p, f)) now = HITS | TAKES; }      // at work on a gun: it hits nothing and takes nothing else
				else if (WOSF_WhatHand.Kind(p, h) < 0) now = HITS;
				if (begun && now == said[i * 2 + h]) continue;      // (what was said on the last map the engine still knows, and this does not)
				said[i * 2 + h] = now;
				VRToolkit.SetByScriptHand(i, h, now);
			}
		}
		begun = true;
	}
	// A FIST'S IRON GETS BLOODY by the engine's punches as it did by RSQ Melee's
	override void WorldThingDamaged(WorldEvent e)
	{
		let who = e.DamageSource;
		if (!who || !who.player || who.player.mo != who || e.DamageType != 'Melee' || !e.Thing || e.Thing == who) return;
		let r = RAM_Rules.Get();
		int i = who.PlayerNumber();
		for (int h = 0; r && h < 2; h++)
		{
			let k = WOSF_FistKind(h ? who.player.OffhandWeapon : who.player.ReadyWeapon);
			if (k && r.swinging[i * 2 + h]) k.Bloody(e.Thing);
		}
	}
}

// What a gun in a holster is drawn by (MODELDEF.wosfengine, RAGFIT): its own model. Never in the world: the states only make the engine know the pictures' names
class WOSF_InHolster : Actor { States { Spawn: TNT1 A -1; Stop; Names: RQHH ABCDEFGHIJKLMNOPQRSTUVWXYZ 0; RQHI ABCDEFGHIJKLMNOPQRSTUVWXYZ 0; Stop; } }
class WOSF_Glow_RSL : WOSF_Glow { Default { +CLIENTSIDE } }
