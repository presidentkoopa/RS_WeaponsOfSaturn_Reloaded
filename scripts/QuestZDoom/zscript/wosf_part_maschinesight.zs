class WOSF_MaschineSight : WOSF_Part
{
	Default { Tag "Maschine Rifle Arch"; Inventory.PickupMessage "You got the Maschine Rifle Arch!"; }
	States { Spawn: WFI8 C -1; Stop; Show: WFI8 A -1; Stop; Lens: WFI8 B -1; Stop; }
}
