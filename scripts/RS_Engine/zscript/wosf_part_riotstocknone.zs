class WOSF_RiotStockNone : WOSF_Part
{
	Default { Tag "Riot Gun No Stock"; Inventory.PickupMessage "You got the Riot Gun No Stock!"; }
	States { Spawn: WFWN C -1; Stop; Show: WFWN A -1; Stop; Lens: WFWN B -1; Stop; }
}
