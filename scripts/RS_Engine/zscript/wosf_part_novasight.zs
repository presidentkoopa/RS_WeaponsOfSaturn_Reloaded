class WOSF_NovaSight : WOSF_Part
{
	Default { Tag "Nova Rifle Two Blocks"; Inventory.PickupMessage "You got the Nova Rifle Two Blocks!"; }
	States { Spawn: WFH8 C -1; Stop; Show: WFH8 A -1; Stop; Lens: WFH8 B -1; Stop; }
}
