// Written by forge2/gun.py from the design: do not edit. Controller frame, cm: x along the aim, y left, z up.
class WOSF_SaturnV : WOSF_Gun replaces RocketLauncher
{
	Default
	{
		Tag "Saturn V";
		Inventory.PickupMessage "You got the Saturn V!";
		Inventory.PickupSound "wosf/saturnv/up";
		Weapon.UpSound "wosf/saturnv/up";
		Weapon.SlotNumber 5;
		Weapon.SelectionOrder 2500;
		Weapon.AmmoType "RocketAmmo";
		Weapon.AmmoGive 6;
		Obituary "%o was cut down by %k's Saturn V.";
	}
	override void Fit()
	{
		kin = "wosf_SaturnV";
		code = "WF9"; snd = "wosf/saturnv/"; feeds = "RocketAmmo"; grip = "saturnv";
		loading = SHELLS; works = HANDLE; modes = FULLAUTO;
		clipSize = 12; shotDamage = 15; pellets = 1; grabs = 2;
		spreadOne = 0.400; spreadTwo = 0.100; zeroCm = 2000.0; kickCm = 3.00; kickDeg = 3.40;
		rackCm = 0.00; boltCm = 0.00;
		muzzleAt = (65.304, 0.000, 5.201);
		portAt = (0.000, 0.000, 0.000);
		sightAt = (-1.196, 0.000, 11.351);
		knobAt = (0.000, 0.000, 0.000);
		wellAt = (8.104, 0.000, -3.699);
		hingeAt = (0.000, 0.000, 0.000);
		heldTopAt = (-1.222, -0.077, 4.563);
		heldAxis = (0.208, 0.000, 0.978);
		magTopAt = (21.004, 1.631, 2.377);
		magWay = (-1.000, 0.000, 0.000);
		magGrabAt = (13.375, 1.631, 2.377);
		restTics = 12;
		frontHand = (24.904, 10.300, 5.201);
		Hangs(0, (2.854, 5.360, 4.151), (0.000, 0.000, 0.000), (0.150, 0.060, -3.757), 0.00, 65.0, -1, PSP_WEAPON);
		perShot = 1; chargeTics = 0; wideDeg = 0.000; highDeg = 0.000; dice = false;
		bareFist = false;
		trick = 'None'; smokes = false; trigAt = (1.754, 0.000, -2.499);
		boom = 4;
		loud = ",,";
		kindN = 2;
		kName[0] = "Seeker"; kAlt[0] = false; kAuto[0] = false; kSound[0] = false; kMissile[0] = 'WOSF_SaturnRocket'; kNeeds[0] = 'None';
		kDamage[0] = 15; kPellets[0] = 1; kTics[0] = 5; kUse[0] = 1; kBurst[0] = 1; kGap[0] = 2; kBoom[0] = -1;
		kOne[0] = 0.400; kTwo[0] = 0.100; kFan[0] = 0.000; kKick[0] = 1.00;
		kName[1] = "Grenade"; kAlt[1] = false; kAuto[1] = false; kSound[1] = true; kMissile[1] = 'WOSF_SaturnG'; kNeeds[1] = 'None';
		kDamage[1] = 15; kPellets[1] = 1; kTics[1] = 9; kUse[1] = 1; kBurst[1] = 1; kGap[1] = 2; kBoom[1] = -1;
		kOne[1] = 0.400; kTwo[1] = 0.100; kFan[1] = 0.000; kKick[1] = 0.70;
		Flies(1, 7.00, true, 0, false, false, false, 0, 0, 'None', 105, 8, 0.00);
		doom2s = ",select,";
		mountAt[7] = (28.304, 0.000, 5.201); mountSize[7] = 3; mountOn[7] = 0;
		comes[7] = 'WOSF_SaturnVBarrel';
		touchAt[7] = (29.600, -0.000, 0.200);
		mountAt[8] = (24.904, 0.000, 5.201); mountSize[8] = 3; mountOn[8] = 0;
		comes[8] = 'WOSF_SaturnVFront';
		touchAt[8] = (0.000, 4.787, -0.000);
		mountAt[4] = (-12.696, 0.000, 5.201); mountSize[4] = 3; mountOn[4] = 0;
		comes[4] = 'WOSF_SaturnVStock';
		touchAt[4] = (-9.281, 0.000, 2.488);
		mountAt[1] = (-0.296, 0.000, 9.101); mountSize[1] = 3; mountOn[1] = 0;
		comes[1] = 'WOSF_SaturnVSight';
		touchAt[1] = (0.950, -2.369, 1.200);
		spinRate = 0.00; spinAt = (1.304, -4.455, 0.746); chambers = 12; drumFed = true; handful = 4; drumSwaps = true; drumKind = 'WOSF_SaturnVDrum'; bayAt = (14.95, -4.455, 0.746); drumHeld = (-1.1, -7.6, -2.3);
		twinKind = 'WOSF_SaturnVTwin'; pair = false; tubes = 0; tubeBy = 0; marks = 0; hasHull = false;
		hasSuited = false;
		hasLever = false; hasSafe = false;
		stack = 0;
		counts = 12;
		hasSpin = true; hasHeat = false; hasMag = true; hasBolt = false; hasRack = false; hasTrig = true; hasSel = false; hasGlass = false; hasOff = true; hasOver = false; hasPull = true;
		casingKind = 'None'; magKind = 'WOSF_SaturnVMag'; puffKind = 'BulletPuff'; missileKind = 'WOSF_SaturnRocket';
		flashColor = Color(255, 110, 30);
		autoLong = 24; autoShort = 12; autoFrom = 5; autoTo = 12; autoAt = (11.125, 3.250, 2.740); canNear = true; fistAt = (-6.839, -8.363, -3.321);
	}
	static const double WRIST[] = { 11.12, 5.03, -6.11, 10.01, 6.06, -6.47, 8.62, 7.53, -7.11, 7.90, 9.11, -8.20, 7.03, 11.29, -9.78, 6.32, 12.85, -10.95, 5.97, 12.55, -10.83, 5.63, 10.04, -9.27, 5.44, 6.95, -7.32, 5.62, 5.03, -6.11, 7.26, 4.70, -5.90, 9.80, 4.86, -6.01, 11.12, 5.03, -6.11, 10.48, 5.66, -6.72, 9.38, 7.07, -7.77, 9.12, 8.53, -8.11, 10.11, 10.25, -7.48, 11.61, 12.51, -6.67, 13.08, 14.93, -5.72, 14.13, 17.47, -4.23, 15.02, 20.27, -2.08, 16.10, 23.04, 0.08, 17.12, 25.06, 1.51, 17.56, 25.79, 1.96 };
	override Vector3 AutoWrist(int k) { k = clamp(k, 0, autoLong - 1) * 3; return (WRIST[k], WRIST[k + 1], WRIST[k + 2]); }
	States
	{
	Spawn:
		WF9P A -1;
		Stop;
	Select:
		WF9G A 1 A_Up();
		Loop;
	Deselect:
		WF9G A 0;
	Lower:
		WF9G A 1 A_Down();
		Loop;
	Ready:
		WF9G A 1 A_GunReady();
		Loop;
	Fire:
		TNT1 A 0 A_JumpIf(invoker.chargeTics == 0, "Shoot");
	Build:
		WF9G A 1 { A_Build(); A_Tend(); }
		Loop;
	Gather:                                               // held, and let go (feeds.zs)
		WF9G A 1 { A_Gather(); A_Tend(); }
		Loop;
	Shoot:
		WF9G A 1 { A_Shoot(); A_Tend(); }
		WF9G AAAAAAAAAAAA 1 A_Rest();
	Rested:
		TNT1 A 0 A_JumpIf(invoker.restMore-- > 0, "RestMore");
		TNT1 A 0 { if (invoker.full) A_ReFire(); }           // still held: on to Hold, which fires again
		TNT1 A 0 A_JumpIf(invoker.full, "Ready");             // let go
		Goto Wait1;
	RestMore:                                             // a barrel that shoots slower (mounts.py, tics)
		WF9G A 1 A_Rest();
		Goto Rested;
	Hold:
		TNT1 A 0 A_JumpIf(invoker.full, "Fire");
	Wait1:                                                // one shot a pull
		WF9G A 1 A_Tend();
		TNT1 A 0 A_ReFire();
		Goto Ready;
	Dry:
		WF9G AAAA 1 A_Tend();
	DryHold:
		WF9G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Fires(), "DryHold");
		Goto Ready;
	AltFire:
		WF9G A 1 { A_Selector(); A_Tend(); }
	AltWait:
		WF9G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Alts(), "AltWait");
		Goto Ready;
	Reload:                                               // the button is read in Tend
		WF9G A 1 A_Tend();
		Goto Ready;
	PartHand:     WF9H A -1; Stop;                        // with the avatar's body on, its gauntlets: gun.zs, Layers
	Names:        WF9Y ABCD 0; WF9N ABCDEFGH 0; Stop;
	PartMag:      WF9M A -1; Stop;
	PartBolt:     WF9B A -1; Stop;
	PartRack:     WF9C A -1; Stop;
	PartTrigger:  WF9T A -1; Stop;
	PartSelector: WF9S A -1; Stop;
	PartOff:      WF9O A -1; Stop;
	PartGlass:    WF9L A -1 Bright; Stop;
	PartFlash:    WF9F A -1 Bright; Stop;
	PartHeat:     WF9Q A -1 Bright; Stop;
	PartSpin:     WF9R A -1; Stop;
	PartTube:     WF9A A -1; Stop;                        // what is in its tube, a frame a shell gone
	PartLent:     WF9W A -1; Stop;                        // another gun's magazine in this hand (a second gun's: gun.zs, Lending)
	PartLever:    WF9Z A -1; Stop;                        // hammer, slide stop, magazine button
	PartHull:     WF9I A -1; Stop;                        // the empty in its chamber
	Names:
		WF9X A 0; WF9K A 0; WF9J A 0; WF9A BCDEFGH 0; WF9Z BCDEFGH 0; WF9C B 0; WF9G B 0; WF9Q B 0; WF9H B 0; WF9T B 0; WF9S B 0; WF9O B 0; WF9F BC 0; WF9R BCD 0; WF9U ABCDEFGHIJKLMNOP 0; WF9V ABCDEFGHIJKLMNOP 0; WF9W ABCDEFGHIJKLMNOP 0;
		Stop;
	}
}
class WOSF_SaturnVMag : WOSF_DroppedMag { Default { BounceSound "wosf/saturnv/magdrop"; } override void BeginPlay() { Super.BeginPlay(); thick = 1.00; } States { Spawn: WF9D A 0; Goto Super::Spawn; } }
class WOSF_SaturnVCasing : WOSF_Casing { Default { BounceSound "wosf/saturnv/case"; } override void BeginPlay() { Super.BeginPlay(); thick = 0.48; } States { Spawn: WF9E A 0; Goto Super::Spawn; } }
// its whole cylinder on the floor, a frame a rocket gone
class WOSF_SaturnVDrum : WOSF_DroppedMag { Default { BounceSound "wosf/saturnv/magdrop"; } override void BeginPlay() { Super.BeginPlay(); thick = 7.94; } States { Spawn: WF9D A 0; Goto Super::Spawn; Names: WF9D BCDEFGHIJKLM 0; Stop; } }
