// Written by forge2/gun.py from the design: do not edit. Controller frame, cm: x along the aim, y left, z up.
class WOSF_Colt : WOSF_Gun
{
	Default
	{
		Tag "1911";
		Inventory.PickupMessage "You got the 1911!";
		Inventory.PickupSound "wosf/colt/up";
		Weapon.UpSound "wosf/colt/up";
		Weapon.SlotNumber 2;
		Weapon.SelectionOrder 1911;
		Weapon.AmmoType "WOSF_Bullets";
		Weapon.AmmoGive 4;
		Obituary "%o was cut down by %k's 1911.";
	}
	override void Fit()
	{
		kin = "wosf_Colt";
		code = "WF3"; snd = "wosf/colt/"; feeds = "WOSF_Bullets"; grip = "colt";
		loading = MAGAZINE; works = SLIDE; modes = FULLAUTO;
		ownSpares = true;                                        // two spare magazines come with it, whatever Extra Spare Ammo says: nothing else gives its rounds
		clipSize = 7; shotDamage = 18; pellets = 1; grabs = 2;
		spreadOne = 1.000; spreadTwo = 0.450; zeroCm = 2000.0; kickCm = 1.50; kickDeg = 5.50;
		rackCm = 4.70; boltCm = 4.70; pullHeft = 0.22;
		muzzleAt = (17.603, 0.000, 2.810);
		portAt = (3.525, -0.600, 3.810);
		sightAt = (-2.461, 0.000, 4.570);
		knobAt = (-1.575, 0.000, 3.110);
		wellAt = (-3.275, 0.000, -9.690);
		hingeAt = (0.000, 0.000, 0.000);
		heldTopAt = (-1.019, -0.446, 3.583);
		heldAxis = (0.185, -0.008, 0.983);
		magTopAt = (0.125, 0.000, 1.210);
		magWay = (-0.287, 0.000, -0.958);
		magGrabAt = (-2.675, 0.000, -5.990);
		restTics = 8;
		frontHand = (-0.575, 0.000, -5.190);
		perShot = 1; chargeTics = 0; wideDeg = 4.000; highDeg = 4.000; dice = true;
		bareFist = false;
		trick = 'twirl'; smokes = true; trigAt = (3.475, 0.000, -0.990);
		boom = 3;
		loud = ",,";
		doom2s = ",,";
		mountAt[7] = (16.983, 0.000, 2.810); mountSize[7] = 1; mountOn[7] = 0;
		mountJoint[7] = "thread"; mountTakes[7] = "";
		comes[7] = 'WOSF_ColtBarrel';
		touchAt[7] = (0.591, -0.000, 0.000);
		mountAt[8] = (7.835, 0.000, 0.467); mountSize[8] = 1; mountOn[8] = 0;
		comes[8] = 'WOSF_ColtFront';
		touchAt[8] = (2.434, -0.000, -0.121);
		mountAt[4] = (-5.623, 0.000, -8.657); mountSize[4] = 1; mountOn[4] = 0;
		comes[4] = 'WOSF_ColtStock';
		touchAt[4] = (-0.607, -0.000, -0.021);
		mountAt[1] = (-2.461, 0.000, 4.042); mountSize[1] = 1; mountOn[1] = 1;
		mountJoint[1] = "slide"; mountTakes[1] = ",:0.000 0.000 0.000 0,";
		comes[1] = 'WOSF_ColtSight';
		touchAt[1] = (-0.006, 0.000, 0.201);
		mountAt[5] = (-3.275, 0.000, -10.500); mountSize[5] = 1; mountOn[5] = 2;
		touchAt[5] = (-0.867, -0.000, -1.772);
		twinKind = 'WOSF_ColtTwin'; pair = true; tubes = 1; tubeBy = 0; marks = 0; hasHull = false;
		hasSuited = false;
		hasLever = true; hasSafe = true;
		stack = 7;
		counts = 0;
		hasSpin = false; hasHeat = false; hasMag = true; hasBolt = false; hasRack = true; hasTrig = true; hasSel = false; hasGlass = false; hasOff = true; hasOver = true; hasPull = true;
		casingKind = 'WOSF_ColtCasing'; magKind = 'WOSF_ColtMag'; puffKind = 'BulletPuff'; missileKind = 'None';
		flashColor = Color(255, 165, 60);
		autoLong = 68; autoShort = 57; autoFrom = 0; autoTo = 0; autoAt = (-9.584, 5.784, -34.418); canNear = true; fistAt = (-3.451, -8.398, -5.319);
	}
	static const double WRIST[] = { -12.45, 14.29, -33.48, -12.60, 14.22, -33.80, -13.00, 14.04, -34.63, -13.55, 13.76, -35.77, -14.17, 13.42, -37.02, -14.75, 13.05, -38.19, -15.21, 12.66, -39.08, -15.45, 12.29, -39.48, -15.45, 11.58, -39.28, -15.29, 10.36, -38.58, -15.03, 9.01, -37.59, -14.73, 7.87, -36.49, -14.45, 7.29, -35.48, -14.32, 7.29, -35.06, -13.97, 7.29, -33.89, -13.44, 7.29, -32.13, -12.78, 7.29, -29.92, -12.03, 7.29, -27.41, -11.24, 7.29, -24.75, -10.44, 7.29, -22.10, -9.69, 7.29, -19.59, -9.03, 7.29, -17.38, -8.50, 7.29, -15.61, -8.15, 7.29, -14.45, -8.03, 7.29, -14.02, -8.84, 9.78, -15.64, -7.51, 4.87, -19.12, -6.66, 1.37, -18.28, -6.15, 1.37, -16.56, -5.63, 1.37, -14.83, -5.48, 1.11, -15.37, -5.72, 1.37, -15.12, -6.77, 3.26, -11.57, -8.48, 6.22, -6.20, -10.68, 9.27, -0.19, -12.63, 11.79, 5.31, -13.62, 13.08, 8.46, -13.69, 12.18, 8.79, -13.32, 9.75, 7.67, -12.85, 7.24, 6.19, -12.62, 6.08, 5.46, -12.62, 6.08, 5.46, -12.62, 6.08, 5.46, -12.62, 6.08, 5.46, -12.62, 6.08, 5.46, -12.62, 6.08, 5.46, -13.32, 6.72, 6.15, -14.02, 7.68, 6.66, -13.97, 8.55, 6.07, -13.84, 9.78, 5.16, -13.65, 11.25, 4.02, -13.43, 12.83, 2.77, -13.20, 14.39, 1.50, -12.98, 15.82, 0.33, -12.79, 16.99, -0.64, -12.67, 17.79, -1.30, -12.62, 18.08, -1.54, -5.72, 1.37, -15.12, -5.90, 1.69, -15.98, -6.25, 2.45, -17.42, -6.49, 3.37, -17.71, -6.59, 4.78, -16.16, -6.68, 6.93, -13.67, -6.86, 9.41, -10.72, -7.23, 11.83, -7.59, -7.63, 13.94, -4.61, -7.86, 15.48, -2.39, -7.92, 16.08, -1.54 };
	override Vector3 AutoWrist(int k) { k = clamp(k, 0, autoLong - 1) * 3; return (WRIST[k], WRIST[k + 1], WRIST[k + 2]); }
	States
	{
	Spawn:
		WF3P A -1;
		Stop;
	Select:
		WF3G A 1 A_Up();
		Loop;
	Deselect:
		WF3G A 0;
	Lower:
		WF3G A 1 A_Down();
		Loop;
	Ready:
		WF3G A 1 A_GunReady();
		Loop;
	Fire:
		TNT1 A 0 A_JumpIf(invoker.chargeTics == 0, "Shoot");
	Build:
		WF3G A 1 { A_Build(); A_Tend(); }
		Loop;
	Gather:                                               // held, and let go (feeds.zs)
		WF3G A 1 { A_Gather(); A_Tend(); }
		Loop;
	Shoot:
		WF3G A 1 { A_Shoot(); A_Tend(); }
		WF3G AAAAAAAA 1 A_Rest();
	Rested:
		TNT1 A 0 A_JumpIf(invoker.restMore-- > 0, "RestMore");
		TNT1 A 0 { if (invoker.full) A_ReFire(); }           // still held: on to Hold, which fires again
		TNT1 A 0 A_JumpIf(invoker.full, "Ready");             // let go
		Goto Wait1;
	RestMore:                                             // a barrel that shoots slower (mounts.py, tics)
		WF3G A 1 A_Rest();
		Goto Rested;
	Hold:
		TNT1 A 0 A_JumpIf(invoker.full, "Fire");
	Wait1:                                                // one shot a pull
		WF3G A 1 A_Tend();
		TNT1 A 0 A_ReFire();
		Goto Ready;
	Dry:
		WF3G AAAA 1 A_Tend();
	DryHold:
		WF3G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Fires(), "DryHold");
		Goto Ready;
	AltFire:
		WF3G A 1 { A_Selector(); A_Tend(); }
	AltWait:
		WF3G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Alts(), "AltWait");
		Goto Ready;
	Reload:                                               // the button is read in Tend
		WF3G A 1 A_Tend();
		Goto Ready;
	PartHand:     WF3H A -1; Stop;                        // with the avatar's body on, its gauntlets: gun.zs, Layers
	Names:        WF3Y ABCD 0; WF3N ABCDEFGH 0; Stop;
	PartMag:      WF3M A -1; Stop;
	PartBolt:     WF3B A -1; Stop;
	PartRack:     WF3C A -1; Stop;
	PartTrigger:  WF3T A -1; Stop;
	PartSelector: WF3S A -1; Stop;
	PartOff:      WF3O A -1; Stop;
	PartGlass:    WF3L A -1 Bright; Stop;
	PartFlash:    WF3F A -1 Bright; Stop;
	PartHeat:     WF3Q A -1 Bright; Stop;
	PartSpin:     WF3R A -1; Stop;
	PartTube:     WF3A A -1; Stop;                        // what is in its tube, a frame a shell gone
	PartLent:     WF3W A -1; Stop;                        // another gun's magazine in this hand (a second gun's: gun.zs, Lending)
	PartLever:    WF3Z A -1; Stop;                        // hammer, slide stop, magazine button
	PartHull:     WF3I A -1; Stop;                        // the empty in its chamber
	Names:
		WF3X A 0; WF3K A 0; WF3J A 0; WF3A BCDEFGH 0; WF3Z BCDEFGH 0; WF3C B 0; WF3G B 0; WF3Q B 0; WF3H B 0; WF3T B 0; WF3S B 0; WF3O B 0; WF3F BC 0; WF3R BCD 0; WF3U ABCDEFGHIJKLMNOP 0; WF3V ABCDEFGHIJKLMNOP 0; WF3W ABCDEFGHIJKLMNOP 0;
		Stop;
	}
}
class WOSF_ColtMag : WOSF_DroppedMag { Default { BounceSound "wosf/colt/magdrop"; } override void BeginPlay() { Super.BeginPlay(); thick = 1.01; } States { Spawn: WF3D A 0; Goto Super::Spawn; } }
class WOSF_ColtCasing : WOSF_Casing { Default { BounceSound "wosf/colt/case"; } override void BeginPlay() { Super.BeginPlay(); thick = 0.60; } States { Spawn: WF3E A 0; Goto Super::Spawn; } }
