class WOSF_SaturnVBarrelShort : WOSF_Part
{
	Default { Tag "Saturn V Fist"; Inventory.PickupMessage "You got the Saturn V Fist!"; }
	States { Spawn: WFIP C -1; Stop; Show: WFIP A -1; Stop; Lens: WFIP B -1; Stop; }
}
