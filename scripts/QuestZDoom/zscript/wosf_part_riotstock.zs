class WOSF_RiotStock : WOSF_Part
{
	Default { Tag "Riot Gun Stock"; Inventory.PickupMessage "You got the Riot Gun Stock!"; }
	States { Spawn: WFWL C -1; Stop; Show: WFWL A -1; Stop; Lens: WFWL B -1; Stop; }
}
