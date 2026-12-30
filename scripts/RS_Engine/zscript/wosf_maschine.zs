// Written by forge2/gun.py from the design: do not edit. Controller frame, cm: x along the aim, y left, z up.
class WOSF_Maschine : WOSF_Gun
{
	Default
	{
		Tag "Maschine Rifle";
		Inventory.PickupMessage "You got the Maschine Rifle!";
		Inventory.PickupSound "wosf/maschine/up";
		Weapon.UpSound "wosf/maschine/up";
		Weapon.SlotNumber 4;
		Weapon.SelectionOrder 500;
		Weapon.AmmoType "WOSF_RifleAmmo";
		Weapon.AmmoGive 15;
		Obituary "%o was cut down by %k's Maschine Rifle.";
	}
	override void Fit()
	{
		kin = "wosf_Maschine";
		code = "WF7"; snd = "wosf/maschine/"; feeds = "WOSF_RifleAmmo"; grip = "maschine";
		loading = MAGAZINE; works = HANDLE; modes = FULLAUTO;
		clipSize = 30; shotDamage = 7; pellets = 1; grabs = 2;
		spreadOne = 1.100; spreadTwo = 0.350; zeroCm = 2000.0; kickCm = 1.20; kickDeg = 1.40;
		rackCm = 9.00; boltCm = 9.00; pullHeft = 0.35;
		muzzleAt = (72.168, 0.000, 6.846);
		portAt = (27.568, -2.800, 7.046);
		sightAt = (-4.132, 0.000, 14.446);
		knobAt = (22.068, 3.600, 7.446);
		wellAt = (27.568, 0.000, -1.954);
		hingeAt = (0.000, 0.000, 0.000);
		heldTopAt = (2.496, 0.930, 11.697);
		heldAxis = (0.206, -0.001, 0.979);
		magTopAt = (27.568, 0.000, 4.946);
		magWay = (0.183, 0.000, -0.983);
		magGrabAt = (29.068, 0.000, -9.654);
		restTics = 4;
		frontHand = (42.168, 0.000, 0.846);
		Hangs(0, (33.568, 3.114, 5.026), (0.000, 0.000, 0.000), (-0.001, 0.129, -5.221), 0.00, 80.0, -1, PSP_WEAPON);
		Hangs(1, (33.568, 3.114, 2.526), (0.000, 0.000, 0.000), (0.152, 0.538, -2.848), 0.00, 60.0, 0, PSP_WEAPON);
		perShot = 1; chargeTics = 0; wideDeg = 3.000; highDeg = 3.000; dice = true;
		bareFist = false;
		trick = 'None'; smokes = true; trigAt = (4.618, 0.000, -1.354);
		boom = 3;
		loud = ",,";
		doom2s = ",,";
		mountAt[7] = (35.168, 0.000, 6.846); mountSize[7] = 2; mountOn[7] = 0;
		comes[7] = 'WOSF_MaschineBarrel';
		touchAt[7] = (29.600, 0.000, 3.095);
		mountAt[8] = (35.168, 0.000, 6.846); mountSize[8] = 2; mountOn[8] = 0;
		comes[8] = 'WOSF_MaschineFront';
		touchAt[8] = (11.200, -0.000, -4.131);
		mountAt[4] = (-8.832, 0.000, 6.846); mountSize[4] = 2; mountOn[4] = 0;
		comes[4] = 'WOSF_MaschineStock';
		touchAt[4] = (-12.481, -0.001, -3.795);
		mountAt[1] = (-0.632, 0.000, 9.746); mountSize[1] = 2; mountOn[1] = 0;
		comes[1] = 'WOSF_MaschineSight';
		touchAt[1] = (9.092, -0.000, 2.927);
		twinKind = 'WOSF_MaschineTwin'; pair = false; tubes = 0; tubeBy = 0; marks = 0; hasHull = false;
		hasSuited = false;
		hasLever = false; hasSafe = false;
		stack = 14;
		counts = 0;
		hasSpin = false; hasHeat = false; hasMag = true; hasBolt = true; hasRack = true; hasTrig = true; hasSel = false; hasGlass = false; hasOff = true; hasOver = true; hasPull = true;
		casingKind = 'WOSF_MaschineCasing'; magKind = 'WOSF_MaschineMag'; puffKind = 'BulletPuff'; missileKind = 'None';
		flashColor = Color(255, 157, 46);
		autoLong = 54; autoShort = 43; autoFrom = 0; autoTo = 0; autoAt = (36.734, 6.915, -35.335); canNear = true; fistAt = (-7.813, -5.707, -3.369);
	}
	static const double WRIST[] = { 28.42, 10.08, -36.86, 28.27, 10.01, -37.18, 27.87, 9.82, -38.01, 27.31, 9.55, -39.15, 26.70, 9.21, -40.40, 26.12, 8.83, -41.57, 25.66, 8.45, -42.46, 25.42, 8.08, -42.86, 25.48, 7.36, -42.66, 25.75, 6.15, -41.97, 26.10, 4.80, -40.98, 26.37, 3.65, -39.88, 26.42, 3.08, -38.86, 26.34, 3.08, -38.43, 26.12, 3.08, -37.23, 25.78, 3.08, -35.42, 25.36, 3.08, -33.15, 24.88, 3.08, -30.58, 24.37, 3.08, -27.85, 23.86, 3.08, -25.12, 23.38, 3.08, -22.55, 22.96, 3.08, -20.28, 22.63, 3.08, -18.47, 22.40, 3.08, -17.27, 22.32, 3.08, -16.84, 21.71, 5.57, -18.22, 28.78, 4.83, -24.80, 32.01, 2.17, -26.26, 31.68, 2.17, -24.49, 31.35, 2.17, -22.72, 31.34, 2.11, -22.67, 31.40, 2.17, -23.01, 31.46, 2.88, -24.11, 31.71, 3.67, -24.69, 32.33, 4.15, -23.64, 33.16, 4.75, -22.22, 34.06, 5.31, -20.69, 34.98, 5.72, -19.11, 35.88, 5.91, -17.48, 36.73, 5.96, -15.84, 37.49, 6.02, -14.36, 38.04, 6.16, -13.26, 38.26, 6.26, -12.83, 31.40, 2.17, -23.01, 31.42, 2.58, -23.87, 31.55, 3.43, -25.31, 31.90, 4.17, -25.67, 32.66, 4.83, -24.38, 33.73, 5.67, -22.54, 34.87, 6.36, -20.52, 36.01, 6.71, -18.38, 37.08, 6.88, -16.25, 37.91, 7.08, -14.54, 38.26, 7.26, -13.83 };
	override Vector3 AutoWrist(int k) { k = clamp(k, 0, autoLong - 1) * 3; return (WRIST[k], WRIST[k + 1], WRIST[k + 2]); }
	States
	{
	Spawn:
		WF7P A -1;
		Stop;
	Select:
		WF7G A 1 A_Up();
		Loop;
	Deselect:
		WF7G A 0;
	Lower:
		WF7G A 1 A_Down();
		Loop;
	Ready:
		WF7G A 1 A_GunReady();
		Loop;
	Fire:
		TNT1 A 0 A_JumpIf(invoker.chargeTics == 0, "Shoot");
	Build:
		WF7G A 1 { A_Build(); A_Tend(); }
		Loop;
	Gather:                                               // held, and let go (feeds.zs)
		WF7G A 1 { A_Gather(); A_Tend(); }
		Loop;
	Shoot:
		WF7G A 1 { A_Shoot(); A_Tend(); }
		WF7G AAAA 1 A_Rest();
	Rested:
		TNT1 A 0 A_JumpIf(invoker.restMore-- > 0, "RestMore");
		TNT1 A 0 { if (invoker.full) A_ReFire(); }           // still held: on to Hold, which fires again
		TNT1 A 0 A_JumpIf(invoker.full, "Ready");             // let go
		Goto Wait1;
	RestMore:                                             // a barrel that shoots slower (mounts.py, tics)
		WF7G A 1 A_Rest();
		Goto Rested;
	Hold:
		TNT1 A 0 A_JumpIf(invoker.full, "Fire");
	Wait1:                                                // one shot a pull
		WF7G A 1 A_Tend();
		TNT1 A 0 A_ReFire();
		Goto Ready;
	Dry:
		WF7G AAAA 1 A_Tend();
	DryHold:
		WF7G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Fires(), "DryHold");
		Goto Ready;
	AltFire:
		WF7G A 1 { A_Selector(); A_Tend(); }
	AltWait:
		WF7G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Alts(), "AltWait");
		Goto Ready;
	Reload:                                               // the button is read in Tend
		WF7G A 1 A_Tend();
		Goto Ready;
	PartHand:     WF7H A -1; Stop;                        // with the avatar's body on, its gauntlets: gun.zs, Layers
	Names:        WF7Y ABCD 0; WF7N ABCDEFGH 0; Stop;
	PartMag:      WF7M A -1; Stop;
	PartBolt:     WF7B A -1; Stop;
	PartRack:     WF7C A -1; Stop;
	PartTrigger:  WF7T A -1; Stop;
	PartSelector: WF7S A -1; Stop;
	PartOff:      WF7O A -1; Stop;
	PartGlass:    WF7L A -1 Bright; Stop;
	PartFlash:    WF7F A -1 Bright; Stop;
	PartHeat:     WF7Q A -1 Bright; Stop;
	PartSpin:     WF7R A -1; Stop;
	PartTube:     WF7A A -1; Stop;                        // what is in its tube, a frame a shell gone
	PartLent:     WF7W A -1; Stop;                        // another gun's magazine in this hand (a second gun's: gun.zs, Lending)
	PartLever:    WF7Z A -1; Stop;                        // hammer, slide stop, magazine button
	PartHull:     WF7I A -1; Stop;                        // the empty in its chamber
	Names:
		WF7X A 0; WF7K A 0; WF7J A 0; WF7A BCDEFGH 0; WF7Z BCDEFGH 0; WF7C B 0; WF7G B 0; WF7Q B 0; WF7H B 0; WF7T B 0; WF7S B 0; WF7O B 0; WF7F BC 0; WF7R BCD 0; WF7U ABCDEFGHIJKLMNOP 0; WF7V ABCDEFGHIJKLMNOP 0; WF7W ABCDEFGHIJKLMNOP 0;
		Stop;
	}
}
class WOSF_MaschineMag : WOSF_DroppedMag { Default { BounceSound "wosf/maschine/magdrop"; } override void BeginPlay() { Super.BeginPlay(); thick = 1.62; } States { Spawn: WF7D A 0; Goto Super::Spawn; } }
class WOSF_MaschineCasing : WOSF_Casing { Default { BounceSound "wosf/maschine/case"; } override void BeginPlay() { Super.BeginPlay(); thick = 0.62; } States { Spawn: WF7E A 0; Goto Super::Spawn; } }
