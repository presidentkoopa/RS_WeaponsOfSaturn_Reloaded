class WOSF_BerettaBarrel : WOSF_Part
{
	Default { Tag "Beretta Barrel"; Inventory.PickupMessage "You got the Beretta Barrel!"; }
	States { Spawn: WFYD C -1; Stop; Show: WFYD A -1; Stop; Lens: WFYD B -1; Stop; }
}
