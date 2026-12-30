class WOSF_SchmeisserBarrelShort : WOSF_Part
{
	Default { Tag "MP40 Cut Barrel"; Inventory.PickupMessage "You got the MP40 Cut Barrel!"; }
	States { Spawn: WFW4 C -1; Stop; Show: WFW4 A -1; Stop; Lens: WFW4 B -1; Stop; }
}
