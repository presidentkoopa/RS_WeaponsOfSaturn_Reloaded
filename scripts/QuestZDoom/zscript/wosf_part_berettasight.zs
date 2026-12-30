class WOSF_BerettaSight : WOSF_Part
{
	Default { Tag "Beretta Sight"; Inventory.PickupMessage "You got the Beretta Sight!"; }
	States { Spawn: WFYM C -1; Stop; Show: WFYM A -1; Stop; Lens: WFYM B -1; Stop; }
}
