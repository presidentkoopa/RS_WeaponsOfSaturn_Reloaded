// Written by forge2/gun.py from the design: do not edit. Controller frame, cm: x along the aim, y left, z up.
class WOSF_Coach : WOSF_Gun replaces SuperShotgun
{
	Default
	{
		Tag "Coach Gun";
		Inventory.PickupMessage "You got the coach gun!";
		Inventory.PickupSound "wosf/coach/up";
		Weapon.UpSound "wosf/coach/up";
		Weapon.SlotNumber 3;
		Weapon.SelectionOrder 700;
		Weapon.AmmoType "Shell";
		Weapon.AmmoGive 4;
		Obituary "%o was cut down by %k's Coach Gun.";
	}
	override void Fit()
	{
		kin = "wosf_Coach";
		code = "WF6"; snd = "wosf/coach/"; feeds = "Shell"; grip = "coach";
		loading = SHELLS; works = BREAKS; modes = SINGLE;
		clipSize = 2; shotDamage = 6; pellets = 9; grabs = 2;
		spreadOne = 1.100; spreadTwo = 0.500; zeroCm = 2000.0; kickCm = 3.20; kickDeg = 4.40;
		rackCm = 44.00; boltCm = 0.00; pullHeft = 0.45;
		muzzleAt = (44.704, 0.000, 2.862);
		portAt = (6.404, 0.000, 4.362);
		sightAt = (2.784, 0.000, 5.312);
		knobAt = (26.384, 0.000, -1.338);
		wellAt = (6.004, 0.000, 2.862);
		hingeAt = (13.984, 0.000, -1.888);
		heldTopAt = (-2.981, 0.611, -1.789);
		heldAxis = (0.208, 0.000, 0.978);
		magTopAt = (11.004, 0.000, 2.862);
		magWay = (-1.000, 0.000, 0.000);
		magGrabAt = (7.204, 0.000, 2.862);
		restTics = 8;
		frontHand = (26.384, 0.000, -1.338);
		Hangs(0, (10.384, 3.094, -2.608), (0.000, 0.000, 0.000), (0.165, 0.027, -4.260), 0.00, 75.0, -1, PSP_WEAPON);
		Hangs(1, (10.384, 3.144, -3.058), (0.000, 0.000, 0.000), (-0.845, 0.365, -5.364), 0.00, 75.0, -1, PSP_WEAPON);
		perShot = 1; chargeTics = 0; wideDeg = 6.000; highDeg = 5.000; dice = true;
		bareFist = false;
		trick = 'None'; smokes = true; trigAt = (1.634, 0.000, -4.538);
		boom = 1;
		loud = ",,";
		kindN = 1;
		kName[0] = "Both Barrels"; kAlt[0] = true; kAuto[0] = false; kSound[0] = true; kMissile[0] = 'None'; kNeeds[0] = 'None';
		kWide[0] = 11.000; kHigh[0] = 8.000; kDamage[0] = 6; kPellets[0] = 20; kTics[0] = 11; kUse[0] = 2; kBurst[0] = 1; kGap[0] = 2; kBoom[0] = 2;
		kOne[0] = 3.000; kTwo[0] = 2.200; kFan[0] = 0.000; kKick[0] = 1.70;
		doom2s = ",,";
		mountAt[7] = (13.734, 0.000, 2.862); mountSize[7] = 2; mountOn[7] = 1;
		comes[7] = 'WOSF_CoachBarrel';
		touchAt[7] = (24.884, 0.000, -0.043);
		mountAt[8] = (17.384, 0.000, -0.898); mountSize[8] = 2; mountOn[8] = 1;
		comes[8] = 'WOSF_CoachFront';
		touchAt[8] = (8.874, 0.000, -0.082);
		mountAt[4] = (-12.256, 0.000, -11.738); mountSize[4] = 2; mountOn[4] = 0;
		comes[4] = 'WOSF_CoachStock';
		touchAt[4] = (0.061, 0.000, -0.106);
		twinKind = 'WOSF_CoachTwin'; pair = false; tubes = 0; tubeBy = 0; marks = 0; hasHull = false;
		hasSuited = false;
		hasLever = false; hasSafe = false;
		stack = 0;
		counts = 2;
		hasSpin = false; hasHeat = false; hasMag = true; hasBolt = false; hasRack = true; hasTrig = true; hasSel = false; hasGlass = false; hasOff = true; hasOver = false; hasPull = true;
		casingKind = 'WOSF_CoachCasing'; magKind = 'WOSF_CoachMag'; puffKind = 'BulletPuff'; missileKind = 'None';
		flashColor = Color(255, 160, 60);
		autoLong = 42; autoShort = 34; autoFrom = 6; autoTo = 16; autoAt = (31.356, -2.359, 0.886); canNear = true; fistAt = (-9.330, 6.179, -4.580);
	}
	static const double WRIST[] = { 27.30, -3.29, -7.12, 27.85, -3.23, -7.72, 28.41, -2.94, -8.88, 27.30, -2.29, -9.62, 22.67, -0.37, -9.76, 15.63, 3.50, -9.40, 8.32, 7.55, -8.28, 1.89, 10.26, -7.17, -2.05, 11.47, -6.70, -2.87, 11.31, -5.94, -2.23, 10.37, -4.60, -0.79, 9.07, -3.05, 0.82, 7.83, -1.69, 1.95, 7.07, -0.90, 3.52, 6.69, -0.91, 5.75, 6.42, -1.36, 6.95, 6.47, -1.70, 4.46, 8.16, -1.63, 2.95, 9.47, -1.70, 6.64, 8.41, -2.62, 11.97, 6.19, -4.79, 17.82, 2.77, -7.20, 23.48, -0.51, -8.74, 27.30, -2.09, -9.32, 28.24, -2.72, -8.82, 27.77, -3.14, -7.73, 27.30, -3.29, -7.12, 27.30, -3.29, -7.12, 27.30, -3.29, -7.12, 27.30, -3.29, -7.12, 27.30, -3.29, -7.12, 27.30, -3.29, -7.12, 27.30, -3.08, -7.64, 27.30, -2.55, -8.69, 27.30, -1.89, -9.52, 27.30, -0.88, -10.18, 27.30, 0.68, -11.12, 27.30, 2.53, -12.19, 27.30, 4.41, -13.27, 27.30, 6.07, -14.21, 27.30, 7.26, -14.87, 27.30, 7.71, -15.12 };
	override Vector3 AutoWrist(int k) { k = clamp(k, 0, autoLong - 1) * 3; return (WRIST[k], WRIST[k + 1], WRIST[k + 2]); }
	States
	{
	Spawn:
		WF6P A -1;
		Stop;
	Select:
		WF6G A 1 A_Up();
		Loop;
	Deselect:
		WF6G A 0;
	Lower:
		WF6G A 1 A_Down();
		Loop;
	Ready:
		WF6G A 1 A_GunReady();
		Loop;
	Fire:
		TNT1 A 0 A_JumpIf(invoker.chargeTics == 0, "Shoot");
	Build:
		WF6G A 1 { A_Build(); A_Tend(); }
		Loop;
	Gather:                                               // held, and let go (feeds.zs)
		WF6G A 1 { A_Gather(); A_Tend(); }
		Loop;
	Shoot:
		WF6G A 1 { A_Shoot(); A_Tend(); }
		WF6G AAAAAAAA 1 A_Rest();
	Rested:
		TNT1 A 0 A_JumpIf(invoker.restMore-- > 0, "RestMore");
		TNT1 A 0 { if (invoker.full) A_ReFire(); }           // still held: on to Hold, which fires again
		TNT1 A 0 A_JumpIf(invoker.full, "Ready");             // let go
		Goto Wait1;
	RestMore:                                             // a barrel that shoots slower (mounts.py, tics)
		WF6G A 1 A_Rest();
		Goto Rested;
	Hold:
		TNT1 A 0 A_JumpIf(invoker.full, "Fire");
	Wait1:                                                // one shot a pull
		WF6G A 1 A_Tend();
		TNT1 A 0 A_ReFire();
		Goto Ready;
	Dry:
		WF6G AAAA 1 A_Tend();
	DryHold:
		WF6G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Fires(), "DryHold");
		Goto Ready;
	AltFire:
		WF6G A 1 { A_Selector(); A_Tend(); }
	AltWait:
		WF6G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Alts(), "AltWait");
		Goto Ready;
	Reload:                                               // the button is read in Tend
		WF6G A 1 A_Tend();
		Goto Ready;
	PartHand:     WF6H A -1; Stop;                        // with the avatar's body on, its gauntlets: gun.zs, Layers
	Names:        WF6Y ABCD 0; WF6N ABCDEFGH 0; Stop;
	PartMag:      WF6M A -1; Stop;
	PartBolt:     WF6B A -1; Stop;
	PartRack:     WF6C A -1; Stop;
	PartTrigger:  WF6T A -1; Stop;
	PartSelector: WF6S A -1; Stop;
	PartOff:      WF6O A -1; Stop;
	PartGlass:    WF6L A -1 Bright; Stop;
	PartFlash:    WF6F A -1 Bright; Stop;
	PartHeat:     WF6Q A -1 Bright; Stop;
	PartSpin:     WF6R A -1; Stop;
	PartTube:     WF6A A -1; Stop;                        // what is in its tube, a frame a shell gone
	PartLent:     WF6W A -1; Stop;                        // another gun's magazine in this hand (a second gun's: gun.zs, Lending)
	PartLever:    WF6Z A -1; Stop;                        // hammer, slide stop, magazine button
	PartHull:     WF6I A -1; Stop;                        // the empty in its chamber
	Names:
		WF6X A 0; WF6K A 0; WF6J A 0; WF6A BCDEFGH 0; WF6Z BCDEFGH 0; WF6C B 0; WF6G B 0; WF6Q B 0; WF6H B 0; WF6T B 0; WF6S B 0; WF6O B 0; WF6F BC 0; WF6R BCD 0; WF6U ABCDEFGHIJKLMNOP 0; WF6V ABCDEFGHIJKLMNOP 0; WF6W ABCDEFGHIJKLMNOP 0;
		Stop;
	}
}
class WOSF_CoachMag : WOSF_DroppedMag { Default { BounceSound "wosf/coach/magdrop"; } override void BeginPlay() { Super.BeginPlay(); thick = 1.00; } States { Spawn: WF6D A 0; Goto Super::Spawn; } }
class WOSF_CoachCasing : WOSF_Casing { Default { BounceSound "wosf/coach/case"; } override void BeginPlay() { Super.BeginPlay(); thick = 1.10; } States { Spawn: WF6E A 0; Goto Super::Spawn; } }
