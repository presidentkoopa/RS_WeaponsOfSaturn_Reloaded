class WOSF_MaschineFront : WOSF_Part
{
	Default { Tag "Maschine Rifle Grenade Launcher"; Inventory.PickupMessage "You got the Maschine Rifle Grenade Launcher!"; }
	States { Spawn: WFI2 C -1; Stop; Show: WFI2 A -1; Stop; Lens: WFI2 B -1; Stop; Under: WFI2 LM 0; Stop; }
}
// what falls out of the launcher as it opens
class WOSF_UnderCase : WOSF_Casing
{
	Default { BounceFactor 0.35; WallBounceFactor 0.35; BounceSound "wosf/under/case"; }
	override void BeginPlay() { Super.BeginPlay(); thick = 2.2; }
	States { Spawn: WFU1 A 0; Goto Super::Spawn; }
}
