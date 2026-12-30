class WOSF_BerettaFront : WOSF_Part
{
	Default { Tag "Beretta Rail"; Inventory.PickupMessage "You got the Beretta Rail!"; }
	States { Spawn: WFYG C -1; Stop; Show: WFYG A -1; Stop; Lens: WFYG B -1; Stop; }
}
