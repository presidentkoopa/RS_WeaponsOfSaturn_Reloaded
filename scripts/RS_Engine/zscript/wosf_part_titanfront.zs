class WOSF_TitanFront : WOSF_Part
{
	Default { Tag "Titan Two Towers"; Inventory.PickupMessage "You got the Titan Two Towers!"; }
	States { Spawn: WFHE C -1; Stop; Show: WFHE A -1; Stop; Lens: WFHE B -1; Stop; }
}
