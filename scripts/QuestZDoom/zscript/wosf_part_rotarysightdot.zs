class WOSF_RotarySightDot : WOSF_Part
{
	Default { Tag "Rotary Tube Dot"; Inventory.PickupMessage "You got the Rotary Tube Dot!"; }
	States { Spawn: WFIL C -1; Stop; Show: WFIL A -1; Stop; Lens: WFIL B -1; Stop; }
}
