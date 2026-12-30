// THE ATTACHMENTS THEMSELVES, and how a gun of any pack made by Forge 2 finds out about them: it asks every ForgePartsService that is loaded for
// a class by name, and gets one line back. This file needs no gun, so a pack of nothing but attachments is made of it alone.
//     place=1;size=1;look=XXY0;tag=Red Dot;sight=0 0 2.6;...            (what may be in it: forge2/mounts.py)
class WOSF_Part : Inventory abstract
{
	Default { Inventory.MaxAmount 10; Inventory.PickupSound "wosf/parts/on"; +INVENTORY.KEEPDEPLETED +INVENTORY.UNTOSSABLE Radius 12; Height 12; }
	States { Nothing: TNT1 A 1; Stop; }
}
class WOSF_ForgePartsService : Service
{
	override String GetString(String request, String stringArg, int intArg, double doubleArg, Object objectArg, Name nameArg)
	{
		if (request != "about") return "";
		if (nameArg == 'WOSF_KnucklesFront') return "place=8;size=1;most=3;look=WFY0;tag=Knuckles Thorn;only=,wosf_Knuckles,";
		if (nameArg == 'WOSF_KnucklesFrontHammer') return "place=8;size=1;most=3;look=WFY1;tag=Knuckles Butcher's Hammer;hurt=1.15;only=,wosf_Knuckles,";
		if (nameArg == 'WOSF_SawBarrel') return "place=7;size=2;most=3;look=WFY4;tag=Saw Bar;only=,wosf_Saw,";
		if (nameArg == 'WOSF_SawBarrelHoles') return "place=7;size=2;most=3;look=WFY5;tag=Saw Holed Bar;hurt=1.05;only=,wosf_Saw,";
		if (nameArg == 'WOSF_SawFront') return "place=8;size=2;most=3;look=WFY7;tag=Saw Handle;only=,wosf_Saw,";
		if (nameArg == 'WOSF_SawFrontGuard') return "place=8;size=2;most=3;look=WFY8;tag=Saw Guarded Handle;kick=0.85;only=,wosf_Saw,";
		if (nameArg == 'WOSF_SawStock') return "place=4;size=2;most=3;look=WFYA;tag=Saw Exhaust;only=,wosf_Saw,";
		if (nameArg == 'WOSF_BerettaBarrel') return "place=7;size=9;most=3;look=WFYD;tag=Beretta Barrel;joint=thread;real=1;reach=1.556 0.000 0.000";
		if (nameArg == 'WOSF_BerettaFront') return "place=8;size=1;most=3;look=WFYG;tag=Beretta Rail;only=,wosf_Beretta,";
		if (nameArg == 'WOSF_BerettaStock') return "place=4;size=1;most=3;look=WFYJ;tag=Beretta Heel;only=,wosf_Beretta,";
		if (nameArg == 'WOSF_BerettaSight') return "place=1;size=9;most=3;look=WFYM;tag=Beretta Sight;sight=0.000 0.000 0.560;joint=slide;real=1";
		if (nameArg == 'WOSF_BerettaSightDot') return "place=1;size=9;most=3;look=WFYO;tag=Beretta Red Dot;spread=0.86;sight=1.000 0.000 1.220;joint=slide;real=1;lens=1";
		if (nameArg == 'WOSF_BerettaMagLong') return "place=5;size=1;most=3;look=WFYP;tag=Beretta Long Magazine;more=6;only=,wosf_Beretta,";
		if (nameArg == 'WOSF_ColtBarrel') return "place=7;size=9;most=3;look=WFYQ;tag=1911 Barrel;joint=thread;real=1;reach=0.752 0.000 0.000";
		if (nameArg == 'WOSF_ColtFront') return "place=8;size=1;most=3;look=WFYT;tag=1911 Rail;only=,wosf_Colt,";
		if (nameArg == 'WOSF_ColtStock') return "place=4;size=1;most=3;look=WFYW;tag=1911 Heel;only=,wosf_Colt,";
		if (nameArg == 'WOSF_ColtSight') return "place=1;size=9;most=3;look=WFYZ;tag=1911 Sight;sight=0.000 0.000 0.530;joint=slide;real=1";
		if (nameArg == 'WOSF_ColtSightDot') return "place=1;size=9;most=3;look=WFW1;tag=1911 Red Dot;spread=0.86;sight=1.000 0.000 1.220;joint=slide;real=1;lens=1";
		if (nameArg == 'WOSF_ColtMagLong') return "place=5;size=1;most=3;look=WFW2;tag=1911 Long Magazine;more=3;only=,wosf_Colt,";
		if (nameArg == 'WOSF_SchmeisserBarrel') return "place=7;size=2;most=3;look=WFW3;tag=MP40 Barrel;only=,wosf_Schmeisser,";
		if (nameArg == 'WOSF_SchmeisserBarrelShort') return "place=7;size=2;most=3;look=WFW4;tag=MP40 Cut Barrel;spread=1.35;kick=1.1;long=-9;tics=-1;hurt=0.9;only=,wosf_Schmeisser,";
		if (nameArg == 'WOSF_SchmeisserFront') return "place=8;size=2;most=3;look=WFW6;tag=MP40 Front End;only=,wosf_Schmeisser,";
		if (nameArg == 'WOSF_SchmeisserStockFolded') return "place=4;size=2;most=3;look=WFW9;tag=MP40 Stock, Folded;only=,wosf_Schmeisser,";
		if (nameArg == 'WOSF_SchmeisserSightLeaf') return "place=1;size=2;most=3;look=WFWC;tag=MP40 Leaf Sight;sight=0.000 0.000 2.130;only=,wosf_Schmeisser,";
		if (nameArg == 'WOSF_SchmeisserSightDot') return "place=1;size=2;most=3;look=WFWE;tag=MP40 Red Dot;spread=0.86;sight=0.400 0.000 2.130;only=,wosf_Schmeisser,;lens=1";
		if (nameArg == 'WOSF_RiotBarrel') return "place=7;size=2;most=3;look=WFWF;tag=Riot Gun Barrel;only=,wosf_Riot,";
		if (nameArg == 'WOSF_RiotBarrelLong') return "place=7;size=2;most=3;look=WFWG;tag=Riot Gun Long Barrel;spread=0.7;hurt=1.1;kick=1.05;long=10.6;only=,wosf_Riot,";
		if (nameArg == 'WOSF_RiotFront') return "place=8;size=2;most=3;look=WFWI;tag=Riot Gun Pump;only=,wosf_Riot,";
		if (nameArg == 'WOSF_RiotStock') return "place=4;size=2;most=3;look=WFWL;tag=Riot Gun Stock;only=,wosf_Riot,";
		if (nameArg == 'WOSF_RiotStockNone') return "place=4;size=2;most=3;look=WFWN;tag=Riot Gun No Stock;kick=1.35;tics=-2;only=,wosf_Riot,";
		if (nameArg == 'WOSF_RiotSight') return "place=1;size=2;most=3;look=WFWO;tag=Riot Gun Sight;sight=0.000 0.000 1.220;only=,wosf_Riot,";
		if (nameArg == 'WOSF_CoachBarrel') return "place=7;size=2;most=3;look=WFWQ;tag=Coach Gun Barrels;only=,wosf_Coach,";
		if (nameArg == 'WOSF_CoachBarrelLong') return "place=7;size=2;most=3;look=WFWR;tag=Coach Gun Long Barrels;spread=0.7;hurt=1.1;kick=1.05;long=15;only=,wosf_Coach,";
		if (nameArg == 'WOSF_CoachFront') return "place=8;size=2;most=3;look=WFWT;tag=Coach Gun Forend;only=,wosf_Coach,";
		if (nameArg == 'WOSF_CoachStock') return "place=4;size=2;most=3;look=WFWW;tag=Coach Gun Iron Cap;only=,wosf_Coach,";
		if (nameArg == 'WOSF_CoachStockSteel') return "place=4;size=2;most=3;look=WFWY;tag=Coach Gun Steel Stock;kick=0.6;spread=0.85;only=,wosf_Coach,";
		if (nameArg == 'WOSF_MaschineBarrel') return "place=7;size=2;most=3;look=WFWZ;tag=Maschine Rifle Barrel;only=,wosf_Maschine,";
		if (nameArg == 'WOSF_MaschineBarrelShort') return "place=7;size=2;most=3;look=WFI0;tag=Maschine Rifle Trumpet;spread=1.35;kick=1.1;long=-9.4;tics=-1;hurt=0.9;only=,wosf_Maschine,";
		if (nameArg == 'WOSF_MaschineFront') return "place=8;size=2;most=3;look=WFI2;tag=Maschine Rifle Grenade Launcher;fires=WOSF_RifleGrenade;ammo=RocketAmmo;wait=10;s_launch=wosf/under/fire;under=3.41 22.41 4.8 8.45 0.14 11 -6.02;only=,wosf_Maschine,";
		if (nameArg == 'WOSF_MaschineStock') return "place=4;size=2;most=3;look=WFI5;tag=Maschine Rifle Stock;only=,wosf_Maschine,";
		if (nameArg == 'WOSF_MaschineSight') return "place=1;size=2;most=3;look=WFI8;tag=Maschine Rifle Arch;sight=0.000 0.000 4.700;only=,wosf_Maschine,";
		if (nameArg == 'WOSF_MaschineSightScope') return "place=1;size=2;most=3;look=WFIA;tag=Maschine Rifle Fat Scope;spread=0.8;only=,wosf_Maschine,;scope=-5.050 0.000 4.700;glass=1.550;power=4;cam=WFSCOPE;lens=1";
		if (nameArg == 'WOSF_RotaryBarrel') return "place=7;size=3;most=3;look=WFIB;tag=Rotary Six Barrels;only=,wosf_Rotary,";
		if (nameArg == 'WOSF_RotaryBarrelLong') return "place=7;size=3;most=3;look=WFIC;tag=Rotary Door Gunner's Six;spread=0.7;hurt=1.1;kick=1.05;long=14;only=,wosf_Rotary,";
		if (nameArg == 'WOSF_RotaryFront') return "place=8;size=3;most=3;look=WFIE;tag=Rotary Bar;only=,wosf_Rotary,";
		if (nameArg == 'WOSF_RotaryStock') return "place=4;size=3;most=3;look=WFIH;tag=Rotary Hook;only=,wosf_Rotary,";
		if (nameArg == 'WOSF_RotarySight') return "place=1;size=3;most=3;look=WFIK;tag=Rotary Ring;sight=0.000 0.000 2.300;only=,wosf_Rotary,";
		if (nameArg == 'WOSF_RotarySightDot') return "place=1;size=3;most=3;look=WFIL;tag=Rotary Tube Dot;spread=0.86;sight=0.400 0.000 2.300;only=,wosf_Rotary,;lens=1";
		if (nameArg == 'WOSF_SaturnVBarrel') return "place=7;size=3;most=3;look=WFIN;tag=Saturn V Bell;only=,wosf_SaturnV,";
		if (nameArg == 'WOSF_SaturnVBarrelShort') return "place=7;size=3;most=3;look=WFIP;tag=Saturn V Fist;spread=1.4;long=-20;tics=-2;only=,wosf_SaturnV,";
		if (nameArg == 'WOSF_SaturnVFront') return "place=8;size=3;most=3;look=WFIQ;tag=Saturn V Side Grip;only=,wosf_SaturnV,";
		if (nameArg == 'WOSF_SaturnVStock') return "place=4;size=3;most=3;look=WFIT;tag=Saturn V Shoulder Hook;kick=0.9;only=,wosf_SaturnV,";
		if (nameArg == 'WOSF_SaturnVSight') return "place=1;size=3;most=3;look=WFIW;tag=Saturn V Seeker;sight=0.000 0.000 2.250;only=,wosf_SaturnV,";
		if (nameArg == 'WOSF_SaturnVSightDot') return "place=1;size=3;most=3;look=WFIX;tag=Saturn V Red Dot;spread=0.86;sight=0.400 0.000 2.250;only=,wosf_SaturnV,;lens=1";
		if (nameArg == 'WOSF_NovaBarrel') return "place=7;size=2;most=3;look=WFIZ;tag=Nova Rifle Barrel;only=,wosf_Nova,";
		if (nameArg == 'WOSF_NovaBarrelShort') return "place=7;size=2;most=3;look=WFH1;tag=Nova Rifle Dish;spread=1.4;long=-5.5;tics=-1;hurt=0.85;only=,wosf_Nova,";
		if (nameArg == 'WOSF_NovaFront') return "place=8;size=2;most=3;look=WFH2;tag=Nova Rifle Hood;only=,wosf_Nova,";
		if (nameArg == 'WOSF_NovaStock') return "place=4;size=2;most=3;look=WFH5;tag=Nova Rifle Cap;only=,wosf_Nova,";
		if (nameArg == 'WOSF_NovaSight') return "place=1;size=2;most=3;look=WFH8;tag=Nova Rifle Two Blocks;sight=0.000 0.000 3.550;only=,wosf_Nova,";
		if (nameArg == 'WOSF_NovaSightDot') return "place=1;size=2;most=3;look=WFHA;tag=Nova Rifle Flat Glass;spread=0.86;sight=1.050 0.000 3.550;only=,wosf_Nova,;lens=1";
		if (nameArg == 'WOSF_TitanBarrel') return "place=7;size=3;most=3;look=WFHB;tag=Titan Barrel;only=,wosf_Titan,";
		if (nameArg == 'WOSF_TitanBarrelLong') return "place=7;size=3;most=3;look=WFHC;tag=Titan Long Barrel;spread=0.6;hurt=1.1;long=14;only=,wosf_Titan,";
		if (nameArg == 'WOSF_TitanFront') return "place=8;size=3;most=3;look=WFHE;tag=Titan Two Towers;only=,wosf_Titan,";
		if (nameArg == 'WOSF_TitanStock') return "place=4;size=3;most=3;look=WFHH;tag=Titan Loop;only=,wosf_Titan,";
		if (nameArg == 'WOSF_TitanSight') return "place=1;size=3;most=3;look=WFHK;tag=Titan Crest;sight=0.000 0.000 2.550;only=,wosf_Titan,";
		if (nameArg == 'WOSF_TitanSightDot') return "place=1;size=3;most=3;look=WFHM;tag=Titan Red Dot;spread=0.86;sight=0.500 0.000 2.550;only=,wosf_Titan,;lens=1";
		return "";
	}
}
class WOSF_Parts play
{
	static String About(Name n)
	{
		if (n == 'None') return "";
		let it = ServiceIterator.Find("ForgePartsService"); Service s;
		while (s = it.Next()) { String a = s.GetString("about", nameArg: n); if (a != "") return a; }
		return "";
	}
	static clearscope String Get(String about, String key)
	{
		Array<String> all;
		about.Split(all, ";");
		key = key .. "=";
		for (int i = 0; i < all.Size(); i++) if (all[i].IndexOf(key) == 0) return all[i].Mid(key.Length());
		return "";
	}
	static clearscope double Num(String about, String key, double d) { String s = Get(about, key); return s == "" ? d : s.ToDouble(); }
	static clearscope Vector3 Vec(String s)
	{
		Array<String> n;
		// (forge2/things.py writes its places with commas: read at blanks alone every one of them was nought, a tracker had no nose and hung in his middle. Eradication on RS Engine, 28 December 2026)
		s.Split(n, s.IndexOf(",") >= 0 ? "," : " ");
		return n.Size() < 3 ? (0, 0, 0) : (n[0].ToDouble(), n[1].ToDouble(), n[2].ToDouble());
	}
}
class WOSF_LaserDot : Actor
{
	Default { +NOINTERACTION +NOBLOCKMAP +NOGRAVITY +FORCEXYBILLBOARD RenderStyle "Add"; Scale 0.05; }
	States { Spawn: WFXD A -1 Bright; Stop; }
}
// where they come from
class WOSF_PartsGame : EventHandler
{
	static const String PARTS[] = { "WOSF_KnucklesFront", "WOSF_KnucklesFrontHammer", "WOSF_SawBarrel", "WOSF_SawBarrelHoles", "WOSF_SawFront", "WOSF_SawFrontGuard", "WOSF_SawStock", "WOSF_BerettaBarrel", "WOSF_BerettaFront", "WOSF_BerettaStock", "WOSF_BerettaSight", "WOSF_BerettaSightDot", "WOSF_BerettaMagLong", "WOSF_ColtBarrel", "WOSF_ColtFront", "WOSF_ColtStock", "WOSF_ColtSight", "WOSF_ColtSightDot", "WOSF_ColtMagLong", "WOSF_SchmeisserBarrel", "WOSF_SchmeisserBarrelShort", "WOSF_SchmeisserFront", "WOSF_SchmeisserStockFolded", "WOSF_SchmeisserSightLeaf", "WOSF_SchmeisserSightDot", "WOSF_RiotBarrel", "WOSF_RiotBarrelLong", "WOSF_RiotFront", "WOSF_RiotStock", "WOSF_RiotStockNone", "WOSF_RiotSight", "WOSF_CoachBarrel", "WOSF_CoachBarrelLong", "WOSF_CoachFront", "WOSF_CoachStock", "WOSF_CoachStockSteel", "WOSF_MaschineBarrel", "WOSF_MaschineBarrelShort", "WOSF_MaschineFront", "WOSF_MaschineStock", "WOSF_MaschineSight", "WOSF_MaschineSightScope", "WOSF_RotaryBarrel", "WOSF_RotaryBarrelLong", "WOSF_RotaryFront", "WOSF_RotaryStock", "WOSF_RotarySight", "WOSF_RotarySightDot", "WOSF_SaturnVBarrel", "WOSF_SaturnVBarrelShort", "WOSF_SaturnVFront", "WOSF_SaturnVStock", "WOSF_SaturnVSight", "WOSF_SaturnVSightDot", "WOSF_NovaBarrel", "WOSF_NovaBarrelShort", "WOSF_NovaFront", "WOSF_NovaStock", "WOSF_NovaSight", "WOSF_NovaSightDot", "WOSF_TitanBarrel", "WOSF_TitanBarrelLong", "WOSF_TitanFront", "WOSF_TitanStock", "WOSF_TitanSight", "WOSF_TitanSightDot" };
	int live[MAXPLAYERS];
	static int From(PlayerInfo pl) { let c = CVar.GetCVar("wosf_parts_by", pl); return c ? c.GetInt() : 0; }
	override void WorldTick()
	{
		for (int i = 0; i < MAXPLAYERS; i++)
		{
			let p = playeringame[i] ? players[i].mo : null;
			if (!p || p.Health <= 0) { live[i] = 0; continue; }
			if (++live[i] != 6 || From(players[i]) != 0) continue;
			for (int k = PARTS.Size() - 1; k >= 0; k--)              // the last one given is the first one found
			{
				Name n = PARTS[k]; class<Inventory> c = n;
				if (c && !p.FindInventory(c)) p.GiveInventory(c, 10);
			}
		}
	}
	// big monsters drop what you have not got: always from 1000 health up, one time in three from 500
	override void WorldThingDied(WorldEvent e)
	{
		let m = e.Thing;
		if (!m || !m.bISMONSTER || m.SpawnHealth() < 500 || (m.SpawnHealth() < 1000 && random[Parts](0, 2))) return;
		let p = m.target ? PlayerPawn(m.target) : null;
		if (!p) p = players[0].mo;
		if (!p || !p.player || From(p.player) != 1) return;
		Array<String> none;
		for (int k = 0; k < PARTS.Size(); k++) { Name n = PARTS[k]; class<Inventory> c = n; if (c && !p.FindInventory(c)) none.Push(PARTS[k]); }
		if (none.Size() == 0) return;
		Name n = none[random[Parts](0, none.Size() - 1)]; class<Actor> c = n;
		let d = Actor.Spawn(c, m.pos + (0, 0, m.height / 2), ALLOW_REPLACE);
		if (d) { d.vel = (frandom[Parts](-3, 3), frandom[Parts](-3, 3), 6); d.bDropped = true; }
	}
}
