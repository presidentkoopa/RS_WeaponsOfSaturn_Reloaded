// Written by forge2/gun.py from the design: do not edit. Controller frame, cm: x along the aim, y left, z up.
class WOSF_Titan : WOSF_Gun replaces BFG9000
{
	Default
	{
		Tag "Titan";
		Inventory.PickupMessage "You got the TITAN! Oh, yes.";
		Inventory.PickupSound "wosf/titan/up";
		Weapon.UpSound "wosf/titan/up";
		Weapon.SlotNumber 7;
		Weapon.SelectionOrder 2800;
		Weapon.AmmoType "Cell";
		Weapon.AmmoGive 80;
		Obituary "%o was cut down by %k's Titan.";
	}
	override void Fit()
	{
		kin = "wosf_Titan";
		code = "WFL"; snd = "wosf/titan/"; feeds = "Cell"; grip = "titan";
		loading = MAGAZINE; works = HANDLE; modes = FULLAUTO;
		clipSize = 32; shotDamage = 15; pellets = 1; grabs = 2;
		spreadOne = 0.400; spreadTwo = 0.100; zeroCm = 2000.0; kickCm = 2.40; kickDeg = 2.00;
		rackCm = 0.00; boltCm = 0.00;
		muzzleAt = (70.259, 0.000, 3.149);
		portAt = (0.000, 0.000, 0.000);
		sightAt = (15.759, 0.000, 14.899);
		knobAt = (0.000, 0.000, 0.000);
		wellAt = (17.259, 7.400, 0.549);
		hingeAt = (0.000, 0.000, 0.000);
		heldTopAt = (-3.328, 6.836, -5.345);
		heldAxis = (0.000, 1.000, 0.000);
		magTopAt = (17.259, 1.400, 0.549);
		magWay = (0.000, 1.000, 0.000);
		magGrabAt = (17.259, 9.000, 0.549);
		restTics = 17;
		frontHand = (29.759, 0.000, -5.651);
		Hangs(0, (8.159, -6.750, 4.349), (19.300, -0.600, -4.400), (9.220, -1.572, -5.058), 0.60, 16.0, -1, PSP_WEAPON, true);
		Hangs(1, (9.459, 6.788, -2.171), (0.000, 0.000, 0.000), (-0.000, 0.000, -3.850), 0.00, 80.0, -1, PSP_WEAPON);
		Hangs(2, (9.459, 6.788, -8.071), (0.000, 0.000, 0.000), (0.178, -0.000, -4.042), 0.00, 80.0, 1, PSP_WEAPON);
		perShot = 5; chargeTics = 0; wideDeg = 0.000; highDeg = 0.000; dice = false;
		bareFist = false;
		trick = 'None'; smokes = false; trigAt = (0.709, 0.000, -2.451);
		boom = 6;
		loud = ",,";
		kindN = 1;
		kName[0] = "Hyper Nova"; kAlt[0] = true; kAuto[0] = false; kSound[0] = true; kMissile[0] = 'WOSF_HyperNova'; kNeeds[0] = 'None';
		kDamage[0] = 15; kPellets[0] = 1; kTics[0] = 28; kUse[0] = 8; kBurst[0] = 1; kGap[0] = 2; kBoom[0] = 6;
		kOne[0] = 0.400; kTwo[0] = 0.100; kFan[0] = 0.000; kKick[0] = 2.60;
		buildOf[1] = 34; leastOf[1] = 0.250; fullOf[1] = 'None'; glowOf[1] = Color(90, 255, 120);
		doom2s = ",,";
		mountAt[7] = (38.259, 0.000, 3.149); mountSize[7] = 3; mountOn[7] = 0;
		comes[7] = 'WOSF_TitanBarrel';
		touchAt[7] = (25.600, -0.000, -0.100);
		mountAt[8] = (38.259, 0.000, 3.149); mountSize[8] = 3; mountOn[8] = 0;
		comes[8] = 'WOSF_TitanFront';
		touchAt[8] = (15.435, 0.000, 0.158);
		mountAt[4] = (-11.741, 0.000, 3.149); mountSize[4] = 3; mountOn[4] = 0;
		comes[4] = 'WOSF_TitanStock';
		touchAt[4] = (6.702, 0.000, -6.415);
		mountAt[1] = (15.759, 0.000, 12.349); mountSize[1] = 3; mountOn[1] = 0;
		comes[1] = 'WOSF_TitanSight';
		touchAt[1] = (0.000, 0.000, 1.527);
		twinKind = 'WOSF_TitanTwin'; pair = false; tubes = 0; tubeBy = 0; marks = 0; hasHull = false;
		hasSuited = false;
		hasLever = false; hasSafe = false;
		stack = 8;
		counts = 0;
		hasSpin = false; hasHeat = false; hasMag = true; hasBolt = false; hasRack = false; hasTrig = true; hasSel = false; hasGlass = false; hasOff = true; hasOver = false; hasPull = true;
		casingKind = 'None'; magKind = 'WOSF_TitanMag'; puffKind = 'BulletPuff'; missileKind = 'WOSF_TitanNova';
		flashColor = Color(80, 255, 110);
		autoLong = 54; autoShort = 43; autoFrom = 0; autoTo = 0; autoAt = (18.410, 40.185, 2.549); canNear = true; fistAt = (-9.156, -6.387, -4.106);
	}
	static const double WRIST[] = { 13.30, 47.62, 2.55, 13.15, 47.56, 2.23, 12.75, 47.37, 1.40, 12.19, 47.09, 0.26, 11.58, 46.75, -0.99, 11.00, 46.38, -2.16, 10.54, 45.99, -3.05, 10.30, 45.62, -3.45, 10.33, 45.03, -3.12, 10.56, 44.08, -2.18, 10.87, 42.91, -1.01, 11.16, 41.71, 0.03, 11.30, 40.62, 0.55, 11.30, 40.18, 0.55, 11.30, 38.96, 0.55, 11.30, 37.12, 0.55, 11.30, 34.82, 0.55, 11.30, 32.20, 0.55, 11.30, 29.42, 0.55, 11.30, 26.65, 0.55, 11.30, 24.03, 0.55, 11.30, 21.72, 0.55, 11.30, 19.88, 0.55, 11.30, 18.66, 0.55, 11.30, 18.22, 0.55, 10.54, 21.58, -0.21, 17.45, 21.78, 0.26, 20.29, 17.58, 0.61, 20.29, 15.78, 0.61, 20.29, 13.98, 0.61, 20.29, 13.87, 0.61, 20.29, 14.28, 0.61, 20.20, 16.08, 0.85, 20.29, 17.48, 0.61, 20.78, 16.99, -0.84, 21.43, 16.07, -3.17, 22.09, 14.76, -6.17, 22.59, 13.08, -9.38, 22.94, 11.21, -12.29, 23.29, 9.49, -14.61, 23.71, 8.17, -16.37, 24.09, 7.35, -17.58, 24.26, 7.08, -18.06, 20.29, 14.28, 0.61, 20.20, 15.55, 0.86, 20.11, 17.86, 1.11, 20.29, 18.98, 0.61, 20.90, 18.32, -1.38, 21.75, 16.89, -4.90, 22.46, 14.75, -9.20, 22.94, 12.23, -13.17, 23.44, 10.01, -16.18, 23.99, 8.57, -18.22, 24.26, 8.08, -19.06 };
	override Vector3 AutoWrist(int k) { k = clamp(k, 0, autoLong - 1) * 3; return (WRIST[k], WRIST[k + 1], WRIST[k + 2]); }
	States
	{
	Spawn:
		WFLP A -1;
		Stop;
	Select:
		WFLG A 1 A_Up();
		Loop;
	Deselect:
		WFLG A 0;
	Lower:
		WFLG A 1 A_Down();
		Loop;
	Ready:
		WFLG A 1 A_GunReady();
		Loop;
	Fire:
		TNT1 A 0 A_JumpIf(invoker.chargeTics == 0, "Shoot");
	Build:
		WFLG A 1 { A_Build(); A_Tend(); }
		Loop;
	Gather:                                               // held, and let go (feeds.zs)
		WFLG A 1 { A_Gather(); A_Tend(); }
		Loop;
	Shoot:
		WFLG A 1 { A_Shoot(); A_Tend(); }
		WFLG AAAAAAAAAAAAAAAAA 1 A_Rest();
	Rested:
		TNT1 A 0 A_JumpIf(invoker.restMore-- > 0, "RestMore");
		TNT1 A 0 { if (invoker.full) A_ReFire(); }           // still held: on to Hold, which fires again
		TNT1 A 0 A_JumpIf(invoker.full, "Ready");             // let go
		Goto Wait1;
	RestMore:                                             // a barrel that shoots slower (mounts.py, tics)
		WFLG A 1 A_Rest();
		Goto Rested;
	Hold:
		TNT1 A 0 A_JumpIf(invoker.full, "Fire");
	Wait1:                                                // one shot a pull
		WFLG A 1 A_Tend();
		TNT1 A 0 A_ReFire();
		Goto Ready;
	Dry:
		WFLG AAAA 1 A_Tend();
	DryHold:
		WFLG A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Fires(), "DryHold");
		Goto Ready;
	AltFire:
		WFLG A 1 { A_Selector(); A_Tend(); }
	AltWait:
		WFLG A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Alts(), "AltWait");
		Goto Ready;
	Reload:                                               // the button is read in Tend
		WFLG A 1 A_Tend();
		Goto Ready;
	PartHand:     WFLH A -1; Stop;                        // with the avatar's body on, its gauntlets: gun.zs, Layers
	Names:        WFLY ABCD 0; WFLN ABCDEFGH 0; Stop;
	PartMag:      WFLM A -1; Stop;
	PartBolt:     WFLB A -1; Stop;
	PartRack:     WFLC A -1; Stop;
	PartTrigger:  WFLT A -1; Stop;
	PartSelector: WFLS A -1; Stop;
	PartOff:      WFLO A -1; Stop;
	PartGlass:    WFLL A -1 Bright; Stop;
	PartFlash:    WFLF A -1 Bright; Stop;
	PartHeat:     WFLQ A -1 Bright; Stop;
	PartSpin:     WFLR A -1; Stop;
	PartTube:     WFLA A -1; Stop;                        // what is in its tube, a frame a shell gone
	PartLent:     WFLW A -1; Stop;                        // another gun's magazine in this hand (a second gun's: gun.zs, Lending)
	PartLever:    WFLZ A -1; Stop;                        // hammer, slide stop, magazine button
	PartHull:     WFLI A -1; Stop;                        // the empty in its chamber
	Names:
		WFLX A 0; WFLK A 0; WFLJ A 0; WFLA BCDEFGH 0; WFLZ BCDEFGH 0; WFLC B 0; WFLG B 0; WFLQ B 0; WFLH B 0; WFLT B 0; WFLS B 0; WFLO B 0; WFLF BC 0; WFLR BCD 0; WFLU ABCDEFGHIJKLMNOP 0; WFLV ABCDEFGHIJKLMNOP 0; WFLW ABCDEFGHIJKLMNOP 0;
		Stop;
	}
}
class WOSF_TitanMag : WOSF_DroppedMag { Default { BounceSound "wosf/titan/magdrop"; } override void BeginPlay() { Super.BeginPlay(); thick = 4.25; } States { Spawn: WFLD A 0; Goto Super::Spawn; } }
class WOSF_TitanCasing : WOSF_Casing { Default { BounceSound "wosf/titan/case"; } override void BeginPlay() { Super.BeginPlay(); thick = 0.48; } States { Spawn: WFLE A 0; Goto Super::Spawn; } }
