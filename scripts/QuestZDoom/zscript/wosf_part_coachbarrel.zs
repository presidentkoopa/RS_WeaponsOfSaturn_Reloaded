class WOSF_CoachBarrel : WOSF_Part
{
	Default { Tag "Coach Gun Barrels"; Inventory.PickupMessage "You got the Coach Gun Barrels!"; }
	States { Spawn: WFWQ C -1; Stop; Show: WFWQ A -1; Stop; Lens: WFWQ B -1; Stop; }
}
