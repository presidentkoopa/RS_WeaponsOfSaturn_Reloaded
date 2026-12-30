// Written by forge2/gun.py from the design: do not edit. Controller frame, cm: x along the aim, y left, z up.
class WOSF_Riot : WOSF_Gun replaces Shotgun
{
	Default
	{
		Tag "Riot Gun";
		Inventory.PickupMessage "You got the riot gun!";
		Inventory.PickupSound "wosf/riot/up";
		Weapon.UpSound "wosf/riot/up";
		Weapon.SlotNumber 3;
		Weapon.SelectionOrder 1400;
		Weapon.AmmoType "Shell";
		Weapon.AmmoGive 8;
		Obituary "%o was cut down by %k's Riot Gun.";
	}
	override void Fit()
	{
		kin = "wosf_Riot";
		code = "WF5"; snd = "wosf/riot/"; feeds = "Shell"; grip = "riot";
		loading = SHELLS; works = PUMP; modes = SINGLE;
		clipSize = 8; shotDamage = 5; pellets = 7; grabs = 2;
		spreadOne = 1.100; spreadTwo = 0.500; zeroCm = 2000.0; kickCm = 2.60; kickDeg = 3.60;
		rackCm = 8.20; boltCm = 8.20; pullHeft = 0.55;
		muzzleAt = (63.620, 0.000, 4.317);
		portAt = (11.580, -2.100, 4.317);
		sightAt = (6.180, 0.000, 7.217);
		knobAt = (38.580, 0.000, 0.897);
		wellAt = (13.780, 0.000, -2.083);
		hingeAt = (0.000, 0.000, 0.000);
		heldTopAt = (-2.558, -0.764, -0.039);
		heldAxis = (0.208, 0.000, 0.978);
		magTopAt = (16.580, 0.000, -1.283);
		magWay = (-0.880, 0.000, -0.475);
		magGrabAt = (13.412, 0.000, -2.993);
		restTics = 25;
		frontHand = (38.580, 0.000, 0.897);
		Hangs(0, (-8.720, 2.338, -4.403), (0.000, 0.000, 0.000), (-0.108, 0.083, -5.536), 0.15, 70.0, -1, PSP_WEAPON);
		Hangs(1, (-8.970, 2.338, -13.303), (0.000, 0.000, 0.000), (0.108, 0.145, -3.858), 0.10, 80.0, 0, PSP_WEAPON);
		perShot = 1; chargeTics = 0; wideDeg = 5.000; highDeg = 5.000; dice = true;
		bareFist = false;
		trick = 'None'; smokes = true; trigAt = (0.830, 0.000, -3.683);
		boom = 1;
		loud = ",,";
		kindN = 1;
		kName[0] = "Slug"; kAlt[0] = true; kAuto[0] = false; kSound[0] = true; kMissile[0] = 'None'; kNeeds[0] = 'None';
		kDamage[0] = 35; kPellets[0] = 1; kTics[0] = 4; kUse[0] = 1; kBurst[0] = 1; kGap[0] = 2; kBoom[0] = 2;
		kOne[0] = 0.500; kTwo[0] = 0.120; kFan[0] = 0.000; kKick[0] = 1.25;
		doom2s = ",,";
		mountAt[7] = (20.420, 0.000, 4.317); mountSize[7] = 2; mountOn[7] = 0;
		comes[7] = 'WOSF_RiotBarrel';
		touchAt[7] = (34.508, -0.000, -1.280);
		mountAt[8] = (29.380, 0.000, 0.897); mountSize[8] = 2; mountOn[8] = 1;
		comes[8] = 'WOSF_RiotFront';
		touchAt[8] = (9.560, -0.000, -0.358);
		mountAt[4] = (-9.920, 0.000, -1.123); mountSize[4] = 2; mountOn[4] = 0;
		comes[4] = 'WOSF_RiotStock';
		touchAt[4] = (-9.203, -0.000, -3.157);
		mountAt[1] = (6.180, 0.000, 5.997); mountSize[1] = 2; mountOn[1] = 0;
		comes[1] = 'WOSF_RiotSight';
		touchAt[1] = (-0.057, -0.000, 0.814);
		twinKind = 'WOSF_RiotTwin'; pair = false; tubes = 8; tubeBy = 0; marks = 0; hasHull = true;
		hasSuited = false;
		hasLever = false; hasSafe = false;
		stack = 0;
		counts = 0;
		hasSpin = false; hasHeat = false; hasMag = true; hasBolt = true; hasRack = true; hasTrig = true; hasSel = false; hasGlass = false; hasOff = true; hasOver = false; hasPull = true;
		casingKind = 'WOSF_RiotCasing'; magKind = 'WOSF_RiotMag'; puffKind = 'BulletPuff'; missileKind = 'None';
		flashColor = Color(255, 160, 60);
		autoLong = 44; autoShort = 12; autoFrom = 5; autoTo = 12; autoAt = (12.283, -3.034, -3.008); canNear = true; fistAt = (-9.358, -0.341, -2.274);
	}
	static const double WRIST[] = { 11.58, 5.87, -1.70, 10.60, 6.90, -2.59, 9.38, 8.37, -3.89, 8.74, 9.95, -5.32, 7.98, 12.13, -7.31, 7.35, 13.69, -8.82, 7.04, 13.39, -8.87, 6.74, 10.88, -7.47, 6.57, 7.79, -5.61, 6.74, 5.87, -4.31, 8.17, 5.54, -3.33, 10.41, 5.70, -2.23, 11.58, 5.87, -1.70, 10.82, 6.85, -2.47, 9.68, 8.60, -3.90, 9.82, 9.37, -4.65, 11.77, 8.88, -4.62, 14.68, 8.34, -4.94, 18.13, 7.62, -5.90, 21.77, 6.18, -7.36, 25.43, 3.85, -8.61, 28.93, 1.33, -9.13, 31.97, -0.55, -9.04, 34.12, -1.52, -8.73, 34.52, -2.08, -7.85, 34.12, -2.32, -7.13, 34.12, -2.32, -7.13, 34.12, -2.32, -7.13, 34.12, -2.32, -7.13, 34.12, -2.32, -7.13, 34.12, -2.32, -7.13, 34.12, -2.32, -7.13, 34.12, -2.32, -7.13, 34.12, -2.32, -7.13, 34.12, -1.79, -8.21, 34.12, -0.92, -9.53, 34.12, -0.01, -10.14, 34.12, 1.32, -10.94, 34.12, 2.89, -11.86, 34.12, 4.54, -12.81, 34.12, 6.10, -13.70, 34.12, 7.42, -14.43, 34.12, 8.33, -14.94, 34.12, 8.68, -15.13 };
	override Vector3 AutoWrist(int k) { k = clamp(k, 0, autoLong - 1) * 3; return (WRIST[k], WRIST[k + 1], WRIST[k + 2]); }
	States
	{
	Spawn:
		WF5P A -1;
		Stop;
	Select:
		WF5G A 1 A_Up();
		Loop;
	Deselect:
		WF5G A 0;
	Lower:
		WF5G A 1 A_Down();
		Loop;
	Ready:
		WF5G A 1 A_GunReady();
		Loop;
	Fire:
		TNT1 A 0 A_JumpIf(invoker.chargeTics == 0, "Shoot");
	Build:
		WF5G A 1 { A_Build(); A_Tend(); }
		Loop;
	Gather:                                               // held, and let go (feeds.zs)
		WF5G A 1 { A_Gather(); A_Tend(); }
		Loop;
	Shoot:
		WF5G A 1 { A_Shoot(); A_Tend(); }
		WF5G AAAAAAAAAAAAAAAAAAAAAAAAA 1 A_Rest();
	Rested:
		TNT1 A 0 A_JumpIf(invoker.restMore-- > 0, "RestMore");
		TNT1 A 0 { if (invoker.full) A_ReFire(); }           // still held: on to Hold, which fires again
		TNT1 A 0 A_JumpIf(invoker.full, "Ready");             // let go
		Goto Wait1;
	RestMore:                                             // a barrel that shoots slower (mounts.py, tics)
		WF5G A 1 A_Rest();
		Goto Rested;
	Hold:
		TNT1 A 0 A_JumpIf(invoker.full, "Fire");
	Wait1:                                                // one shot a pull
		WF5G A 1 A_Tend();
		TNT1 A 0 A_ReFire();
		Goto Ready;
	Dry:
		WF5G AAAA 1 A_Tend();
	DryHold:
		WF5G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Fires(), "DryHold");
		Goto Ready;
	AltFire:
		WF5G A 1 { A_Selector(); A_Tend(); }
	AltWait:
		WF5G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Alts(), "AltWait");
		Goto Ready;
	Reload:                                               // the button is read in Tend
		WF5G A 1 A_Tend();
		Goto Ready;
	PartHand:     WF5H A -1; Stop;                        // with the avatar's body on, its gauntlets: gun.zs, Layers
	Names:        WF5Y ABCD 0; WF5N ABCDEFGH 0; Stop;
	PartMag:      WF5M A -1; Stop;
	PartBolt:     WF5B A -1; Stop;
	PartRack:     WF5C A -1; Stop;
	PartTrigger:  WF5T A -1; Stop;
	PartSelector: WF5S A -1; Stop;
	PartOff:      WF5O A -1; Stop;
	PartGlass:    WF5L A -1 Bright; Stop;
	PartFlash:    WF5F A -1 Bright; Stop;
	PartHeat:     WF5Q A -1 Bright; Stop;
	PartSpin:     WF5R A -1; Stop;
	PartTube:     WF5A A -1; Stop;                        // what is in its tube, a frame a shell gone
	PartLent:     WF5W A -1; Stop;                        // another gun's magazine in this hand (a second gun's: gun.zs, Lending)
	PartLever:    WF5Z A -1; Stop;                        // hammer, slide stop, magazine button
	PartHull:     WF5I A -1; Stop;                        // the empty in its chamber
	Names:
		WF5X A 0; WF5K A 0; WF5J A 0; WF5A BCDEFGH 0; WF5Z BCDEFGH 0; WF5C B 0; WF5G B 0; WF5Q B 0; WF5H B 0; WF5T B 0; WF5S B 0; WF5O B 0; WF5F BC 0; WF5R BCD 0; WF5U ABCDEFGHIJKLMNOP 0; WF5V ABCDEFGHIJKLMNOP 0; WF5W ABCDEFGHIJKLMNOP 0;
		Stop;
	}
}
class WOSF_RiotMag : WOSF_DroppedMag { Default { BounceSound "wosf/riot/magdrop"; } override void BeginPlay() { Super.BeginPlay(); thick = 1.00; } States { Spawn: WF5D A 0; Goto Super::Spawn; } }
class WOSF_RiotCasing : WOSF_Casing { Default { BounceSound "wosf/riot/case"; } override void BeginPlay() { Super.BeginPlay(); thick = 1.06; } States { Spawn: WF5E A 0; Goto Super::Spawn; } }
