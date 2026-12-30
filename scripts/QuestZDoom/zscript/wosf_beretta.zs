// Written by forge2/gun.py from the design: do not edit. Controller frame, cm: x along the aim, y left, z up.
class WOSF_Beretta : WOSF_Gun replaces Pistol
{
	Default
	{
		Tag "Beretta";
		Inventory.PickupMessage "You got the Beretta!";
		Inventory.PickupSound "wosf/beretta/up";
		Weapon.UpSound "wosf/beretta/up";
		Weapon.SlotNumber 2;
		Weapon.SelectionOrder 2000;
		Weapon.AmmoType "Clip";
		Weapon.AmmoGive 12;
		Obituary "%o was cut down by %k's Beretta.";
	}
	override void Fit()
	{
		kin = "wosf_Beretta";
		code = "WF2"; snd = "wosf/beretta/"; feeds = "Clip"; grip = "beretta";
		loading = MAGAZINE; works = SLIDE; modes = FULLAUTO;
		clipSize = 10; shotDamage = 6; pellets = 1; grabs = 2;
		spreadOne = 1.000; spreadTwo = 0.500; zeroCm = 2000.0; kickCm = 1.00; kickDeg = 4.00;
		rackCm = 4.40; boltCm = 4.40; pullHeft = 0.15;
		muzzleAt = (15.968, 0.000, 2.718);
		portAt = (4.436, -0.500, 3.718);
		sightAt = (-2.648, 0.000, 4.507);
		knobAt = (-2.564, 0.000, 3.218);
		wellAt = (-2.664, 0.000, -9.482);
		hingeAt = (0.000, 0.000, 0.000);
		heldTopAt = (-2.248, -0.642, 2.117);
		heldAxis = (0.100, -0.051, 0.994);
		magTopAt = (-1.564, 0.000, 1.418);
		magWay = (-0.102, 0.000, -0.995);
		magGrabAt = (-2.264, 0.000, -5.882);
		restTics = 9;
		frontHand = (-0.164, 0.000, -5.182);
		perShot = 1; chargeTics = 0; wideDeg = 3.000; highDeg = 3.000; dice = true;
		bareFist = false;
		trick = 'twirl'; smokes = true; trigAt = (3.886, 0.000, -1.182);
		boom = 0;
		loud = ",,";
		doom2s = ",,";
		mountAt[7] = (15.348, 0.000, 2.718); mountSize[7] = 1; mountOn[7] = 0;
		mountJoint[7] = "thread"; mountTakes[7] = "";
		comes[7] = 'WOSF_BerettaBarrel';
		touchAt[7] = (1.245, 0.000, 0.000);
		mountAt[8] = (10.248, 0.000, 0.222); mountSize[8] = 1; mountOn[8] = 0;
		comes[8] = 'WOSF_BerettaFront';
		touchAt[8] = (2.757, 0.000, -0.168);
		mountAt[4] = (-4.738, 0.000, -8.514); mountSize[4] = 1; mountOn[4] = 0;
		comes[4] = 'WOSF_BerettaStock';
		touchAt[4] = (-0.439, -0.000, -0.021);
		mountAt[1] = (-2.648, 0.000, 3.945); mountSize[1] = 1; mountOn[1] = 1;
		mountJoint[1] = "slide"; mountTakes[1] = ",:0.000 0.000 0.000 0,";
		comes[1] = 'WOSF_BerettaSight';
		touchAt[1] = (-0.004, 0.000, 0.252);
		mountAt[5] = (-2.492, 0.000, -10.282); mountSize[5] = 1; mountOn[5] = 2;
		touchAt[5] = (-0.654, 0.000, -2.141);
		twinKind = 'WOSF_BerettaTwin'; pair = true; tubes = 1; tubeBy = 0; marks = 0; hasHull = false;
		hasSuited = false;
		hasLever = true; hasSafe = true;
		stack = 10;
		counts = 0;
		hasSpin = false; hasHeat = false; hasMag = true; hasBolt = false; hasRack = true; hasTrig = true; hasSel = false; hasGlass = false; hasOff = true; hasOver = true; hasPull = true;
		casingKind = 'WOSF_BerettaCasing'; magKind = 'WOSF_BerettaMag'; puffKind = 'BulletPuff'; missileKind = 'None';
		flashColor = Color(255, 165, 60);
		autoLong = 68; autoShort = 57; autoFrom = 0; autoTo = 0; autoAt = (-2.596, 6.358, -32.556); canNear = true; fistAt = (-9.693, -4.728, -2.203);
	}
	static const double WRIST[] = { -11.25, 8.00, -30.59, -11.40, 7.94, -30.91, -11.80, 7.75, -31.74, -12.36, 7.47, -32.88, -12.97, 7.14, -34.13, -13.55, 6.76, -35.30, -14.01, 6.37, -36.19, -14.25, 6.00, -36.59, -14.23, 5.29, -36.39, -14.02, 4.08, -35.70, -13.73, 2.72, -34.72, -13.44, 1.58, -33.62, -13.25, 1.00, -32.59, -13.20, 1.00, -32.16, -13.08, 1.00, -30.94, -12.89, 1.00, -29.11, -12.66, 1.00, -26.82, -12.39, 1.00, -24.21, -12.11, 1.00, -21.45, -11.82, 1.00, -18.69, -11.56, 1.00, -16.09, -11.32, 1.00, -13.79, -11.13, 1.00, -11.96, -11.01, 1.00, -10.75, -10.96, 1.00, -10.31, -11.75, 3.47, -11.82, -7.37, 4.22, -17.19, -4.70, 1.68, -18.39, -4.52, 1.68, -16.60, -4.33, 1.68, -14.81, -4.14, 1.42, -15.34, -4.36, 1.68, -15.11, -5.70, 3.58, -11.69, -7.85, 6.56, -6.53, -10.58, 9.62, -0.74, -13.00, 12.16, 4.59, -14.26, 13.45, 7.64, -14.41, 12.55, 7.94, -14.03, 10.13, 6.82, -13.51, 7.61, 5.36, -13.26, 6.45, 4.64, -13.26, 6.45, 4.64, -13.26, 6.45, 4.64, -13.26, 6.45, 4.64, -13.26, 6.45, 4.64, -13.26, 6.45, 4.64, -13.96, 7.09, 5.33, -14.66, 8.05, 5.84, -14.61, 8.92, 5.25, -14.48, 10.15, 4.34, -14.29, 11.62, 3.20, -14.07, 13.19, 1.95, -13.84, 14.76, 0.68, -13.62, 16.19, -0.49, -13.43, 17.36, -1.46, -13.30, 18.16, -2.12, -13.26, 18.45, -2.36, -4.36, 1.68, -15.11, -4.39, 1.99, -15.99, -4.47, 2.75, -17.46, -4.64, 3.68, -17.80, -4.99, 5.09, -16.33, -5.50, 7.26, -13.96, -6.22, 9.75, -11.17, -7.15, 12.18, -8.19, -8.06, 14.29, -5.33, -8.66, 15.84, -3.18, -8.86, 16.45, -2.36 };
	override Vector3 AutoWrist(int k) { k = clamp(k, 0, autoLong - 1) * 3; return (WRIST[k], WRIST[k + 1], WRIST[k + 2]); }
	States
	{
	Spawn:
		WF2P A -1;
		Stop;
	Select:
		WF2G A 1 A_Up();
		Loop;
	Deselect:
		WF2G A 0;
	Lower:
		WF2G A 1 A_Down();
		Loop;
	Ready:
		WF2G A 1 A_GunReady();
		Loop;
	Fire:
		TNT1 A 0 A_JumpIf(invoker.chargeTics == 0, "Shoot");
	Build:
		WF2G A 1 { A_Build(); A_Tend(); }
		Loop;
	Gather:                                               // held, and let go (feeds.zs)
		WF2G A 1 { A_Gather(); A_Tend(); }
		Loop;
	Shoot:
		WF2G A 1 { A_Shoot(); A_Tend(); }
		WF2G AAAAAAAAA 1 A_Rest();
	Rested:
		TNT1 A 0 A_JumpIf(invoker.restMore-- > 0, "RestMore");
		TNT1 A 0 { if (invoker.full) A_ReFire(); }           // still held: on to Hold, which fires again
		TNT1 A 0 A_JumpIf(invoker.full, "Ready");             // let go
		Goto Wait1;
	RestMore:                                             // a barrel that shoots slower (mounts.py, tics)
		WF2G A 1 A_Rest();
		Goto Rested;
	Hold:
		TNT1 A 0 A_JumpIf(invoker.full, "Fire");
	Wait1:                                                // one shot a pull
		WF2G A 1 A_Tend();
		TNT1 A 0 A_ReFire();
		Goto Ready;
	Dry:
		WF2G AAAA 1 A_Tend();
	DryHold:
		WF2G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Fires(), "DryHold");
		Goto Ready;
	AltFire:
		WF2G A 1 { A_Selector(); A_Tend(); }
	AltWait:
		WF2G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Alts(), "AltWait");
		Goto Ready;
	Reload:                                               // the button is read in Tend
		WF2G A 1 A_Tend();
		Goto Ready;
	PartHand:     WF2H A -1; Stop;                        // with the avatar's body on, its gauntlets: gun.zs, Layers
	Names:        WF2Y ABCD 0; WF2N ABCDEFGH 0; Stop;
	PartMag:      WF2M A -1; Stop;
	PartBolt:     WF2B A -1; Stop;
	PartRack:     WF2C A -1; Stop;
	PartTrigger:  WF2T A -1; Stop;
	PartSelector: WF2S A -1; Stop;
	PartOff:      WF2O A -1; Stop;
	PartGlass:    WF2L A -1 Bright; Stop;
	PartFlash:    WF2F A -1 Bright; Stop;
	PartHeat:     WF2Q A -1 Bright; Stop;
	PartSpin:     WF2R A -1; Stop;
	PartTube:     WF2A A -1; Stop;                        // what is in its tube, a frame a shell gone
	PartLent:     WF2W A -1; Stop;                        // another gun's magazine in this hand (a second gun's: gun.zs, Lending)
	PartLever:    WF2Z A -1; Stop;                        // hammer, slide stop, magazine button
	PartHull:     WF2I A -1; Stop;                        // the empty in its chamber
	Names:
		WF2X A 0; WF2K A 0; WF2J A 0; WF2A BCDEFGH 0; WF2Z BCDEFGH 0; WF2C B 0; WF2G B 0; WF2Q B 0; WF2H B 0; WF2T B 0; WF2S B 0; WF2O B 0; WF2F BC 0; WF2R BCD 0; WF2U ABCDEFGHIJKLMNOP 0; WF2V ABCDEFGHIJKLMNOP 0; WF2W ABCDEFGHIJKLMNOP 0;
		Stop;
	}
}
class WOSF_BerettaMag : WOSF_DroppedMag { Default { BounceSound "wosf/beretta/magdrop"; } override void BeginPlay() { Super.BeginPlay(); thick = 1.29; } States { Spawn: WF2D A 0; Goto Super::Spawn; } }
class WOSF_BerettaCasing : WOSF_Casing { Default { BounceSound "wosf/beretta/case"; } override void BeginPlay() { Super.BeginPlay(); thick = 0.46; } States { Spawn: WF2E A 0; Goto Super::Spawn; } }
