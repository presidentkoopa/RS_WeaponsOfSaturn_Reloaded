class WOSF_ColtFront : WOSF_Part
{
	Default { Tag "1911 Rail"; Inventory.PickupMessage "You got the 1911 Rail!"; }
	States { Spawn: WFYT C -1; Stop; Show: WFYT A -1; Stop; Lens: WFYT B -1; Stop; }
}
