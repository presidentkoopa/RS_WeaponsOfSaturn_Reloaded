class WOSF_TitanStock : WOSF_Part
{
	Default { Tag "Titan Loop"; Inventory.PickupMessage "You got the Titan Loop!"; }
	States { Spawn: WFHH C -1; Stop; Show: WFHH A -1; Stop; Lens: WFHH B -1; Stop; }
}
