class WOSF_ColtStock : WOSF_Part
{
	Default { Tag "1911 Heel"; Inventory.PickupMessage "You got the 1911 Heel!"; }
	States { Spawn: WFYW C -1; Stop; Show: WFYW A -1; Stop; Lens: WFYW B -1; Stop; }
}
