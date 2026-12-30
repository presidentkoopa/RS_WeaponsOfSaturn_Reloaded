class WOSF_NovaSightDot : WOSF_Part
{
	Default { Tag "Nova Rifle Flat Glass"; Inventory.PickupMessage "You got the Nova Rifle Flat Glass!"; }
	States { Spawn: WFHA C -1; Stop; Show: WFHA A -1; Stop; Lens: WFHA B -1; Stop; }
}
