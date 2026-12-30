class WOSF_BerettaMagLong : WOSF_Part
{
	Default { Tag "Beretta Long Magazine"; Inventory.PickupMessage "You got the Beretta Long Magazine!"; }
	States { Spawn: WFYP C -1; Stop; Show: WFYP A -1; Stop; Lens: WFYP B -1; Stop; }
}
