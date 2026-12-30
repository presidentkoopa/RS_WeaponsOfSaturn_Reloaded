class WOSF_CoachStock : WOSF_Part
{
	Default { Tag "Coach Gun Iron Cap"; Inventory.PickupMessage "You got the Coach Gun Iron Cap!"; }
	States { Spawn: WFWW C -1; Stop; Show: WFWW A -1; Stop; Lens: WFWW B -1; Stop; }
}
