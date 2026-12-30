class WOSF_MaschineBarrelShort : WOSF_Part
{
	Default { Tag "Maschine Rifle Trumpet"; Inventory.PickupMessage "You got the Maschine Rifle Trumpet!"; }
	States { Spawn: WFI0 C -1; Stop; Show: WFI0 A -1; Stop; Lens: WFI0 B -1; Stop; }
}
