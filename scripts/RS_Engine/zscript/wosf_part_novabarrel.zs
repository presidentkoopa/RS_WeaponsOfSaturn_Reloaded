class WOSF_NovaBarrel : WOSF_Part
{
	Default { Tag "Nova Rifle Barrel"; Inventory.PickupMessage "You got the Nova Rifle Barrel!"; }
	States { Spawn: WFIZ C -1; Stop; Show: WFIZ A -1; Stop; Lens: WFIZ B -1; Stop; }
}
