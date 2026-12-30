class WOSF_ColtSight : WOSF_Part
{
	Default { Tag "1911 Sight"; Inventory.PickupMessage "You got the 1911 Sight!"; }
	States { Spawn: WFYZ C -1; Stop; Show: WFYZ A -1; Stop; Lens: WFYZ B -1; Stop; }
}
