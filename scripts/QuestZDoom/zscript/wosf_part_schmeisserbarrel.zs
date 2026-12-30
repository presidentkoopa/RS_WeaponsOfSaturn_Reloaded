class WOSF_SchmeisserBarrel : WOSF_Part
{
	Default { Tag "MP40 Barrel"; Inventory.PickupMessage "You got the MP40 Barrel!"; }
	States { Spawn: WFW3 C -1; Stop; Show: WFW3 A -1; Stop; Lens: WFW3 B -1; Stop; }
}
