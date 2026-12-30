class WOSF_RotarySight : WOSF_Part
{
	Default { Tag "Rotary Ring"; Inventory.PickupMessage "You got the Rotary Ring!"; }
	States { Spawn: WFIK C -1; Stop; Show: WFIK A -1; Stop; Lens: WFIK B -1; Stop; }
}
