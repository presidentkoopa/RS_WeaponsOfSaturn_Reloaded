// Written by forge2/gun.py from the design: do not edit. Controller frame, cm: x along the aim, y left, z up.
class WOSF_Rotary : WOSF_Gun replaces Chaingun
{
	Default
	{
		Tag "Rotary";
		Inventory.PickupMessage "You got the rotary cannon!";
		Inventory.PickupSound "wosf/rotary/up";
		Weapon.UpSound "wosf/rotary/up";
		Weapon.SlotNumber 4;
		Weapon.SelectionOrder 400;
		Weapon.AmmoType "WOSF_Nato";
		Weapon.AmmoGive 80;
		Obituary "%o was cut down by %k's Rotary.";
	}
	override void Fit()
	{
		kin = "wosf_Rotary";
		code = "WF8"; snd = "wosf/rotary/"; feeds = "WOSF_Nato"; grip = "rotary";
		loading = MAGAZINE; works = HANDLE; modes = FULLAUTO;
		clipSize = 120; shotDamage = 5; pellets = 1; grabs = 2;
		spreadOne = 1.200; spreadTwo = 0.550; zeroCm = 2000.0; kickCm = 0.60; kickDeg = 0.40;
		rackCm = 0.00; boltCm = 0.00;
		muzzleAt = (76.106, 0.000, 12.524);
		portAt = (13.606, -9.400, 10.374);
		sightAt = (7.506, 0.000, 18.074);
		knobAt = (0.000, 0.000, 0.000);
		wellAt = (15.106, -4.900, -0.826);
		hingeAt = (0.000, 0.000, 0.000);
		heldTopAt = (-2.741, 10.506, -5.725);
		heldAxis = (-0.304, 0.950, 0.065);
		magTopAt = (15.106, -4.900, -0.626);
		magWay = (0.000, 0.000, -1.000);
		magGrabAt = (15.106, -1.200, -9.826);
		restTics = 1;
		frontHand = (24.506, 10.400, 14.274);
		Hangs(0, (-3.904, 5.775, 10.078), (3.131, -2.961, -8.350), (0.589, -0.131, -4.688), 0.60, 22.0, -1, PSP_WEAPON, true);
		perShot = 1; chargeTics = 0; wideDeg = 3.000; highDeg = 2.000; dice = true;
		bareFist = false;
		trick = 'None'; smokes = true; trigAt = (4.556, 0.000, -1.626);
		boom = 3;
		loud = ",,";
		kindN = 1;
		kName[0] = "Plasma"; kAlt[0] = true; kAuto[0] = true; kSound[0] = true; kMissile[0] = 'WOSF_RotaryPlasma'; kNeeds[0] = 'None';
		kDamage[0] = 15; kPellets[0] = 1; kTics[0] = 0; kUse[0] = 1; kBurst[0] = 1; kGap[0] = 2; kBoom[0] = 5;
		kOne[0] = 1.600; kTwo[0] = 0.900; kFan[0] = 0.000; kKick[0] = 0.80;
		doom2s = ",,";
		mountAt[7] = (33.506, 0.000, 8.774); mountSize[7] = 3; mountOn[7] = 3;
		comes[7] = 'WOSF_RotaryBarrel';
		touchAt[7] = (34.201, -0.001, -0.000);
		mountAt[8] = (24.506, 0.000, 8.774); mountSize[8] = 3; mountOn[8] = 0;
		comes[8] = 'WOSF_RotaryFront';
		touchAt[8] = (-0.000, 3.476, 2.527);
		mountAt[4] = (-7.894, 0.000, 8.774); mountSize[4] = 3; mountOn[4] = 0;
		comes[4] = 'WOSF_RotaryStock';
		touchAt[4] = (-3.882, 0.000, 0.258);
		mountAt[1] = (7.506, 0.000, 15.774); mountSize[1] = 3; mountOn[1] = 0;
		comes[1] = 'WOSF_RotarySight';
		touchAt[1] = (0.000, 0.000, 1.960);
		spinRate = 34.00; spinAt = (4.106, 0.000, 8.774); chambers = 0;
		twinKind = 'WOSF_RotaryTwin'; pair = false; tubes = 9; tubeBy = 0; marks = 0; hasHull = false;
		hasSuited = false;
		hasLever = false; hasSafe = false;
		stack = 10;
		counts = 0;
		hasSpin = true; hasHeat = false; hasMag = true; hasBolt = false; hasRack = false; hasTrig = true; hasSel = false; hasGlass = false; hasOff = true; hasOver = false; hasPull = true;
		casingKind = 'WOSF_RotaryCasing'; magKind = 'WOSF_RotaryMag'; puffKind = 'BulletPuff'; missileKind = 'None';
		flashColor = Color(255, 157, 46);
		autoLong = 54; autoShort = 43; autoFrom = 0; autoTo = 0; autoAt = (18.106, 0.292, -35.225); canNear = true; fistAt = (-3.240, -5.969, -4.597);
	}
	static const double WRIST[] = { 18.11, 7.91, -40.06, 17.95, 7.85, -40.38, 17.55, 7.66, -41.21, 17.00, 7.38, -42.35, 16.39, 7.04, -43.60, 15.80, 6.67, -44.77, 15.35, 6.28, -45.65, 15.11, 5.91, -46.06, 15.14, 5.20, -45.85, 15.37, 3.99, -45.17, 15.68, 2.63, -44.18, 15.96, 1.49, -43.09, 16.11, 0.91, -42.06, 16.11, 0.91, -41.62, 16.11, 0.91, -40.40, 16.11, 0.91, -38.56, 16.11, 0.91, -36.25, 16.11, 0.91, -33.63, 16.11, 0.91, -30.86, 16.11, 0.91, -28.08, 16.11, 0.91, -25.47, 16.11, 0.91, -23.16, 16.11, 0.91, -21.32, 16.11, 0.91, -20.10, 16.11, 0.91, -19.66, 15.54, 3.24, -21.43, 14.13, -0.59, -22.47, 13.91, -3.05, -20.00, 13.91, -3.05, -18.20, 13.91, -3.05, -16.40, 13.91, -3.10, -16.36, 13.91, -3.05, -16.70, 13.83, -2.67, -18.00, 13.91, -1.55, -18.40, 14.33, 0.81, -16.20, 14.67, 4.10, -12.66, 14.75, 7.74, -8.28, 14.70, 11.26, -3.94, 14.97, 14.59, -0.32, 15.78, 17.92, 2.56, 16.79, 21.03, 4.96, 17.52, 23.31, 6.78, 17.74, 24.16, 7.54, 13.91, -3.05, -16.70, 13.83, -2.96, -17.75, 13.74, -2.43, -19.40, 13.91, -1.05, -19.40, 14.40, 2.02, -16.55, 14.69, 6.51, -11.55, 14.64, 11.21, -5.86, 15.01, 15.68, -1.12, 16.20, 20.11, 2.50, 17.35, 23.72, 5.30, 17.74, 25.16, 6.54 };
	override Vector3 AutoWrist(int k) { k = clamp(k, 0, autoLong - 1) * 3; return (WRIST[k], WRIST[k + 1], WRIST[k + 2]); }
	States
	{
	Spawn:
		WF8P A -1;
		Stop;
	Select:
		WF8G A 1 A_Up();
		Loop;
	Deselect:
		WF8G A 0;
	Lower:
		WF8G A 1 A_Down();
		Loop;
	Ready:
		WF8G A 1 A_GunReady();
		Loop;
	Fire:
		TNT1 A 0 A_JumpIf(invoker.chargeTics == 0, "Shoot");
	Build:
		WF8G A 1 { A_Build(); A_Tend(); }
		Loop;
	Gather:                                               // held, and let go (feeds.zs)
		WF8G A 1 { A_Gather(); A_Tend(); }
		Loop;
	Shoot:
		WF8G A 1 { A_Shoot(); A_Tend(); }
		WF8G A 1 A_Rest();
	Rested:
		TNT1 A 0 A_JumpIf(invoker.restMore-- > 0, "RestMore");
		TNT1 A 0 { if (invoker.full) A_ReFire(); }           // still held: on to Hold, which fires again
		TNT1 A 0 A_JumpIf(invoker.full, "Ready");             // let go
		Goto Wait1;
	RestMore:                                             // a barrel that shoots slower (mounts.py, tics)
		WF8G A 1 A_Rest();
		Goto Rested;
	Hold:
		TNT1 A 0 A_JumpIf(invoker.full, "Fire");
	Wait1:                                                // one shot a pull
		WF8G A 1 A_Tend();
		TNT1 A 0 A_ReFire();
		Goto Ready;
	Dry:
		WF8G AAAA 1 A_Tend();
	DryHold:
		WF8G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Fires(), "DryHold");
		Goto Ready;
	AltFire:
		WF8G A 1 { A_Selector(); A_Tend(); }
	AltWait:
		WF8G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Alts(), "AltWait");
		Goto Ready;
	Reload:                                               // the button is read in Tend
		WF8G A 1 A_Tend();
		Goto Ready;
	PartHand:     WF8H A -1; Stop;                        // with the avatar's body on, its gauntlets: gun.zs, Layers
	Names:        WF8Y ABCD 0; WF8N ABCDEFGH 0; Stop;
	PartMag:      WF8M A -1; Stop;
	PartBolt:     WF8B A -1; Stop;
	PartRack:     WF8C A -1; Stop;
	PartTrigger:  WF8T A -1; Stop;
	PartSelector: WF8S A -1; Stop;
	PartOff:      WF8O A -1; Stop;
	PartGlass:    WF8L A -1 Bright; Stop;
	PartFlash:    WF8F A -1 Bright; Stop;
	PartHeat:     WF8Q A -1 Bright; Stop;
	PartSpin:     WF8R A -1; Stop;
	PartTube:     WF8A A -1; Stop;                        // what is in its tube, a frame a shell gone
	PartLent:     WF8W A -1; Stop;                        // another gun's magazine in this hand (a second gun's: gun.zs, Lending)
	PartLever:    WF8Z A -1; Stop;                        // hammer, slide stop, magazine button
	PartHull:     WF8I A -1; Stop;                        // the empty in its chamber
	Names:
		WF8X A 0; WF8K A 0; WF8J A 0; WF8A BCDEFGH 0; WF8Z BCDEFGH 0; WF8C B 0; WF8G B 0; WF8Q B 0; WF8H B 0; WF8T B 0; WF8S B 0; WF8O B 0; WF8F BC 0; WF8R BCD 0; WF8U ABCDEFGHIJKLMNOP 0; WF8V ABCDEFGHIJKLMNOP 0; WF8W ABCDEFGHIJKLMNOP 0;
		Stop;
	}
}
class WOSF_RotaryMag : WOSF_DroppedMag { Default { BounceSound "wosf/rotary/magdrop"; } override void BeginPlay() { Super.BeginPlay(); thick = 5.72; } States { Spawn: WF8D A 0; Goto Super::Spawn; } }
class WOSF_RotaryCasing : WOSF_Casing { Default { BounceSound "wosf/rotary/case"; } override void BeginPlay() { Super.BeginPlay(); thick = 0.60; } States { Spawn: WF8E A 0; Goto Super::Spawn; } }
