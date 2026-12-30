class WOSF_Bullets : Ammo
{
	Default { Tag ".45 Bullets"; Inventory.PickupMessage ".45 Bullets"; Inventory.Amount 10; Inventory.MaxAmount 60; Ammo.BackpackAmount 10; Ammo.BackpackMaxAmount 120; Inventory.Icon "WFV0A0"; }
	States { Spawn: WFV0 A -1; Stop; }
}
class WOSF_RifleAmmo : Ammo
{
	Default { Tag "Rifle Rounds"; Inventory.PickupMessage "Rifle Rounds"; Inventory.Amount 15; Inventory.MaxAmount 120; Ammo.BackpackAmount 15; Ammo.BackpackMaxAmount 240; Inventory.Icon "WFV1A0"; }
	States { Spawn: WFV1 A -1; Stop; }
}
class WOSF_Nato : Ammo
{
	Default { Tag "Belt"; Inventory.PickupMessage "Belt"; Inventory.Amount 80; Inventory.MaxAmount 600; Ammo.BackpackAmount 80; Ammo.BackpackMaxAmount 1200; Inventory.Icon "WFV2A0"; }
	States { Spawn: WFV2 A -1; Stop; }
}
class WOSF_AmmoGame : EventHandler
{
	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame || e.IsReopen) return;
		Beside('Clip', 'WOSF_Bullets', 0.250);
		Beside('ClipBox', 'WOSF_Bullets', 0.350);
		Beside('Clip', 'WOSF_RifleAmmo', 0.250);
		Beside('ClipBox', 'WOSF_RifleAmmo', 0.500);
		Beside('ClipBox', 'WOSF_Nato', 0.600);
		Beside('Clip', 'WOSF_Nato', 0.120);
	}
	void Beside(Name what, Name ours, double often)
	{
		class<Actor> w = what, o = ours;
		if (!w || !o) return;
		Array<Actor> there;
		let it = ThinkerIterator.Create(w);
		for (let a = Actor(it.Next()); a; a = Actor(it.Next())) there.Push(a);
		for (int i = 0; i < there.Size(); i++)
		{
			if (frandom[F2Ammo](0, 1) > often) continue;
			double g = frandom[F2Ammo](0, 360);
			Vector3 q = level.Vec3Offset(there[i].pos, (cos(g) * 26, sin(g) * 26, 0));
			if (!level.IsPointInLevel(q)) q = there[i].pos;
			let m = Actor.Spawn(o, q, NO_REPLACE);
			if (m && !m.TestMobjLocation()) m.SetOrigin(there[i].pos, false);
		}
	}
}
