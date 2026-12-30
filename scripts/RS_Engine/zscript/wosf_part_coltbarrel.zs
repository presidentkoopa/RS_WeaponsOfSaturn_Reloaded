class WOSF_ColtBarrel : WOSF_Part
{
	Default { Tag "1911 Barrel"; Inventory.PickupMessage "You got the 1911 Barrel!"; }
	States { Spawn: WFYQ C -1; Stop; Show: WFYQ A -1; Stop; Lens: WFYQ B -1; Stop; }
}
