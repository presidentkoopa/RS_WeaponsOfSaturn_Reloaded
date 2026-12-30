// WHAT SATURN'S OWN GUNS THROW, by Lippeth's numbers (Weapons of Saturn, ACTORS/SATURNV, NOVARIFLE, TITAN, MINIGUN .txt). Pictures and sounds are that mod's, under names of this pack's own.
// Put into the pack by examples/saturn/pack.py.
class WOSF_Smoke : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION RenderStyle "Translucent"; Alpha 0.15; Scale 1.0; }
	States { Spawn: WSSM ABCDEFG 2 A_FadeOut(0.001); WSSM HIJKLMNOPQR 2 A_FadeOut(0.006); Stop; }
}
class WOSF_BigSmoke : WOSF_Smoke
{
	Default { Scale 2.0; Alpha 0.18; }
	States { Spawn: WSPU ABCDEFGHIJKL 1; WSPU MNOPQRSTUVWXYZ 2 A_FadeOut(0.004); WSPV ABC 2 A_FadeOut(0.03); Stop; }
}
class WOSF_SaturnRocket : Rocket
{
	Default { Radius 10; Height 8; Speed 50; Damage 20; Decal "Scorch"; SeeSound ""; DeathSound "wosf/rockethit"; Obituary "$OB_MPROCKET"; }
	void Puff(class<Actor> what) { let s = Spawn(what, pos + (0, 0, 2), ALLOW_REPLACE); if (s) s.vel = (frandom[Saturn](-1, 1), frandom[Saturn](-1, 1), frandom[Saturn](0.5, 2)); }
	States
	{
	Spawn:
		WSMS A 1 Bright;
		Loop;
	Death:
		TNT1 A 0 A_Explode;
		TNT1 A 0 Puff("WOSF_BigSmoke");
		WSMX ABCD 2 Bright;
		WSMX EFG 3 Bright;
		WSMX HIJ 3;
		Stop;
	}
}
class WOSF_SaturnG : Grenade
{
	Default { Gravity 0.3; BounceFactor 0.5; WallBounceFactor 0.6; Decal "Scorch"; SeeSound ""; BounceSound "wosf/bounce"; DeathSound ""; }
	States
	{
	Spawn:
		WSSG A 1 Bright;
		Loop;
	Death:
		TNT1 A 0 A_Explode;
		TNT1 A 0 A_StartSound("wosf/rockethit");
		TNT1 A 0 { bNoGravity = true; let s = Spawn("WOSF_BigSmoke", pos, ALLOW_REPLACE); if (s) s.vel.z = 1; }
		WSHX ABCDEFG 2 Bright;
		WSHX HIJ 3;
		Stop;
	}
}
// BD22's own (ShortGrenade, and UGBLExplosion, the blast it leaves): it bursts on the first thing it touches
class WOSF_RifleGrenade : Actor
{
	Default
	{
		Projectile; -NOGRAVITY +SKYEXPLODE +EXPLODEONWATER +SLIDESONWALLS +FORCERADIUSDMG
		Radius 4; Height 4; Speed 55; Gravity 0.8; DamageFunction (150); DamageType "Explosive"; Decal "Scorch"; Obituary "%o caught %k's rifle grenade.";
	}
	override void Tick() { Super.Tick(); if (!bDestroyed && bMissile && !IsFrozen()) A_FaceMovementDirection(); }
	void Trail() { let s = Spawn("WOSF_Smoke", pos, ALLOW_REPLACE); if (s) { s.Scale *= 0.5; s.vel = (frandom[Saturn](-0.5, 0.5), frandom[Saturn](-0.5, 0.5), frandom[Saturn](0.2, 0.8)); } }
	States
	{
	Spawn:
		WFU2 A 1;
	Fly:
		WFU2 A 2 Trail();
		Loop;
	Death:
		TNT1 A 0 { bNoGravity = true; Vector3 go = vel; vel = (0, 0, 0); A_Explode(100, 150); A_Quake(4, 12, 0, 1000); WOSF_Game.BigBang(self, go); }
		TNT1 A 70;                                           // (it is what the sound comes from)
		Stop;
	}
}
class WOSF_Plasma : PlasmaBall
{
	Default { Scale 0.8; Speed 40; Damage 8; SeeSound ""; DeathSound "wosf/plasmahit"; Obituary "%o was liquified by %k's Nova Rifle."; Decal "PlasmaScorchLower"; }
	void Puff() { let s = Spawn("WOSF_Smoke", pos, ALLOW_REPLACE); if (s) s.vel = (frandom[Saturn](-1, 1), frandom[Saturn](-1, 1), frandom[Saturn](0.5, 1.5)); }
	States
	{
	Spawn:
		WSPL AB 6 Bright;
		Loop;
	Death:
		TNT1 A 0 Puff();
		WSPE ABCDE 4 Bright;
		Stop;
	}
}
class WOSF_NovaBall : WOSF_Plasma
{
	Default { Damage 10; Decal "BFGScorch"; +DONTHARMSPECIES }
	States
	{
	Death:
		TNT1 A 0 { A_Explode(80, 96, 0); A_BFGSpray("WOSF_NovaExtra", 20, 5); A_StartSound("weapons/bfgx", CHAN_BODY); Puff(); }
		WSRR ABCDEF 3 Bright;
		Stop;
	}
}
class WOSF_NovaExtra : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY RenderStyle "Add"; Alpha 0.75; DamageType "BFGSplash"; }
	States { Spawn: WSPE ABCDE 4 Bright; Stop; }
}
class WOSF_TitanNova : BFGBall
{
	Default { Radius 7; Height 9; Speed 50; Alpha 0.95; Scale 0.2; Damage 30; SeeSound ""; DeathSound "wosf/plasmahit"; Decal "BFGScorch"; }
	States
	{
	Spawn:
		WSBF AB 3 Bright;
		Loop;
	Death:
		TNT1 A 0 A_SetScale(0.8);
		TNT1 A 0 A_BFGSpray("BFGExtra", 40, 6);
		WSVF ABCD 2 Bright;
		WSVF EFGH 3 Bright;
		WSVF IJ 3;
		Stop;
	}
}
class WOSF_HyperNova : BFGBall
{
	Default { Radius 14; Height 9; Speed 40; Alpha 0.95; Scale 0.6; Damage 100; SeeSound ""; DeathSound ""; }
	States
	{
	Spawn:
		WSBF AB 3 Bright;
		Loop;
	Death:
		TNT1 A 0 A_SetScale(1.0);
		TNT1 A 0 A_StartSound("wosf/plasmahit", CHAN_5);
		BFE1 ABCDEF 4 Bright;
		TNT1 A 0 A_SprayDecal("BFGLightning");
		TNT1 A 0 { A_BFGSpray("BFGExtra", 60, 30); A_StartSound("weapons/bfgx", CHAN_BODY); A_StartSound("wosf/plasmahit", CHAN_6); }
		WSQR ABCDEF 3 Bright;
		Stop;
	}
}
// the Rotary Cannon's other trigger: a blue streak that bursts small
class WOSF_RotaryPlasma : FastProjectile
{
	Default { Radius 2; Height 2; Speed 160; DamageFunction (random[Saturn](6, 10)); Projectile; +BLOODSPLATTER +PUFFONACTORS RenderStyle "Add"; Alpha 0.8; Scale 0.3; MissileType "WOSF_BlueTrail"; MissileHeight 8; Decal "PlasmaScorchLower"; Obituary "%o was torn to pieces by %k's rotary cannon."; }
	States
	{
	Spawn:
		WSPE E 1 Bright;
		Loop;
	Death:
		TNT1 A 0 A_Explode(40, 100, 0);
		WSPE ABCDE 4 Bright;
		Stop;
	XDeath:
		TNT1 A 3;
		Stop;
	}
}
class WOSF_BlueTrail : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION RenderStyle "Add"; Alpha 0.7; Scale 0.22; }
	States { Spawn: WSPE E 2 Bright; WSPE E 1 Bright A_FadeOut(0.25); Wait; }
}
// THE THREE THAT STAND IN FOR NO GUN OF DOOM'S. Saturn hides a 1911 or an MP40 in its backpacks; the Maschine Rifle lies beside a chaingun or a plasma rifle now and then
class WOSF_Finds : EventHandler
{
	override void WorldThingSpawned(WorldEvent e)
	{
		if (level.maptime > 1 || !e.Thing || !(e.Thing is "Inventory") || Inventory(e.Thing).Owner) return;
		Name n = e.Thing.GetClassName();
		if (n == 'Backpack') Beside(e.Thing, random[Saturn](0, 1) ? "WOSF_Colt" : "WOSF_Schmeisser");
		else if ((e.Thing is "WOSF_Rotary" || e.Thing is "WOSF_Nova") && random[Saturn](0, 2) == 0) Beside(e.Thing, "WOSF_Maschine");
	}
	void Beside(Actor by, class<Actor> what)
	{
		if (!what) return;
		let a = Actor.Spawn(what, by.pos + (random[Saturn](0, 1) ? 20 : -20, 0, 0), NO_REPLACE);
		if (a && !a.TestMobjLocation()) a.SetOrigin(by.pos, false);
	}
}
