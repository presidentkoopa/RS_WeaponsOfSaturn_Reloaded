class WOSF_SawBarrelHoles : WOSF_Part
{
	Default { Tag "Saw Holed Bar"; Inventory.PickupMessage "You got the Saw Holed Bar!"; }
	States { Spawn: WFY5 C -1; Stop; Show: WFY5 A -1; Stop; Lens: WFY5 B -1; Stop; }
}
