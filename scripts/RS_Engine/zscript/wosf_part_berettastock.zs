class WOSF_BerettaStock : WOSF_Part
{
	Default { Tag "Beretta Heel"; Inventory.PickupMessage "You got the Beretta Heel!"; }
	States { Spawn: WFYJ C -1; Stop; Show: WFYJ A -1; Stop; Lens: WFYJ B -1; Stop; }
}
