class WOSF_SaturnVSightDot : WOSF_Part
{
	Default { Tag "Saturn V Red Dot"; Inventory.PickupMessage "You got the Saturn V Red Dot!"; }
	States { Spawn: WFIX C -1; Stop; Show: WFIX A -1; Stop; Lens: WFIX B -1; Stop; }
}
