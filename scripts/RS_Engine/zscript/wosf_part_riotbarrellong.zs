class WOSF_RiotBarrelLong : WOSF_Part
{
	Default { Tag "Riot Gun Long Barrel"; Inventory.PickupMessage "You got the Riot Gun Long Barrel!"; }
	States { Spawn: WFWG C -1; Stop; Show: WFWG A -1; Stop; Lens: WFWG B -1; Stop; }
}
