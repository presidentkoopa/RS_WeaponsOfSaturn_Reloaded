class WOSF_SaturnVBarrel : WOSF_Part
{
	Default { Tag "Saturn V Bell"; Inventory.PickupMessage "You got the Saturn V Bell!"; }
	States { Spawn: WFIN C -1; Stop; Show: WFIN A -1; Stop; Lens: WFIN B -1; Stop; }
}
