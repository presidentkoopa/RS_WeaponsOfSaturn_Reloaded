class WOSF_CoachBarrelLong : WOSF_Part
{
	Default { Tag "Coach Gun Long Barrels"; Inventory.PickupMessage "You got the Coach Gun Long Barrels!"; }
	States { Spawn: WFWR C -1; Stop; Show: WFWR A -1; Stop; Lens: WFWR B -1; Stop; }
}
