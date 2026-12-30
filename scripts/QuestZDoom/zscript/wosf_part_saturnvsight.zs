class WOSF_SaturnVSight : WOSF_Part
{
	Default { Tag "Saturn V Seeker"; Inventory.PickupMessage "You got the Saturn V Seeker!"; }
	States { Spawn: WFIW C -1; Stop; Show: WFIW A -1; Stop; Lens: WFIW B -1; Stop; }
}
