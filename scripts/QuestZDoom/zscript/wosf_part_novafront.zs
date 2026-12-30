class WOSF_NovaFront : WOSF_Part
{
	Default { Tag "Nova Rifle Hood"; Inventory.PickupMessage "You got the Nova Rifle Hood!"; }
	States { Spawn: WFH2 C -1; Stop; Show: WFH2 A -1; Stop; Lens: WFH2 B -1; Stop; }
}
