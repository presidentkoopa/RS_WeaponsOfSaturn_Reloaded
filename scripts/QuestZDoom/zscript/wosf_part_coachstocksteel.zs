class WOSF_CoachStockSteel : WOSF_Part
{
	Default { Tag "Coach Gun Steel Stock"; Inventory.PickupMessage "You got the Coach Gun Steel Stock!"; }
	States { Spawn: WFWY C -1; Stop; Show: WFWY A -1; Stop; Lens: WFWY B -1; Stop; }
}
