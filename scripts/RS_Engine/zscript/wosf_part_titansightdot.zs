class WOSF_TitanSightDot : WOSF_Part
{
	Default { Tag "Titan Red Dot"; Inventory.PickupMessage "You got the Titan Red Dot!"; }
	States { Spawn: WFHM C -1; Stop; Show: WFHM A -1; Stop; Lens: WFHM B -1; Stop; }
}
