class WOSF_MaschineBarrel : WOSF_Part
{
	Default { Tag "Maschine Rifle Barrel"; Inventory.PickupMessage "You got the Maschine Rifle Barrel!"; }
	States { Spawn: WFWZ C -1; Stop; Show: WFWZ A -1; Stop; Lens: WFWZ B -1; Stop; }
}
