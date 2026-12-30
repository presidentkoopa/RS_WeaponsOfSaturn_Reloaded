// Written by forge2/gun.py from the design: do not edit. Controller frame, cm: x along the aim, y left, z up.
class WOSF_Saw : WOSF_SawKind replaces Chainsaw
{
	Default
	{
		Tag "Saw";
		Inventory.PickupMessage "You got the chain saw! Rip and tear!";
		Inventory.PickupSound "wosf/saw/up";
		Weapon.UpSound "wosf/saw/up";
		Weapon.SlotNumber 1;
		Weapon.SelectionOrder 2200;
		Obituary "%o was cut down by %k's Saw.";
	}
	override void Fit()
	{
		kin = "wosf_Saw";
		code = "WF1"; snd = "wosf/saw/"; feeds = "None"; grip = "saw";
		loading = BELT; works = HANDLE; modes = FULLAUTO;
		clipSize = 30; shotDamage = 15; pellets = 1; grabs = 2;
		spreadOne = 1.100; spreadTwo = 0.350; zeroCm = 0.0; kickCm = 0.50; kickDeg = 0.30;
		rackCm = 17.00; boltCm = 0.00; pullHeft = 0.25;
		muzzleAt = (68.093, 0.000, -8.819);
		portAt = (0.000, 0.000, 0.000);
		sightAt = (0.000, 0.000, 0.000);
		knobAt = (3.193, 2.950, -7.619);
		wellAt = (22.893, 0.000, -8.819);
		hingeAt = (0.000, 0.000, 0.000);
		restTics = 3;
		frontHand = (13.693, 0.000, 5.781);
		Hangs(0, (-3.907, 1.750, -13.569), (8.100, 2.500, 1.050), (4.065, 1.925, -1.303), 0.50, 24.0, -1, PSP_WEAPON, true);
		Hangs(1, (-8.107, 1.550, -14.919), (0.000, 0.000, 0.000), (-0.264, 0.036, -5.710), 0.00, 70.0, -1, PSP_WEAPON);
		Hangs(2, (-7.807, 1.950, -14.919), (0.000, 0.000, 0.000), (-0.022, 0.139, -4.493), 0.00, 70.0, -1, PSP_WEAPON);
		perShot = 1; chargeTics = 0; wideDeg = 0.000; highDeg = 0.000; dice = false;
		bareFist = false;
		trick = 'None'; smokes = false; trigAt = (0.393, 0.000, -3.819);
		boom = 0;
		loud = ",,";
		doom2s = ",,";
		mountAt[7] = (22.893, 0.000, -8.819); mountSize[7] = 2; mountOn[7] = 0;
		comes[7] = 'WOSF_SawBarrel';
		touchAt[7] = (35.824, 0.000, -0.000);
		mountAt[8] = (13.693, 0.000, -8.819); mountSize[8] = 2; mountOn[8] = 0;
		comes[8] = 'WOSF_SawFront';
		touchAt[8] = (-0.000, -0.265, 5.041);
		mountAt[4] = (17.693, -4.500, -4.219); mountSize[4] = 2; mountOn[4] = 0;
		comes[4] = 'WOSF_SawStock';
		touchAt[4] = (0.800, -1.845, -0.050);
		twinKind = 'WOSF_SawTwin'; pair = false; tubes = 0; tubeBy = 0; marks = 0; hasHull = false;
		hasSuited = false;
		hasLever = false; hasSafe = false;
		stack = 0;
		counts = 0;
		hasSpin = true; hasHeat = false; hasMag = false; hasBolt = false; hasRack = true; hasTrig = true; hasSel = false; hasGlass = false; hasOff = true; hasOver = true; hasPull = true;
		casingKind = 'None'; magKind = 'None'; puffKind = 'BulletPuff'; missileKind = 'None';
		flashColor = Color(255, 157, 46);
		autoLong = 0; autoShort = 0; autoFrom = 0; autoTo = 0; autoAt = (0.000, 0.000, 0.000); canNear = false; fistAt = (-8.210, -5.860, -2.770);
	}
	States
	{
	Spawn:
		WF1P A -1;
		Stop;
	Select:
		WF1G A 1 A_Up();
		Loop;
	Deselect:
		WF1G A 0;
	Lower:
		WF1G A 1 A_Down();
		Loop;
	Ready:
		WF1G A 1 A_GunReady();
		Loop;
	Fire:
		TNT1 A 0 A_JumpIf(invoker.chargeTics == 0, "Shoot");
	Build:
		WF1G A 1 { A_Build(); A_Tend(); }
		Loop;
	Gather:                                               // held, and let go (feeds.zs)
		WF1G A 1 { A_Gather(); A_Tend(); }
		Loop;
	Shoot:
		WF1G A 1 { A_Shoot(); A_Tend(); }
		WF1G AAA 1 A_Rest();
	Rested:
		TNT1 A 0 A_JumpIf(invoker.restMore-- > 0, "RestMore");
		TNT1 A 0 { if (invoker.full) A_ReFire(); }           // still held: on to Hold, which fires again
		TNT1 A 0 A_JumpIf(invoker.full, "Ready");             // let go
		Goto Wait1;
	RestMore:                                             // a barrel that shoots slower (mounts.py, tics)
		WF1G A 1 A_Rest();
		Goto Rested;
	Hold:
		TNT1 A 0 A_JumpIf(invoker.full, "Fire");
	Wait1:                                                // one shot a pull
		WF1G A 1 A_Tend();
		TNT1 A 0 A_ReFire();
		Goto Ready;
	Dry:
		WF1G AAAA 1 A_Tend();
	DryHold:
		WF1G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Fires(), "DryHold");
		Goto Ready;
	AltFire:
		WF1G A 1 { A_Selector(); A_Tend(); }
	AltWait:
		WF1G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Alts(), "AltWait");
		Goto Ready;
	Reload:                                               // the button is read in Tend
		WF1G A 1 A_Tend();
		Goto Ready;
	PartHand:     WF1H A -1; Stop;                        // with the avatar's body on, its gauntlets: gun.zs, Layers
	Names:        WF1Y ABCD 0; WF1N ABCDEFGH 0; Stop;
	PartMag:      WF1M A -1; Stop;
	PartBolt:     WF1B A -1; Stop;
	PartRack:     WF1C A -1; Stop;
	PartTrigger:  WF1T A -1; Stop;
	PartSelector: WF1S A -1; Stop;
	PartOff:      WF1O A -1; Stop;
	PartGlass:    WF1L A -1 Bright; Stop;
	PartFlash:    WF1F A -1 Bright; Stop;
	PartHeat:     WF1Q A -1 Bright; Stop;
	PartSpin:     WF1R A -1; Stop;
	PartTube:     WF1A A -1; Stop;                        // what is in its tube, a frame a shell gone
	PartLent:     WF1W A -1; Stop;                        // another gun's magazine in this hand (a second gun's: gun.zs, Lending)
	PartLever:    WF1Z A -1; Stop;                        // hammer, slide stop, magazine button
	PartHull:     WF1I A -1; Stop;                        // the empty in its chamber
	Names:
		WF1X A 0; WF1K A 0; WF1J A 0; WF1A BCDEFGH 0; WF1Z BCDEFGH 0; WF1C B 0; WF1G B 0; WF1Q B 0; WF1H B 0; WF1T B 0; WF1S B 0; WF1O B 0; WF1F BC 0; WF1R BCD 0; WF1U ABCDEFGHIJKLMNOP 0; WF1V ABCDEFGHIJKLMNOP 0; WF1W ABCDEFGHIJKLMNOP 0;
		Stop;
	}
}
class WOSF_SawMag : WOSF_DroppedMag { Default { BounceSound "wosf/saw/magdrop"; } override void BeginPlay() { Super.BeginPlay(); thick = 1.00; } States { Spawn: WF1D A 0; Goto Super::Spawn; } }
class WOSF_SawCasing : WOSF_Casing { Default { BounceSound "wosf/saw/case"; } override void BeginPlay() { Super.BeginPlay(); thick = 0.48; } States { Spawn: WF1E A 0; Goto Super::Spawn; } }
