class WOSF_RotaryFront : WOSF_Part
{
	Default { Tag "Rotary Bar"; Inventory.PickupMessage "You got the Rotary Bar!"; }
	States { Spawn: WFIE C -1; Stop; Show: WFIE A -1; Stop; Lens: WFIE B -1; Stop; }
}
