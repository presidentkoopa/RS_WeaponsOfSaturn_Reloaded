class WOSF_SaturnVStock : WOSF_Part
{
	Default { Tag "Saturn V Shoulder Hook"; Inventory.PickupMessage "You got the Saturn V Shoulder Hook!"; }
	States { Spawn: WFIT C -1; Stop; Show: WFIT A -1; Stop; Lens: WFIT B -1; Stop; }
}
