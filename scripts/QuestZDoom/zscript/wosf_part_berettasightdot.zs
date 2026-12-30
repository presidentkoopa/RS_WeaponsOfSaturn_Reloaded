class WOSF_BerettaSightDot : WOSF_Part
{
	Default { Tag "Beretta Red Dot"; Inventory.PickupMessage "You got the Beretta Red Dot!"; }
	States { Spawn: WFYO C -1; Stop; Show: WFYO A -1; Stop; Lens: WFYO B -1; Stop; }
}
