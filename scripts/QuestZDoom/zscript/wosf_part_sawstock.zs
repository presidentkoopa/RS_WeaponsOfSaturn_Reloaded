class WOSF_SawStock : WOSF_Part
{
	Default { Tag "Saw Exhaust"; Inventory.PickupMessage "You got the Saw Exhaust!"; }
	States { Spawn: WFYA C -1; Stop; Show: WFYA A -1; Stop; Lens: WFYA B -1; Stop; }
}
