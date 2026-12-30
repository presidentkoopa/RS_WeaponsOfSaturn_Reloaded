// Written by forge2/gun.py from the design: do not edit. Controller frame, cm: x along the aim, y left, z up.
class WOSF_Nova : WOSF_Gun replaces PlasmaRifle
{
	Default
	{
		Tag "Nova Rifle";
		Inventory.PickupMessage "You got the Nova Rifle!";
		Inventory.PickupSound "wosf/nova/up";
		Weapon.UpSound "wosf/nova/up";
		Weapon.SlotNumber 6;
		Weapon.SelectionOrder 100;
		Weapon.AmmoType "Cell";
		Weapon.AmmoGive 60;
		Obituary "%o was cut down by %k's Nova Rifle.";
	}
	override void Fit()
	{
		kin = "wosf_Nova";
		code = "WFA"; snd = "wosf/nova/"; feeds = "Cell"; grip = "nova";
		loading = MAGAZINE; works = HANDLE; modes = FULLAUTO;
		clipSize = 60; shotDamage = 15; pellets = 1; grabs = 2;
		spreadOne = 0.500; spreadTwo = 0.150; zeroCm = 2000.0; kickCm = 0.60; kickDeg = 0.50;
		rackCm = 0.00; boltCm = 0.00;
		muzzleAt = (66.517, 0.000, 4.433);
		portAt = (0.000, 0.000, 0.000);
		sightAt = (0.417, 0.000, 11.533);
		knobAt = (0.000, 0.000, 0.000);
		wellAt = (15.617, 0.000, -1.167);
		hingeAt = (0.000, 0.000, 0.000);
		heldTopAt = (-0.353, 0.439, 1.435);
		heldAxis = (0.208, 0.000, 0.978);
		magTopAt = (15.617, 0.000, 0.833);
		magWay = (0.000, 0.000, -1.000);
		magGrabAt = (15.617, 0.000, -5.167);
		restTics = 5;
		frontHand = (38.017, 0.000, 2.833);
		Hangs(0, (8.917, -2.900, 0.883), (12.400, 0.000, -0.200), (6.177, -1.047, -2.749), 0.45, 22.0, -1, PSP_WEAPON);
		Hangs(1, (15.317, 0.000, -9.337), (0.000, 0.000, 0.000), (-0.029, -0.000, -2.482), 0.25, 60.0, -1, L_MAG);
		perShot = 1; chargeTics = 0; wideDeg = 0.000; highDeg = 0.000; dice = false;
		bareFist = false;
		trick = 'None'; smokes = false; trigAt = (4.467, 0.000, -2.567);
		boom = 5;
		loud = ",,";
		kindN = 1;
		kName[0] = "Nova Ball"; kAlt[0] = true; kAuto[0] = false; kSound[0] = true; kMissile[0] = 'WOSF_NovaBall'; kNeeds[0] = 'None';
		kDamage[0] = 15; kPellets[0] = 1; kTics[0] = 18; kUse[0] = 5; kBurst[0] = 1; kGap[0] = 2; kBoom[0] = 6;
		kOne[0] = 0.500; kTwo[0] = 0.150; kFan[0] = 0.000; kKick[0] = 2.40;
		buildOf[1] = 32; leastOf[1] = 0.250; fullOf[1] = 'None'; glowOf[1] = Color(90, 150, 255);
		doom2s = ",,";
		mountAt[7] = (28.017, 0.000, 4.433); mountSize[7] = 2; mountOn[7] = 0;
		comes[7] = 'WOSF_NovaBarrel';
		touchAt[7] = (30.799, -0.000, 0.000);
		mountAt[8] = (28.017, 0.000, 4.433); mountSize[8] = 2; mountOn[8] = 0;
		comes[8] = 'WOSF_NovaFront';
		touchAt[8] = (11.405, -0.870, 1.480);
		mountAt[4] = (-5.183, 0.000, 4.433); mountSize[4] = 2; mountOn[4] = 0;
		comes[4] = 'WOSF_NovaStock';
		touchAt[4] = (-1.400, 0.000, 0.000);
		mountAt[1] = (0.417, 0.000, 7.983); mountSize[1] = 2; mountOn[1] = 0;
		comes[1] = 'WOSF_NovaSight';
		touchAt[1] = (0.000, 0.000, 2.004);
		twinKind = 'WOSF_NovaTwin'; pair = false; tubes = 0; tubeBy = 0; marks = 0; hasHull = false;
		hasSuited = false;
		hasLever = false; hasSafe = false;
		stack = 10;
		counts = 0;
		hasSpin = false; hasHeat = false; hasMag = true; hasBolt = false; hasRack = false; hasTrig = true; hasSel = false; hasGlass = false; hasOff = true; hasOver = false; hasPull = true;
		casingKind = 'None'; magKind = 'WOSF_NovaMag'; puffKind = 'BulletPuff'; missileKind = 'WOSF_Plasma';
		flashColor = Color(80, 110, 255);
		autoLong = 54; autoShort = 43; autoFrom = 0; autoTo = 0; autoAt = (17.158, 6.125, -29.667); canNear = true; fistAt = (-6.019, -7.047, -4.006);
	}
	static const double WRIST[] = { 11.42, 13.09, -29.67, 11.27, 13.02, -29.99, 10.87, 12.84, -30.82, 10.31, 12.56, -31.96, 9.70, 12.22, -33.21, 9.12, 11.84, -34.38, 8.66, 11.46, -35.26, 8.42, 11.09, -35.67, 8.45, 10.37, -35.46, 8.68, 9.16, -34.78, 8.99, 7.81, -33.79, 9.28, 6.67, -32.70, 9.42, 6.09, -31.67, 9.42, 6.09, -31.23, 9.42, 6.09, -30.01, 9.42, 6.09, -28.17, 9.42, 6.09, -25.86, 9.42, 6.09, -23.24, 9.42, 6.09, -20.47, 9.42, 6.09, -17.69, 9.42, 6.09, -15.07, 9.42, 6.09, -12.77, 9.42, 6.09, -10.93, 9.42, 6.09, -9.71, 9.42, 6.09, -9.27, 8.80, 8.59, -10.73, 12.86, 5.08, -16.98, 14.42, 1.85, -17.75, 14.42, 1.85, -15.95, 14.42, 1.85, -14.15, 14.42, 1.80, -14.10, 14.42, 1.85, -14.45, 14.07, 2.58, -15.47, 14.42, 3.35, -16.15, 16.37, 3.74, -15.57, 19.16, 4.20, -14.84, 22.46, 4.59, -14.13, 26.01, 4.80, -13.45, 29.56, 4.82, -12.74, 32.88, 4.72, -11.98, 35.68, 4.65, -11.21, 37.62, 4.70, -10.61, 38.34, 4.77, -10.36, 14.42, 1.85, -14.45, 14.08, 2.28, -15.23, 13.74, 3.15, -16.62, 14.42, 3.85, -17.15, 16.91, 4.40, -16.46, 20.74, 5.03, -15.56, 25.24, 5.48, -14.68, 29.87, 5.61, -13.74, 34.06, 5.58, -12.69, 37.14, 5.65, -11.77, 38.34, 5.77, -11.36 };
	override Vector3 AutoWrist(int k) { k = clamp(k, 0, autoLong - 1) * 3; return (WRIST[k], WRIST[k + 1], WRIST[k + 2]); }
	States
	{
	Spawn:
		WFAP A -1;
		Stop;
	Select:
		WFAG A 1 A_Up();
		Loop;
	Deselect:
		WFAG A 0;
	Lower:
		WFAG A 1 A_Down();
		Loop;
	Ready:
		WFAG A 1 A_GunReady();
		Loop;
	Fire:
		TNT1 A 0 A_JumpIf(invoker.chargeTics == 0, "Shoot");
	Build:
		WFAG A 1 { A_Build(); A_Tend(); }
		Loop;
	Gather:                                               // held, and let go (feeds.zs)
		WFAG A 1 { A_Gather(); A_Tend(); }
		Loop;
	Shoot:
		WFAG A 1 { A_Shoot(); A_Tend(); }
		WFAG AAAAA 1 A_Rest();
	Rested:
		TNT1 A 0 A_JumpIf(invoker.restMore-- > 0, "RestMore");
		TNT1 A 0 { if (invoker.full) A_ReFire(); }           // still held: on to Hold, which fires again
		TNT1 A 0 A_JumpIf(invoker.full, "Ready");             // let go
		Goto Wait1;
	RestMore:                                             // a barrel that shoots slower (mounts.py, tics)
		WFAG A 1 A_Rest();
		Goto Rested;
	Hold:
		TNT1 A 0 A_JumpIf(invoker.full, "Fire");
	Wait1:                                                // one shot a pull
		WFAG A 1 A_Tend();
		TNT1 A 0 A_ReFire();
		Goto Ready;
	Dry:
		WFAG AAAA 1 A_Tend();
	DryHold:
		WFAG A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Fires(), "DryHold");
		Goto Ready;
	AltFire:
		WFAG A 1 { A_Selector(); A_Tend(); }
	AltWait:
		WFAG A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Alts(), "AltWait");
		Goto Ready;
	Reload:                                               // the button is read in Tend
		WFAG A 1 A_Tend();
		Goto Ready;
	PartHand:     WFAH A -1; Stop;                        // with the avatar's body on, its gauntlets: gun.zs, Layers
	Names:        WFAY ABCD 0; WFAN ABCDEFGH 0; Stop;
	PartMag:      WFAM A -1; Stop;
	PartBolt:     WFAB A -1; Stop;
	PartRack:     WFAC A -1; Stop;
	PartTrigger:  WFAT A -1; Stop;
	PartSelector: WFAS A -1; Stop;
	PartOff:      WFAO A -1; Stop;
	PartGlass:    WFAL A -1 Bright; Stop;
	PartFlash:    WFAF A -1 Bright; Stop;
	PartHeat:     WFAQ A -1 Bright; Stop;
	PartSpin:     WFAR A -1; Stop;
	PartTube:     WFAA A -1; Stop;                        // what is in its tube, a frame a shell gone
	PartLent:     WFAW A -1; Stop;                        // another gun's magazine in this hand (a second gun's: gun.zs, Lending)
	PartLever:    WFAZ A -1; Stop;                        // hammer, slide stop, magazine button
	PartHull:     WFAI A -1; Stop;                        // the empty in its chamber
	Names:
		WFAX A 0; WFAK A 0; WFAJ A 0; WFAA BCDEFGH 0; WFAZ BCDEFGH 0; WFAC B 0; WFAG B 0; WFAQ B 0; WFAH B 0; WFAT B 0; WFAS B 0; WFAO B 0; WFAF BC 0; WFAR BCD 0; WFAU ABCDEFGHIJKLMNOP 0; WFAV ABCDEFGHIJKLMNOP 0; WFAW ABCDEFGHIJKLMNOP 0;
		Stop;
	}
}
class WOSF_NovaMag : WOSF_DroppedMag { Default { BounceSound "wosf/nova/magdrop"; } override void BeginPlay() { Super.BeginPlay(); thick = 1.62; } States { Spawn: WFAD A 0; Goto Super::Spawn; } }
class WOSF_NovaCasing : WOSF_Casing { Default { BounceSound "wosf/nova/case"; } override void BeginPlay() { Super.BeginPlay(); thick = 0.48; } States { Spawn: WFAE A 0; Goto Super::Spawn; } }
