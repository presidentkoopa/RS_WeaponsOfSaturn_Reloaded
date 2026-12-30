class WOSF_SchmeisserSightDot : WOSF_Part
{
	Default { Tag "MP40 Red Dot"; Inventory.PickupMessage "You got the MP40 Red Dot!"; }
	States { Spawn: WFWE C -1; Stop; Show: WFWE A -1; Stop; Lens: WFWE B -1; Stop; }
}
