class WOSF_TitanSight : WOSF_Part
{
	Default { Tag "Titan Crest"; Inventory.PickupMessage "You got the Titan Crest!"; }
	States { Spawn: WFHK C -1; Stop; Show: WFHK A -1; Stop; Lens: WFHK B -1; Stop; }
}
