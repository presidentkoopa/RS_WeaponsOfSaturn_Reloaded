class WOSF_SaturnVFront : WOSF_Part
{
	Default { Tag "Saturn V Side Grip"; Inventory.PickupMessage "You got the Saturn V Side Grip!"; }
	States { Spawn: WFIQ C -1; Stop; Show: WFIQ A -1; Stop; Lens: WFIQ B -1; Stop; }
}
