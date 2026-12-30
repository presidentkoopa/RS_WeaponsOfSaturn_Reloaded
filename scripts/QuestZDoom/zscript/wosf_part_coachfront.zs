class WOSF_CoachFront : WOSF_Part
{
	Default { Tag "Coach Gun Forend"; Inventory.PickupMessage "You got the Coach Gun Forend!"; }
	States { Spawn: WFWT C -1; Stop; Show: WFWT A -1; Stop; Lens: WFWT B -1; Stop; }
}
