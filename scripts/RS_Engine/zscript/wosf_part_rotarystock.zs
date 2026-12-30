class WOSF_RotaryStock : WOSF_Part
{
	Default { Tag "Rotary Hook"; Inventory.PickupMessage "You got the Rotary Hook!"; }
	States { Spawn: WFIH C -1; Stop; Show: WFIH A -1; Stop; Lens: WFIH B -1; Stop; }
}
