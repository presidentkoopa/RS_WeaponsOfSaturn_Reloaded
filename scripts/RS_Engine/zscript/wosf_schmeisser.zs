// Written by forge2/gun.py from the design: do not edit. Controller frame, cm: x along the aim, y left, z up.
class WOSF_Schmeisser : WOSF_Gun
{
	Default
	{
		Tag "MP40";
		Inventory.PickupMessage "You got the MP40!";
		Inventory.PickupSound "wosf/schmeisser/up";
		Weapon.UpSound "wosf/schmeisser/up";
		Weapon.SlotNumber 2;
		Weapon.SelectionOrder 1200;
		Weapon.AmmoType "Clip";
		Weapon.AmmoGive 30;
		Obituary "%o was cut down by %k's MP40.";
	}
	override void Fit()
	{
		kin = "wosf_Schmeisser";
		code = "WF4"; snd = "wosf/schmeisser/"; feeds = "Clip"; grip = "schmeisser";
		loading = MAGAZINE; works = HANDLE; modes = FULLAUTO;
		clipSize = 32; shotDamage = 6; pellets = 1; grabs = 2;
		spreadOne = 1.200; spreadTwo = 0.500; zeroCm = 2000.0; kickCm = 0.80; kickDeg = 1.00;
		rackCm = 11.20; boltCm = 11.20; pullHeft = 0.30;
		muzzleAt = (59.337, 0.000, 4.844);
		portAt = (24.937, -2.500, 5.244);
		sightAt = (13.537, 0.000, 9.594);
		knobAt = (19.037, 4.000, 5.194);
		wellAt = (25.537, 0.000, -3.156);
		hingeAt = (0.000, 0.000, 0.000);
		heldTopAt = (1.179, 0.095, 12.252);
		heldAxis = (0.208, 0.000, 0.978);
		magTopAt = (25.537, 0.000, 3.494);
		magWay = (0.000, 0.000, -1.000);
		magGrabAt = (25.537, 0.000, -11.656);
		restTics = 4;
		frontHand = (37.537, 0.000, 4.444);
		Hangs(0, (19.457, 2.644, -0.426), (0.000, 0.000, 0.000), (-0.558, 0.123, -4.399), 0.00, 70.0, -1, PSP_WEAPON);
		Hangs(1, (19.657, 2.719, -0.426), (0.000, 0.000, 0.000), (0.054, 0.372, -6.098), 0.00, 70.0, -1, PSP_WEAPON);
		Hangs(2, (19.857, 2.608, -0.426), (0.000, 0.000, 0.000), (0.674, -0.026, -5.542), 0.00, 70.0, -1, PSP_WEAPON);
		perShot = 1; chargeTics = 0; wideDeg = 3.000; highDeg = 4.000; dice = true;
		bareFist = false;
		trick = 'None'; smokes = true; trigAt = (1.587, 0.000, -2.456);
		boom = 3;
		loud = ",,";
		doom2s = ",,";
		mountAt[7] = (31.537, 0.000, 4.844); mountSize[7] = 2; mountOn[7] = 0;
		comes[7] = 'WOSF_SchmeisserBarrel';
		touchAt[7] = (22.239, -0.000, 1.878);
		mountAt[8] = (31.537, 0.000, 4.844); mountSize[8] = 2; mountOn[8] = 0;
		comes[8] = 'WOSF_SchmeisserFront';
		touchAt[8] = (6.000, 0.000, -0.365);
		mountAt[4] = (-8.463, 0.000, 4.844); mountSize[4] = 2; mountOn[4] = 0;
		comes[4] = 'WOSF_SchmeisserStockFolded';
		touchAt[4] = (11.985, -0.000, -2.198);
		mountAt[1] = (14.537, 0.000, 7.464); mountSize[1] = 2; mountOn[1] = 0;
		comes[1] = 'WOSF_SchmeisserSightLeaf';
		touchAt[1] = (-0.000, -0.000, 1.215);
		twinKind = 'WOSF_SchmeisserTwin'; pair = false; tubes = 0; tubeBy = 0; marks = 0; hasHull = false;
		hasSuited = false;
		hasLever = false; hasSafe = false;
		stack = 14;
		counts = 0;
		hasSpin = false; hasHeat = false; hasMag = true; hasBolt = true; hasRack = true; hasTrig = true; hasSel = false; hasGlass = false; hasOff = true; hasOver = true; hasPull = true;
		casingKind = 'WOSF_SchmeisserCasing'; magKind = 'WOSF_SchmeisserMag'; puffKind = 'BulletPuff'; missileKind = 'None';
		flashColor = Color(255, 157, 46);
		autoLong = 54; autoShort = 43; autoFrom = 0; autoTo = 0; autoAt = (29.087, 6.230, -35.156); canNear = true; fistAt = (-3.875, -6.970, -1.651);
	}
	static const double WRIST[] = { 22.23, 12.09, -35.16, 22.07, 12.02, -35.48, 21.67, 11.84, -36.30, 21.12, 11.56, -37.44, 20.51, 11.22, -38.70, 19.92, 10.85, -39.86, 19.47, 10.46, -40.75, 19.23, 10.09, -41.16, 19.26, 9.38, -40.95, 19.49, 8.17, -40.27, 19.80, 6.81, -39.28, 20.08, 5.67, -38.18, 20.23, 5.09, -37.16, 20.23, 5.09, -36.72, 20.23, 5.09, -35.50, 20.23, 5.09, -33.66, 20.23, 5.09, -31.35, 20.23, 5.09, -28.73, 20.23, 5.09, -25.96, 20.23, 5.09, -23.18, 20.23, 5.09, -20.56, 20.23, 5.09, -18.26, 20.23, 5.09, -16.42, 20.23, 5.09, -15.20, 20.23, 5.09, -14.76, 19.64, 7.59, -16.06, 22.93, 4.96, -25.49, 24.34, 1.85, -27.73, 24.34, 1.85, -25.93, 24.34, 1.85, -24.13, 24.34, 1.80, -24.09, 24.34, 1.85, -24.43, 24.18, 2.54, -25.60, 24.34, 3.35, -26.13, 25.24, 3.97, -24.77, 26.48, 4.75, -22.87, 27.88, 5.54, -20.73, 29.36, 6.19, -18.51, 30.85, 6.65, -16.25, 32.27, 6.95, -14.05, 33.51, 7.21, -12.11, 34.38, 7.48, -10.71, 34.71, 7.64, -10.17, 24.34, 1.85, -24.43, 24.18, 2.24, -25.35, 24.03, 3.07, -26.88, 24.34, 3.85, -27.13, 25.48, 4.68, -25.44, 27.14, 5.78, -22.91, 29.03, 6.78, -20.06, 30.97, 7.48, -17.10, 32.79, 7.95, -14.27, 34.16, 8.38, -12.07, 34.71, 8.64, -11.17 };
	override Vector3 AutoWrist(int k) { k = clamp(k, 0, autoLong - 1) * 3; return (WRIST[k], WRIST[k + 1], WRIST[k + 2]); }
	States
	{
	Spawn:
		WF4P A -1;
		Stop;
	Select:
		WF4G A 1 A_Up();
		Loop;
	Deselect:
		WF4G A 0;
	Lower:
		WF4G A 1 A_Down();
		Loop;
	Ready:
		WF4G A 1 A_GunReady();
		Loop;
	Fire:
		TNT1 A 0 A_JumpIf(invoker.chargeTics == 0, "Shoot");
	Build:
		WF4G A 1 { A_Build(); A_Tend(); }
		Loop;
	Gather:                                               // held, and let go (feeds.zs)
		WF4G A 1 { A_Gather(); A_Tend(); }
		Loop;
	Shoot:
		WF4G A 1 { A_Shoot(); A_Tend(); }
		WF4G AAAA 1 A_Rest();
	Rested:
		TNT1 A 0 A_JumpIf(invoker.restMore-- > 0, "RestMore");
		TNT1 A 0 { if (invoker.full) A_ReFire(); }           // still held: on to Hold, which fires again
		TNT1 A 0 A_JumpIf(invoker.full, "Ready");             // let go
		Goto Wait1;
	RestMore:                                             // a barrel that shoots slower (mounts.py, tics)
		WF4G A 1 A_Rest();
		Goto Rested;
	Hold:
		TNT1 A 0 A_JumpIf(invoker.full, "Fire");
	Wait1:                                                // one shot a pull
		WF4G A 1 A_Tend();
		TNT1 A 0 A_ReFire();
		Goto Ready;
	Dry:
		WF4G AAAA 1 A_Tend();
	DryHold:
		WF4G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Fires(), "DryHold");
		Goto Ready;
	AltFire:
		WF4G A 1 { A_Selector(); A_Tend(); }
	AltWait:
		WF4G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Alts(), "AltWait");
		Goto Ready;
	Reload:                                               // the button is read in Tend
		WF4G A 1 A_Tend();
		Goto Ready;
	PartHand:     WF4H A -1; Stop;                        // with the avatar's body on, its gauntlets: gun.zs, Layers
	Names:        WF4Y ABCD 0; WF4N ABCDEFGH 0; Stop;
	PartMag:      WF4M A -1; Stop;
	PartBolt:     WF4B A -1; Stop;
	PartRack:     WF4C A -1; Stop;
	PartTrigger:  WF4T A -1; Stop;
	PartSelector: WF4S A -1; Stop;
	PartOff:      WF4O A -1; Stop;
	PartGlass:    WF4L A -1 Bright; Stop;
	PartFlash:    WF4F A -1 Bright; Stop;
	PartHeat:     WF4Q A -1 Bright; Stop;
	PartSpin:     WF4R A -1; Stop;
	PartTube:     WF4A A -1; Stop;                        // what is in its tube, a frame a shell gone
	PartLent:     WF4W A -1; Stop;                        // another gun's magazine in this hand (a second gun's: gun.zs, Lending)
	PartLever:    WF4Z A -1; Stop;                        // hammer, slide stop, magazine button
	PartHull:     WF4I A -1; Stop;                        // the empty in its chamber
	Names:
		WF4X A 0; WF4K A 0; WF4J A 0; WF4A BCDEFGH 0; WF4Z BCDEFGH 0; WF4C B 0; WF4G B 0; WF4Q B 0; WF4H B 0; WF4T B 0; WF4S B 0; WF4O B 0; WF4F BC 0; WF4R BCD 0; WF4U ABCDEFGHIJKLMNOP 0; WF4V ABCDEFGHIJKLMNOP 0; WF4W ABCDEFGHIJKLMNOP 0;
		Stop;
	}
}
class WOSF_SchmeisserMag : WOSF_DroppedMag { Default { BounceSound "wosf/schmeisser/magdrop"; } override void BeginPlay() { Super.BeginPlay(); thick = 1.46; } States { Spawn: WF4D A 0; Goto Super::Spawn; } }
class WOSF_SchmeisserCasing : WOSF_Casing { Default { BounceSound "wosf/schmeisser/case"; } override void BeginPlay() { Super.BeginPlay(); thick = 0.56; } States { Spawn: WF4E A 0; Goto Super::Spawn; } }
