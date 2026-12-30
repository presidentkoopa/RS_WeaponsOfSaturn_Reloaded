class WOSF_RiotBarrel : WOSF_Part
{
	Default { Tag "Riot Gun Barrel"; Inventory.PickupMessage "You got the Riot Gun Barrel!"; }
	States { Spawn: WFWF C -1; Stop; Show: WFWF A -1; Stop; Lens: WFWF B -1; Stop; }
}
