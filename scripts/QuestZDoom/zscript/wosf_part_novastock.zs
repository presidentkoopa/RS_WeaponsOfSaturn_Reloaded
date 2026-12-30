class WOSF_NovaStock : WOSF_Part
{
	Default { Tag "Nova Rifle Cap"; Inventory.PickupMessage "You got the Nova Rifle Cap!"; }
	States { Spawn: WFH5 C -1; Stop; Show: WFH5 A -1; Stop; Lens: WFH5 B -1; Stop; }
}
