class WOSF_MaschineStock : WOSF_Part
{
	Default { Tag "Maschine Rifle Stock"; Inventory.PickupMessage "You got the Maschine Rifle Stock!"; }
	States { Spawn: WFI5 C -1; Stop; Show: WFI5 A -1; Stop; Lens: WFI5 B -1; Stop; }
}
