class WOSF_SawFront : WOSF_Part
{
	Default { Tag "Saw Handle"; Inventory.PickupMessage "You got the Saw Handle!"; }
	States { Spawn: WFY7 C -1; Stop; Show: WFY7 A -1; Stop; Lens: WFY7 B -1; Stop; }
}
