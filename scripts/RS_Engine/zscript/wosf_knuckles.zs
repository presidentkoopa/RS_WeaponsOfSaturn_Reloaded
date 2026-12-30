// Written by forge2/gun.py from the design: do not edit. Controller frame, cm: x along the aim, y left, z up.
class WOSF_Knuckles : WOSF_FistKind replaces Fist
{
	Default
	{
		Tag "Knuckles";
		Inventory.PickupMessage "You got the Knuckles!";
		Inventory.PickupSound "wosf/knuckles/up";
		Weapon.UpSound "";
		Weapon.SlotNumber 1;
		Weapon.SelectionOrder 3700;
		Obituary "%o was cut down by %k's Knuckles.";
	}
	override void Fit()
	{
		kin = "wosf_Knuckles";
		code = "WF0"; snd = "wosf/knuckles/"; feeds = "None"; grip = "knuckles";
		loading = BELT; works = HANDLE; modes = FULLAUTO;
		clipSize = 30; shotDamage = 15; pellets = 1; grabs = 2;
		spreadOne = 1.100; spreadTwo = 0.350; zeroCm = 0.0; kickCm = 9.00; kickDeg = 0.00;
		rackCm = 0.00; boltCm = 0.00;
		muzzleAt = (3.673, 1.600, -5.582);
		portAt = (0.000, 0.000, 0.000);
		sightAt = (0.000, 0.000, 0.000);
		knobAt = (0.000, 0.000, 0.000);
		wellAt = (0.000, 0.000, 0.000);
		hingeAt = (0.000, 0.000, 0.000);
		restTics = 16;
		// (on the gauntlet: forge2/fisthangs.py)
		Hangs(0, (-1.960, -1.558, -8.970), (0.000, 0.000, 0.000), (-0.000, -0.000, -2.058), 0.00, 70.0, -1, PSP_WEAPON);
		perShot = 1; chargeTics = 0; wideDeg = 0.000; highDeg = 0.000; dice = false;
		bareFist = true;
		trick = 'None'; smokes = false; trigAt = (-2.527, 0.000, -3.982);
		boom = 0;
		loud = ",,";
		doom2s = ",,";
		mountAt[8] = (-0.840, 1.860, -5.411); mountSize[8] = 1; mountOn[8] = 0;
		comes[8] = 'WOSF_KnucklesFront';
		touchAt[8] = (0.957, 0.003, -0.087);
		twinKind = 'WOSF_KnucklesTwin'; pair = false; tubes = 0; tubeBy = 0; marks = 6; hasHull = false;
		hasSuited = true;
		hasLever = false; hasSafe = false;
		stack = 0;
		counts = 0;
		hasSpin = false; hasHeat = true; hasMag = false; hasBolt = false; hasRack = false; hasTrig = false; hasSel = false; hasGlass = false; hasOff = false; hasOver = false; hasPull = false;
		casingKind = 'None'; magKind = 'None'; puffKind = 'BulletPuff'; missileKind = 'None';
		flashColor = Color(255, 157, 46);
		autoLong = 0; autoShort = 0; autoFrom = 0; autoTo = 0; autoAt = (0.000, 0.000, 0.000); canNear = false; fistAt = (-8.210, -5.860, -2.770);
	}
	States
	{
	Spawn:
		WF0P A -1;
		Stop;
	Select:
		WF0G A 1 A_Up();
		Loop;
	Deselect:
		WF0G A 0;
	Lower:
		WF0G A 1 A_Down();
		Loop;
	Ready:
		WF0G A 1 A_GunReady();
		Loop;
	Fire:
		TNT1 A 0 A_JumpIf(invoker.chargeTics == 0, "Shoot");
	Build:
		WF0G A 1 { A_Build(); A_Tend(); }
		Loop;
	Gather:                                               // held, and let go (feeds.zs)
		WF0G A 1 { A_Gather(); A_Tend(); }
		Loop;
	Shoot:
		WF0G A 1 { A_Shoot(); A_Tend(); }
		WF0G AAAAAAAAAAAAAAAA 1 A_Rest();
	Rested:
		TNT1 A 0 A_JumpIf(invoker.restMore-- > 0, "RestMore");
		TNT1 A 0 { if (invoker.full) A_ReFire(); }           // still held: on to Hold, which fires again
		TNT1 A 0 A_JumpIf(invoker.full, "Ready");             // let go
		Goto Wait1;
	RestMore:                                             // a barrel that shoots slower (mounts.py, tics)
		WF0G A 1 A_Rest();
		Goto Rested;
	Hold:
		TNT1 A 0 A_JumpIf(invoker.full, "Fire");
	Wait1:                                                // one shot a pull
		WF0G A 1 A_Tend();
		TNT1 A 0 A_ReFire();
		Goto Ready;
	Dry:
		WF0G AAAA 1 A_Tend();
	DryHold:
		WF0G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Fires(), "DryHold");
		Goto Ready;
	AltFire:
		WF0G A 1 { A_Selector(); A_Tend(); }
	AltWait:
		WF0G A 1 A_Tend();
		TNT1 A 0 A_JumpIf(player.cmd.buttons & invoker.Alts(), "AltWait");
		Goto Ready;
	Reload:                                               // the button is read in Tend
		WF0G A 1 A_Tend();
		Goto Ready;
	PartHand:     WF0H A -1; Stop;                        // with the avatar's body on, its gauntlets: gun.zs, Layers
	Names:        WF0Y ABCD 0; WF0N ABCDEFGH 0; Stop;
	PartMag:      WF0M A -1; Stop;
	PartBolt:     WF0B A -1; Stop;
	PartRack:     WF0C A -1; Stop;
	PartTrigger:  WF0T A -1; Stop;
	PartSelector: WF0S A -1; Stop;
	PartOff:      WF0O A -1; Stop;
	PartGlass:    WF0L A -1 Bright; Stop;
	PartFlash:    WF0F A -1 Bright; Stop;
	PartHeat:     WF0Q A -1 Bright; Stop;
	PartSpin:     WF0R A -1; Stop;
	PartTube:     WF0A A -1; Stop;                        // what is in its tube, a frame a shell gone
	PartLent:     WF0W A -1; Stop;                        // another gun's magazine in this hand (a second gun's: gun.zs, Lending)
	PartLever:    WF0Z A -1; Stop;                        // hammer, slide stop, magazine button
	PartHull:     WF0I A -1; Stop;                        // the empty in its chamber
	Names:
		WF0X A 0; WF0K A 0; WF0J A 0; WF0A BCDEFGH 0; WF0Z BCDEFGH 0; WF0C B 0; WF0G B 0; WF0Q B 0; WF0H B 0; WF0T B 0; WF0S B 0; WF0O B 0; WF0F BC 0; WF0R BCD 0; WF0U ABCDEFGHIJKLMNOP 0; WF0V ABCDEFGHIJKLMNOP 0; WF0W ABCDEFGHIJKLMNOP 0;
		Stop;
	}
}
class WOSF_KnucklesMag : WOSF_DroppedMag { Default { BounceSound "wosf/knuckles/magdrop"; } override void BeginPlay() { Super.BeginPlay(); thick = 1.00; } States { Spawn: WF0D A 0; Goto Super::Spawn; } }
class WOSF_KnucklesCasing : WOSF_Casing { Default { BounceSound "wosf/knuckles/case"; } override void BeginPlay() { Super.BeginPlay(); thick = 0.48; } States { Spawn: WF0E A 0; Goto Super::Spawn; } }
