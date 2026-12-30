class WOSF_SchmeisserSightLeaf : WOSF_Part
{
	Default { Tag "MP40 Leaf Sight"; Inventory.PickupMessage "You got the MP40 Leaf Sight!"; }
	States { Spawn: WFWC C -1; Stop; Show: WFWC A -1; Stop; Lens: WFWC B -1; Stop; }
}
