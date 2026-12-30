class WOSF_SchmeisserFront : WOSF_Part
{
	Default { Tag "MP40 Front End"; Inventory.PickupMessage "You got the MP40 Front End!"; }
	States { Spawn: WFW6 C -1; Stop; Show: WFW6 A -1; Stop; Lens: WFW6 B -1; Stop; }
}
