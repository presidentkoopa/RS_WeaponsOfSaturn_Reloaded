class WOSF_SchmeisserStockFolded : WOSF_Part
{
	Default { Tag "MP40 Stock, Folded"; Inventory.PickupMessage "You got the MP40 Stock, Folded!"; }
	States { Spawn: WFW9 C -1; Stop; Show: WFW9 A -1; Stop; Lens: WFW9 B -1; Stop; }
}
