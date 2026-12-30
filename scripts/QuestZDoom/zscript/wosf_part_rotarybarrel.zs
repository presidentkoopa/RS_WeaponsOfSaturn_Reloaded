class WOSF_RotaryBarrel : WOSF_Part
{
	Default { Tag "Rotary Six Barrels"; Inventory.PickupMessage "You got the Rotary Six Barrels!"; }
	States { Spawn: WFIB C -1; Stop; Show: WFIB A -1; Stop; Lens: WFIB B -1; Stop; }
}
