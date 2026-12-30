class WOSF_RiotFront : WOSF_Part
{
	Default { Tag "Riot Gun Pump"; Inventory.PickupMessage "You got the Riot Gun Pump!"; }
	States { Spawn: WFWI C -1; Stop; Show: WFWI A -1; Stop; Lens: WFWI B -1; Stop; }
}
