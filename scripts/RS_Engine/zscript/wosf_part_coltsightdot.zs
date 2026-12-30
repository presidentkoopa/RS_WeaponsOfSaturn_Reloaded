class WOSF_ColtSightDot : WOSF_Part
{
	Default { Tag "1911 Red Dot"; Inventory.PickupMessage "You got the 1911 Red Dot!"; }
	States { Spawn: WFW1 C -1; Stop; Show: WFW1 A -1; Stop; Lens: WFW1 B -1; Stop; }
}
