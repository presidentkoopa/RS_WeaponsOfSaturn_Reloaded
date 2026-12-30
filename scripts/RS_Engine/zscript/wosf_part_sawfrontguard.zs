class WOSF_SawFrontGuard : WOSF_Part
{
	Default { Tag "Saw Guarded Handle"; Inventory.PickupMessage "You got the Saw Guarded Handle!"; }
	States { Spawn: WFY8 C -1; Stop; Show: WFY8 A -1; Stop; Lens: WFY8 B -1; Stop; }
}
