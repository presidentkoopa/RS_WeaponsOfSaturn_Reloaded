class WOSF_ColtMagLong : WOSF_Part
{
	Default { Tag "1911 Long Magazine"; Inventory.PickupMessage "You got the 1911 Long Magazine!"; }
	States { Spawn: WFW2 C -1; Stop; Show: WFW2 A -1; Stop; Lens: WFW2 B -1; Stop; }
}
