class WOSF_RiotSight : WOSF_Part
{
	Default { Tag "Riot Gun Sight"; Inventory.PickupMessage "You got the Riot Gun Sight!"; }
	States { Spawn: WFWO C -1; Stop; Show: WFWO A -1; Stop; Lens: WFWO B -1; Stop; }
}
